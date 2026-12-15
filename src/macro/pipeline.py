"""Module bundles: panels -> models -> Results, cached on disk.

Pages, `scripts/run_all.py` and the reports all go through these functions, so the dashboard,
the PDFs and the archive show the same numbers.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from macro import curves as cv
from macro import fans, panels, results
from macro import fincond as fc
from macro import growth as gr
from macro import history as hist
from macro import inflation as inf
from macro import policy as pol
from macro import positioning as pos
from macro import recession as rc
from macro import regimes as rg
from macro import scenarios as scn
from macro import transmission as tr
from macro import views as vw
from macro.config import assumptions, catalogue
from macro.data import get_series, try_series
from macro.data.vintages import LATEST_VINTAGE_LABEL
from macro.results import load_or_compute
from macro.utils import Result, ols_hac

INFL_TARGET_SERIES = {"US": "CPIAUCSL", "EA": "EA_HICP", "JP": "JP_CPI"}
BANK_OF = {"US": "fed", "EA": "ecb", "JP": "boj"}


def _lag(series_id: str) -> tuple[str, int]:
    s = catalogue().get(series_id)
    return s.freq, s.release_lag_days


def stamp(bundle: dict, ids: list[str], as_of) -> dict:
    """Attach provenance (source ids, as-of date) to every Result in a bundle that lacks it."""
    for v in bundle.values():
        if isinstance(v, Result):
            if not v.sources:
                v.sources = list(dict.fromkeys(ids))
            if v.as_of is None:
                v.as_of = pd.Timestamp(as_of).strftime("%Y-%m-%d") if as_of is not None else None
    return bundle


def inflation_bundle(region: str = "US", force: bool = False) -> dict:
    def compute() -> dict:
        p = panels.inflation_panel(region)
        bank = assumptions()["central_banks"][BANK_OF[region]]
        target = float(bank["inflation_target"])
        out: dict = {
            "region": region,
            "target": target,
            "panel": p,
            "decomposition": inf.decomposition(p),
            "momentum": inf.momentum(p["headline"]),
        }
        if "core" in p:
            out["momentum_core"] = inf.momentum(p["core"])
            out["persistence"] = inf.persistence(inf.annualised(p["core"], 1))
        if region == "US":
            out["underlying"] = inf.underlying(p)
        if {"food", "energy", "services", "goods"} <= set(p.columns):
            out["broadening"] = inf.broadening(p, target)
        if "core" in p and p["oil"].notna().sum() > 60:
            out["energy_passthrough"] = inf.energy_passthrough(p)
        if "gscpi" in p:
            out["supply"] = inf.supply_passthrough(p)
        if region == "US":
            exp = panels.expectations_panel()
            out["expectations"] = inf.expectations_factor(exp, inf.yoy(p["headline"]))
            out["expectations_panel"] = exp
            cie = try_series("CIE")
            out["cie_published"] = cie
        # forecasting (US and EA: enough components and a real-side gap)
        if region in ("US", "EA") and "core" in p:
            ugap = panels.unemployment_gap(region, p)
            exp_long = try_series("SPF_CPI10") if region == "US" else None
            lags = {
                "gscpi": _lag("GSCPI"),
                "ugap": _lag("UNRATE" if region == "US" else "EA_UNRATE"),
                "exp": _lag("SPF_CPI10"),
            }
            cpi_lag = catalogue().get(INFL_TARGET_SERIES[region]).release_lag_days
            inp = inf.build_inputs(p, exp_long, ugap, get_series("DCOILBRENTEU"), lags, cpi_lag=cpi_lag)
            spf = None
            if region == "US":
                spf_raw = try_series("SPF_CPI_1Y")
                if spf_raw is not None:
                    spf = inf.realtime_value(spf_raw, *_lag("SPF_CPI_1Y"), inp.X.index)
            oos = inf.pseudo_oos(inp, spf=spf)
            fc = inf.latest_forecasts(inp, oos)
            margin = float(assumptions()["inflation"]["exceed_margin_pp"])
            comb12 = fc[(fc["model"] == "COMB") & (fc["h"] == 12)].iloc[0]
            out["oos"] = oos
            out["forecasts"] = fc
            out["prob_exceed"] = {
                "threshold": target + margin,
                "margin": margin,
                "h": 12,
                "p": inf.prob_exceed(comb12["point"], comb12["sigma"], target + margin),
                "point": comb12["point"],
                "sigma": comb12["sigma"],
            }
            out["vintage_label"] = LATEST_VINTAGE_LABEL
        out["as_of"] = p["headline"].dropna().index.max()
        ids = [*panels.INFLATION_IDS[region].values(), "DCOILBRENTEU", "GSCPI"]
        if region == "US":
            ids += panels.EXPECTATION_IDS
        return stamp(out, ids, out["as_of"])

    return load_or_compute(f"inflation:{region}", compute, force=force)


BANKS = ("fed", "ecb", "boj")
BANK_REGION = {"fed": "US", "ecb": "EA", "boj": "JP"}


def policy_bundle(bank: str = "fed", force: bool = False) -> dict:
    """Heavy, parameter-free parts of the policy module (rule prescriptions are cheap and are
    recomputed in the page with the user's parameters)."""

    def compute() -> dict:
        pp = panels.policy_panel(bank)
        q = pp["quarterly"]
        rstar_pub = {}
        for sid in pp["ids"]["rstar"]:
            s = try_series(sid)
            if s is not None and not s.dropna().empty:
                rstar_pub[sid] = {
                    "value": float(s.dropna().iloc[-1]),
                    "date": s.dropna().index[-1],
                    "series": s,
                }
        out = {
            "bank": bank,
            "panel": pp,
            "rstar_published": rstar_pub,
            "rf_full": pol.reaction_function(q),
            "rf_pre2008": pol.reaction_function(q, end="2007-12-31"),
            "rf_post2008": pol.reaction_function(q, start="2008-01-01"),
            "rf_rolling": pol.rolling_reaction(q),
        }
        last = pp["monthly"].dropna(subset=["i", "pi"]).iloc[-1]
        out["current"] = {
            "date": pp["monthly"].dropna(subset=["i", "pi"]).index[-1],
            "i": float(last["i"]),
            "pi": float(last["pi"]),
            "y": float(pp["monthly"]["y"].dropna().iloc[-1]) if pp["monthly"]["y"].notna().any() else 0.0,
            "u": float(last["u"]) if "u" in last and last["u"] == last["u"] else None,
            "ustar": float(pp["monthly"]["ustar"].dropna().iloc[-1])
            if "ustar" in pp["monthly"] and pp["monthly"]["ustar"].notna().any()
            else None,
            "y2": float(pp["y2"].dropna().iloc[-1]) if pp["y2"] is not None else None,
        }
        out["as_of"] = out["current"]["date"]
        ids = [pp["ids"][k] for k in ("rate", "infl", "unemp", "ustar", "gdp", "pot", "y2") if k in pp["ids"]]
        return stamp(out, ids + pp["ids"]["rstar"], out["as_of"])

    return load_or_compute(f"policy:{bank}", compute, force=force)


def cross_bank_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        rates = pd.DataFrame({b: panels.monthly(panels.POLICY_IDS[b]["rate"]) for b in BANKS}).dropna()
        sync = pol.synchronisation(rates)
        us2 = get_series("DGS2")
        ea2 = try_series("EA_YC_2Y")
        fx = {}
        if ea2 is not None:
            diff = (ea2 - us2.reindex(ea2.index)).dropna()
            fx["EURUSD"] = {
                "beta": pol.fx_differential_beta(get_series("EURUSD"), diff),
                "diff": diff,
                "label": "EA 2Y AAA minus US 2Y",
            }
        us10, jp10 = get_series("DGS10"), try_series("JP_10Y")
        if jp10 is not None:
            d = (panels.monthly("DGS10") - jp10).dropna()
            dd = d.resample("D").interpolate().reindex(us10.index).ffill().dropna()
            fx["USDJPY"] = {
                "beta": pol.fx_differential_beta(get_series("USDJPY"), dd),
                "diff": dd,
                "label": "US 10Y minus JGB 10Y (monthly, interpolated)",
            }
        return {"rates": rates, "sync": sync, "fx": fx, "as_of": rates.index[-1]}

    return load_or_compute("policy:cross_bank", compute, force=force)


def fincond_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        pn = panels.fincond_panel()
        lv, gdp = pn["levels_q"], pn["gdp_q"]
        f1 = fc.fci_lite(lv, gdp, lookback=4)
        f3 = fc.fci_lite(lv, gdp, lookback=12)
        a = assumptions()["fincond"]
        gap_now = float(pn["output_gap_q"].dropna().iloc[-1])
        g = fc.gap_to_neutral(float(f1.value.iloc[-1]), gap_now, int(a["output_gap_closure_quarters"]))
        eq = fc.equivalences(g["gap"], f1.extra["beta_draws"], float(a["fci_multiplier_uncertainty"]))
        # projected FCI under simple paths (scenario engine paths are added on the Scenarios page)
        last_q = lv.dropna().index[-1]
        fut = pd.date_range(last_q + pd.offsets.QuarterBegin(1), periods=8, freq="QS")
        y2 = float(panels.monthly("DGS2").dropna().iloc[-1])
        pr = float(lv["policy_rate"].dropna().iloc[-1])
        y10 = float(lv["y10"].dropna().iloc[-1])
        eqty = float(lv["equity"].dropna().iloc[-1])
        ramp = np.linspace(0, 1, 4).tolist() + [1.0] * 4
        paths = {
            "Unchanged rates and prices": {},
            "Policy rate moves to the 2Y-yield proxy": {
                "policy_rate": pd.Series([pr + (y2 - pr) * w for w in ramp], index=fut)
            },
            "10Y yield +50bp": {"y10": pd.Series([y10 + 0.5 * w for w in ramp], index=fut)},
            "Equities -10%": {"equity": pd.Series([eqty * (1 - 0.10 * w) for w in ramp], index=fut)},
        }
        proj = pd.DataFrame({k: fc.project_fci(lv, f1.extra["betas"]["beta"], v) for k, v in paths.items()})
        stat = fc.statistical_fci(pn["stat_panel"])
        indices = {
            "FCI-lite 1y (this project)": f1.value,
            "FCI-lite 3y (this project)": f3.value,
            "Chicago Fed NFCI": pn["nfci"],
            "Statistical factor (this project)": stat,
        }
        if pn["fcig"] is not None:
            indices["Fed Board FCI-G 1y (published)"] = pn["fcig"]
        comp = fc.index_comparison(indices)
        q_idx = pd.concat({k: v.resample("QS").mean() for k, v in indices.items()}, axis=1)
        out = {
            "panel": pn,
            "fci_1y": f1,
            "fci_3y": f3,
            "gap": g,
            "equivalences": eq,
            "projection": proj,
            "statistical": stat,
            "comparison": comp,
            "indices_q": q_idx,
            "as_of": lv.dropna().index[-1],
            "fcig_available": pn["fcig"] is not None,
        }
        ids = [*panels.FCI_IDS.values(), "GDPC1", "GDPPOT", "NFCI", "BAA10Y", "VIXCLS", "T10Y3M", "DGS2"]
        return stamp(out, ids, out["as_of"])

    return load_or_compute("fincond:US", compute, force=force)


def curves_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        y = pd.DataFrame(
            {
                "3m": get_series("DGS3MO"),
                "2y": get_series("DGS2"),
                "5y": get_series("DGS5"),
                "10y": get_series("DGS10"),
                "30y": get_series("DGS30"),
            }
        ).dropna()
        spreads = cv.us_spreads(y)
        tp = {
            k: s
            for k, s in (
                ("Kim-Wright (Fed Board)", try_series("THREEFYTP10")),
                ("ACM (NY Fed)", try_series("ACMTP10")),
            )
            if s is not None
        }
        dec = cv.ten_year_decompositions(get_series("DGS10"), get_series("DFII10"), get_series("T10YIE"), tp)
        reg = cv.classify_regime(get_series("DGS2"), get_series("DGS10"))
        hiking = get_series("DFEDTARU").diff(126) > 0  # policy rate higher than ~6 months earlier
        freq = cv.regime_frequencies(reg, hiking)
        de = panels.monthly("DE_10Y")
        sov = (
            pd.DataFrame(
                {
                    "OAT-Bund": panels.monthly("FR_10Y") - de,
                    "BTP-Bund": panels.monthly("IT_10Y") - de,
                    "Bonos-Bund": panels.monthly("ES_10Y") - de,
                }
            ).dropna()
            * 100
        )
        stress = cv.sovereign_stress(sov)
        ea = pd.DataFrame(
            {
                "AAA 2Y": panels.monthly("EA_YC_2Y", optional=True),
                "AAA 10Y": panels.monthly("EA_YC_10Y", optional=True),
                "Bund 10Y": de,
            }
        )
        y10 = pd.DataFrame(
            {
                "US": panels.monthly("DGS10"),
                "DE": de,
                "JP": panels.monthly("JP_10Y"),
                "FR": panels.monthly("FR_10Y"),
                "IT": panels.monthly("IT_10Y"),
            }
        ).dropna()
        dur = cv.duration_factor(y10)
        jp = panels.monthly("JP_10Y")
        out = {
            "yields": y,
            "spreads": spreads,
            "decomp": dec,
            "regimes": reg,
            "regime_freq": freq,
            "sovereign": sov,
            "stress": stress,
            "ea_curve": ea,
            "y10": y10,
            "duration": dur,
            "jgb": jp,
            "jgb_reference": assumptions()["market_pricing"].get("jgb_10y_reference"),
            "as_of": y.index[-1],
        }
        ids = [
            "DGS3MO",
            "DGS2",
            "DGS5",
            "DGS10",
            "DGS30",
            "DFII10",
            "T10YIE",
            "THREEFYTP10",
            "ACMTP10",
            "DE_10Y",
            "FR_10Y",
            "IT_10Y",
            "ES_10Y",
            "JP_10Y",
            "EA_YC_2Y",
            "EA_YC_10Y",
        ]
        return stamp(out, ids, out["as_of"])

    return load_or_compute("curves:all", compute, force=force)


def growth_bundle(force: bool = False, eval_start: str = "2008Q1") -> dict:
    """Nowcast (DFM + news), real-time evaluation, Growth-at-Risk, recession probabilities."""
    from macro.data.health import reference_today

    def compute() -> dict:
        today = pd.Timestamp(reference_today())
        raw = panels.growth_raw()

        def vfn(d):
            return panels.growth_vintage(raw, d)

        M, Q = vfn(today)
        res = gr.fit_dfm(M, Q)
        target = Q[gr.GDP_ID].dropna().index.max() + 1
        now = gr.nowcast(res, M, Q, target)
        weekly = gr.weekly_history(res, vfn, today, weeks=12)
        gdp_g = 400 * np.log(raw[gr.GDP_ID]).diff()
        gdp_g.index = pd.PeriodIndex(gdp_g.index, freq="Q")
        last_pub = Q[gr.GDP_ID].dropna().index.max()
        quarters = pd.period_range(eval_start, last_pub, freq="Q")
        spf = try_series("SPF_RGDP_CQ")
        if spf is not None:
            spf.index = pd.PeriodIndex(spf.index, freq="Q")
        ev_rt = gr.realtime_evaluation(vfn, gdp_g, quarters, spf_cq=spf)
        # external, published nowcasts for the same target quarter (benchmarks, not inputs)
        external: dict = {}
        if (gn := try_series("GDPNOW")) is not None:
            gn.index = pd.PeriodIndex(gn.index, freq="Q")
            if target in gn.index:
                external["Atlanta Fed GDPNow"] = float(gn.loc[target])
        if (wei := try_series("WEI")) is not None and not wei.dropna().empty:
            external["Weekly Economic Index (y/y, latest week)"] = float(wei.dropna().iloc[-1])
            external["WEI week"] = wei.dropna().index[-1].date().isoformat()
        nfci_q = panels.monthly("NFCI").resample("QS").mean()
        gdp_q = raw[gr.GDP_ID]
        gar = {h: gr.growth_at_risk(gdp_q, nfci_q, h) for h in (1, 4)}
        gar_bt = {h: gr.gar_backtest(gdp_q, nfci_q, h) for h in (1, 4)}
        rdf, rec = panels.recession_panel("US")
        rmod = rc.recession_model(rdf, rec)
        sahm = rc.sahm(panels.monthly("UNRATE"))
        ea = None
        try:
            edf, erec = panels.recession_panel("EA")
            cols = ["spread_2y10y", "d6_unemp"]
            if edf[["y", *cols]].dropna()["y"].sum() >= 2:
                ea = {
                    "current": rc.current_probability(edf, cols),
                    "episodes": rc.episodes(erec),
                    "n": len(edf[["y", *cols]].dropna()),
                    "cols": cols,
                }
        except Exception as exc:  # optional block: report, do not fail the bundle
            ea = {"error": str(exc)}
        out = {
            "dfm": {
                "params": res.params,
                "llf": float(res.llf),
                "nobs": int(res.nobs),
                "factors": gr.factor_structure(),
            },
            "nowcast": now,
            "external_nowcasts": external,
            "weekly": weekly,
            "realtime": ev_rt,
            "gar": gar,
            "gar_backtest": gar_bt,
            "recession": rmod,
            "sahm": sahm,
            "ea_recession": ea,
            "as_of": today,
            "gdp_growth": gdp_g,
            "vintage_label": LATEST_VINTAGE_LABEL,
        }
        ids = [
            *gr.GROWTH_SPEC,
            gr.GDP_ID,
            "NFCI",
            "T10Y3M",
            "BAA10Y",
            "UNRATE",
            "USREC",
            "SPF_RGDP_CQ",
            "GDPNOW",
            "WEI",
        ]
        return stamp(out, ids, today)

    return load_or_compute("growth:US", compute, force=force)


def history_bundle(force: bool = False) -> dict:
    """Historical tightening cycles from the Global Macro Database (annual, cross-country)."""
    from macro.data import gmd
    from macro.data.health import reference_today

    panel, version = gmd.load_panel()
    last = gmd.last_actual_year(reference_today())

    def compute() -> dict:
        cyc = hist.add_buckets(hist.find_cycles(panel, last))
        cyc_ex = hist.add_buckets(hist.find_cycles(panel, last, ignore_years=(2020,)))
        cur = hist.current_position(panel, last)
        similar = {
            iso: hist.similar_share(
                cyc, r["rise (pp)"], r["inflation at peak"], exclude=(str(iso), int(r["trough"]))
            )
            for iso, r in cur.iterrows()
        }
        return {
            "version": version,
            "last_actual_year": last,
            "cycles": cyc,
            "by_era": hist.summarise(cyc, "era"),
            "by_rise": hist.summarise(cyc, "rise bucket"),
            "by_inflation": hist.summarise(cyc, "inflation at peak"),
            "by_era_ex2020": hist.summarise(cyc_ex, "era"),
            "logit": hist.logit_recession(cyc),
            "current": cur,
            "similar": similar,
            "n_countries": int(cyc["ISO3"].nunique()) if len(cyc) else 0,
            "citation": gmd.CITATION,
            "licence": gmd.LICENCE,
        }

    return load_or_compute(f"history:GMD_{version}", compute, force=force)


AI_BASKET = ["NVDA", "MSFT", "GOOGL", "AMZN", "META"]


def ai_basket() -> pd.Series | None:
    """Equal-weight index of available AI-leader stocks (daily rebalanced: mean of log returns)."""
    rets = {t: np.log(s).diff() for t in AI_BASKET if (s := try_series(t)) is not None}
    if not rets:
        return None
    r = pd.DataFrame(rets).mean(axis=1, skipna=True).dropna()
    return 100 * np.exp(r.cumsum())


def transmission_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        spx = get_series("SPX")
        eq_m = 100 * np.log(spx.resample("MS").last()).diff()
        d10_m = get_series("DGS10").resample("MS").last().diff()
        core = panels.monthly("CPILFESL")
        core_yoy = 100 * (core / core.shift(12) - 1)
        sb = tr.stock_bond_by_regime(eq_m, d10_m, core_yoy)
        sb_roll = tr.rolling_stock_bond(eq_m, d10_m)
        events = tr.policy_events(get_series("DFEDTARU"))
        prices = {
            "2Y yield": get_series("DGS2"),
            "10Y yield": get_series("DGS10"),
            "S&P 500": spx,
            "Euro Stoxx 50": try_series("SX5E"),
            "Semiconductors (SOX)": try_series("SOX"),
            "Broad dollar": get_series("DTWEXBGS"),
        }
        prices = {k: v for k, v in prices.items() if v is not None}  # optional Yahoo series may be missing
        kinds = {k: ("yield" if "yield" in k else "price") for k in prices}
        es = {t: tr.event_study(prices, kinds, events.index[events["type"] == t]) for t in ("hike", "cut")}
        # weekly returns and real-yield / breakeven changes
        w = lambda s: s.resample("W-FRI").last()  # noqa: E731
        assets = {"S&P 500": spx}
        sox = try_series("SOX")
        if sox is not None:
            assets["Semiconductors (SOX)"] = sox
        ai = ai_basket()
        if ai is not None:
            assets["AI leaders (equal weight)"] = ai
        ret_w = pd.DataFrame({k: 100 * np.log(w(v)).diff() for k, v in assets.items()})
        d_real = w(get_series("DFII10")).diff()
        d_be = w(get_series("T10YIE")).diff()
        regime = pd.cut(
            core_yoy, [-np.inf, 2, 3, np.inf], labels=["core < 2%", "core 2-3%", "core > 3%"]
        ).astype(str)
        regime = regime.where(core_yoy.notna())
        betas = tr.real_yield_betas(ret_w, d_real, d_be, regime)
        roll = {k: tr.rolling_real_beta(ret_w[k], d_real, d_be) for k in ret_w}
        d2 = get_series("DGS2").diff()
        surprise = d2.reindex(events.index)
        lp = tr.local_projections_surprise(
            {
                "10Y yield": (get_series("DGS10"), "yield"),
                "S&P 500": (spx, "price"),
                "Broad dollar": (get_series("DTWEXBGS"), "price"),
            },
            surprise,
        )
        us2 = panels.monthly("DGS2")
        fx = {}
        if (ea2 := panels.monthly("EA_YC_2Y", optional=True)) is not None:
            fx["EURUSD"] = tr.fx_differential_model(
                panels.monthly("EURUSD", how="last"), (ea2 - us2).dropna(), "EURUSD"
            )
            fx["EURUSD"].extra["diff_label"] = "EA 2Y AAA minus US 2Y (pp)"
        if (jp10 := panels.monthly("JP_10Y", optional=True)) is not None:
            fx["USDJPY"] = tr.fx_differential_model(
                panels.monthly("USDJPY", how="last"), (panels.monthly("DGS10") - jp10).dropna(), "USDJPY"
            )
            fx["USDJPY"].extra["diff_label"] = "US 10Y minus JGB 10Y (pp)"
        out = {
            "stock_bond": sb,
            "stock_bond_rolling": sb_roll,
            "events": events,
            "event_study": es,
            "real_betas": betas,
            "rolling_betas": roll,
            "lp": lp,
            "fx": fx,
            "as_of": spx.index[-1],
            "n_events": events["type"].value_counts().to_dict(),
        }
        ids = [
            "SPX",
            "SX5E",
            "SOX",
            "DGS2",
            "DGS10",
            "DFII10",
            "T10YIE",
            "DTWEXBGS",
            "DFEDTARU",
            "CPILFESL",
            "EURUSD",
            "USDJPY",
            "EA_YC_2Y",
            "JP_10Y",
            *AI_BASKET,
        ]
        return stamp(out, ids, out["as_of"])

    return load_or_compute("transmission:all", compute, force=force)


def positioning_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        ids = list(pos.LABELS)
        prices = {k: get_series(k) for k in ("SPX", "EURUSD", "USDJPY")}
        adj = {}
        for sid in ids:
            s = try_series(sid)
            if s is not None:
                adj[sid] = pos.adjust(s, sid, prices)
        tab, pct = pos.positioning_table(adj)
        lag = catalogue().get(ids[0]).release_lag_days
        last = max(s.index[-1] for s in adj.values()) if adj else None
        return {"adjusted": adj, "table": tab, "percentiles": pct, "as_of": last, "lag_days": lag}

    return load_or_compute("positioning:all", compute, force=force)


# (label, y id, y kind, x: (id_a, id_b or None for a single series), x kind)
MARKET_BETAS = [
    ("EUR/USD vs 2Y differential (euro area AAA minus US)", "EURUSD", "price", ("EA_YC_2Y", "DGS2"), "yield"),
    ("USD/JPY vs 2Y differential (US minus Japan)", "USDJPY", "price", ("DGS2", "JP_2Y"), "yield"),
    ("USD/JPY vs 10Y differential (US minus Japan)", "USDJPY", "price", ("DGS10", "JP_10Y"), "yield"),
    ("Broad dollar vs US 2Y", "DTWEXBGS", "price", ("DGS2", None), "yield"),
    ("Gold vs US 10Y real yield", "GOLD_FUT", "price", ("DFII10", None), "yield"),
    ("US 10Y breakeven vs Brent", "T10YIE", "yield", ("BRENT_FUT", None), "price"),
]


def markets_bundle(force: bool = False) -> dict:
    """Cross-asset monitor, stress index, regimes, correlations, sensitivities to rates and the
    curve-implied recession probability (src/macro/markets.py; universe in config/markets.yaml)."""
    from macro import markets as mk
    from macro.config import markets_config

    def compute() -> dict:
        cfg = markets_config()
        assets = [mk.Asset(a.id, a.name, a.cls, a.kind, a.risk) for a in cfg.assets]
        ids = {a.id for a in assets} | set(cfg.stress.components) | {"T10Y3M", "USREC"}
        ids |= {i for *_, (xa, xb), _ in MARKET_BETAS for i in (xa, xb) if i} | {
            y for _, y, *_ in MARKET_BETAS
        }
        ids |= {p.a for p in mk.CORR_PAIRS} | {p.b for p in mk.CORR_PAIRS}
        data = {i: s for i in sorted(ids) if (s := try_series(i)) is not None and not s.dropna().empty}

        dash = mk.dashboard(data, assets)
        stress = mk.stress_index(
            {c: data[c] for c in cfg.stress.components if c in data},
            cfg.stress.window_days,
            cfg.stress.min_days,
        )
        bench = {k: s for k in ("STLFSI4", "NFCI") if (s := try_series(k)) is not None}
        stress_check = mk.benchmark_correlations(stress.value, bench) if stress.value is not None else None

        regime = mk.quadrant_regimes(data["SPX"], data["DGS10"])
        corrs = {
            p.name: mk.rolling_correlation(data[p.a], p.kind_a, data[p.b], p.kind_b, 63, p.sign_a, p.sign_b)
            for p in mk.CORR_PAIRS
            if p.a in data and p.b in data
        }
        betas = {}
        for label, yid, ykind, (xa, xb), xkind in MARKET_BETAS:
            if yid not in data or xa not in data or (xb and xb not in data):
                continue
            x = mk.business_daily(data[xa]) - mk.business_daily(data[xb]) if xb else data[xa]
            betas[label] = mk.change_beta(data[yid], ykind, x.dropna(), xkind)
        vrp = None
        if "VIX" in data and "SPX" in data:
            rv = mk.realized_vol(mk.business_daily(data["SPX"]), "price", 21)
            vrp = pd.concat(
                {"VIX (implied, 1M)": mk.business_daily(data["VIX"]), "S&P 500 realised 1M": rv}, axis=1
            )
        move_rv = None
        if "MOVE" in data and "DGS10" in data:
            move_rv = pd.concat(
                {
                    "MOVE (implied, 1M)": mk.business_daily(data["MOVE"]),
                    "US 10Y realised 1M (bp/yr)": mk.realized_vol(
                        mk.business_daily(data["DGS10"]), "yield", 21
                    ),
                },
                axis=1,
            )
        probit = mk.curve_recession_probit(data["T10Y3M"], data["USREC"]) if "T10Y3M" in data else None
        curve_s = {m: try_series(i) for i, m in mk.US_CURVE.items()}
        curve = {
            m: float(s.dropna().iloc[-1])
            for m, s in curve_s.items()
            if s is not None and not s.dropna().empty
        }
        vols = {
            m: float(mk.realized_vol(mk.business_daily(s), "yield", 63).dropna().iloc[-1])
            for m, s in curve_s.items()
            if s is not None and len(s.dropna()) > 80
        }
        carry_rates = mk.rates_carry_roll(curve, vols) if len(curve) >= 3 else pd.DataFrame()
        fxp = {}
        sofr, estr, jpcall = try_series("SOFR"), try_series("EA_ESTR"), try_series("JP_CALL_D")
        if "EURUSD" in data and sofr is not None and estr is not None:
            fxp["Long EUR against USD (EUR/USD)"] = (data["EURUSD"], estr, sofr, 1)
        if "USDJPY" in data and sofr is not None and jpcall is not None:
            fxp["Long USD against JPY (USD/JPY)"] = (data["USDJPY"], sofr, jpcall, 1)
        carry_fx = mk.fx_carry(fxp)
        last = max(s.dropna().index[-1] for s in data.values())
        return {
            "dashboard": dash,
            "stress": stress,
            "stress_check": stress_check,
            "regime": regime,
            "regime_spells": mk.regime_spells(regime) if not regime.empty else None,
            "correlations": corrs,
            "correlation_table": mk.correlation_table(corrs),
            "betas": betas,
            "vol_premium": vrp,
            "rates_vol": move_rv,
            "curve_recession": probit,
            "carry_rates": carry_rates,
            "carry_fx": carry_fx,
            "levels": {
                k: data[k] for k in ("SPX", "DGS10", "BAMLH0A0HYM2", "BAMLC0A0CM", "VIX", "MOVE") if k in data
            },
            "as_of": last,
        }

    return load_or_compute("markets:all", compute, force=force)


def leading_bundle(force: bool = False) -> dict:
    """Market-based recession signals (spread, near-term forward spread, excess bond premium) with
    pseudo-out-of-sample scores (src/macro/leading.py), against the Fed Board's published EBP model."""
    from macro import leading as ld

    def compute() -> dict:
        X = ld.features(
            get_series("DGS10"),
            get_series("DGS3MO"),
            get_series("DGS2"),
            get_series("DGS1"),
            get_series("EBP"),
        )
        y = ld.target_within(get_series("USREC"))
        res = ld.suite(X, y)
        res.pop("fits")
        fed = try_series("EBP_PROB")
        return {
            **res,
            "features": X,
            "target": y,
            "fed_ebp_prob": fed,
            "usrec": get_series("USREC"),
            "as_of": X.dropna(how="all").index[-1],
        }

    return load_or_compute("leading:US", compute, force=force)


def stress_bundle(force: bool = False) -> dict:
    """Cross-asset stress testing (src/macro/stress_test.py): weekly changes of the markets universe,
    covariances for three windows, out-of-sample calibration, historical episodes and factors."""
    from macro import stress_test as stt
    from macro.config import markets_config

    def compute() -> dict:
        cfg = markets_config()
        names = {a.id: a.name for a in cfg.assets}
        kinds = {a.id: a.kind for a in cfg.assets}
        data = {i: s for i in kinds if (s := try_series(i)) is not None and not s.dropna().empty}
        W = stt.weekly_changes(data, kinds).loc["1990-01-01":]
        core = get_series("CPILFESL").dropna()
        hi_infl = ((core / core.shift(12) - 1) * 100 > 3.0).resample("W-FRI").ffill()
        covs = {
            "Last 2 years": stt.covariance(W.iloc[-104:]),
            "Since 2000": stt.covariance(W.loc["2000-01-01":]),
            "High-inflation weeks (US core CPI above 3%)": stt.covariance(W, mask=hi_infl),
        }
        moves = stt.episode_moves(data, kinds)
        return {
            "weekly": W,
            "covariances": covs,
            "coverage": stt.coverage_backtest(W),
            "tail_dof": (nu := stt.tail_dof(W)),
            "coverage_t": stt.coverage_backtest(W, nu=nu),
            "episodes": moves,
            "analogs": stt.analogs(W, moves),
            "names": names,
            "kinds": kinds,
            "hi_infl_weeks": int(hi_infl.reindex(W.index).fillna(False).astype(bool).sum()),
            "as_of": W.dropna(how="all").index[-1],
        }

    return load_or_compute("stress_test:all", compute, force=force)


REALTIME_SERIES = ("PCEPILFE", "GDPC1", "GDPPOT")


def _fed_realtime(pan: pd.DataFrame) -> dict | None:
    """The Fed backtest with the rule fed real-time ALFRED vintages (research log H26). None until
    the vintages are in the store (scripts/update_data.py --vintages, which needs FRED_API_KEY)."""
    from macro import backtest as bt
    from macro.data import store
    from macro.utils import is_demo

    if is_demo():
        return None
    st = store()
    vints = {sid: pd.to_datetime(pd.Series(st.vintages(sid))) for sid in REALTIME_SERIES}
    if any(v.empty for v in vints.values()):  # e.g. the app, whose snapshot carries no vintages
        prev = results.previous("backtest:US")
        return prev.get("fed_realtime") if isinstance(prev, dict) else None
    cache: dict = {}

    def vintage_of(sid: str, date: pd.Timestamp) -> pd.Series | None:
        v = vints[sid][vints[sid] <= date]
        if v.empty:
            return None
        key = (sid, v.iloc[-1])
        if key not in cache:
            cache[key] = st.read(sid, vintage=f"{v.iloc[-1]:%Y-%m-%d}")
        return cache[key]

    rule = bt.rule_forecasts_realtime(get_series("DFF"), get_series("DGS1"), vintage_of)
    if rule.empty:
        return None
    return {
        **bt.fed_backtest(pan, rule=rule),
        "first vintage": {k: f"{v.iloc[0]:%Y-%m-%d}" for k, v in vints.items()},
    }


def backtest_bundle(force: bool = False) -> dict:
    """Models against the market (src/macro/backtest.py): the Fed rule against the 1-year yield,
    our inflation combination against the SPF median."""
    from macro import backtest as bt

    def compute() -> dict:
        pan = bt.fed_panel(
            get_series("DFF"),
            get_series("PCEPILFE"),
            get_series("GDPC1"),
            get_series("GDPPOT"),
            get_series("DGS1"),
        )
        fed = bt.fed_backtest(pan)
        from macro import evaluation as ev

        oos = inflation_bundle("US")["oos"]["forecasts"]
        infl = bt.inflation_vs_spf(oos)
        intervals = pd.DataFrame(
            [
                ev.interval_calibration(oos, m, h)
                for m, h in (("COMB", 1), ("COMB", 6), ("COMB", 12), ("SPF", 12))
            ]
        )
        c12 = oos[(oos["model"] == "COMB") & (oos["h"] == 12)].dropna(subset=["actual", "sigma"])
        miss = c12[(c12["actual"] - c12["point"]).abs() > 1.96 * c12["sigma"]]
        return {
            "intervals": intervals,
            "interval_misses": miss["origin"].dt.year.value_counts().sort_index(),
            "fed": fed,
            "fed_realtime": _fed_realtime(pan),
            "inflation": infl,
            "as_of": fed["forecasts"].index[-1],
        }

    return load_or_compute("backtest:US", compute, force=force)


def forecast_book_inputs() -> tuple[dict, dict]:
    """Weekly levels and carry proxies for the forecast book."""
    from macro import forecast_book as fb

    ids = set(fb.VARIABLES) | {x for v in fb.CARRY.values() if v for x in v if x}
    lv = {i: s for i in sorted(ids) if (s := try_series(i)) is not None and not s.dropna().empty}
    car: dict = {}
    for k, v in fb.CARRY.items():
        if v is None or v[0] not in lv or (v[1] is not None and v[1] not in lv):
            car[k] = None
            continue
        a, b = v
        car[k] = fb.weekly(lv[a]) - (fb.weekly(lv[b]) if b else 0.0)
    return lv, car


def forecast_book_bundle(force: bool = False) -> dict:
    """Directional 13-week forecasts from momentum, value and carry, scored pseudo out of sample,
    plus the live archive scored at maturity (src/macro/forecast_book.py)."""
    from macro import forecast_book as fb

    def compute() -> dict:
        lv, car = forecast_book_inputs()
        return {**fb.book(lv, car), "as_of": max(s.dropna().index[-1] for s in lv.values())}

    return load_or_compute("forecast_book:all", compute, force=force)


def scenario_bundle(force: bool = False, n_per: int = 10_000) -> dict:
    """Quarterly US engine, Monte Carlo per scenario (mixed later with the user's probabilities)."""
    from macro.config import scenarios as load_scenarios

    def compute() -> dict:
        a = assumptions()
        pce = panels.monthly("PCEPILFE")
        q = pd.DataFrame(
            {
                "pi": (100 * (pce / pce.shift(12) - 1)).resample("QS").mean(),
                "u": panels.monthly("UNRATE").resample("QS").mean(),
                "ustar": panels.monthly("NROU").resample("QS").mean(),
                "oil4": (100 * np.log(panels.monthly("DCOILBRENTEU").resample("QS").mean())).diff(4),
            }
        )
        coefs, resid_pi, n_pc, pc_tab = scn.estimate_phillips(q)
        pb = policy_bundle("fed")
        rf = pb["rf_full"]
        t = rf.value["estimate"]
        qi = pb["panel"]["quarterly"]["i"]
        resid_i = (qi - rf.extra["fitted"]).dropna().to_numpy()
        du = q["u"].diff().loc["1990":]
        ar = ols_hac(du, du.shift(1).to_frame("lag"))
        # noise from expansion quarters only: recessions are the scenarios' job (research log H24);
        # with recession quarters in the noise, the no-shock path triggered the Sahm signal 43% of the time
        rec_q = get_series("USREC").resample("QS").max().reindex(ar.resid.index).fillna(0) > 0
        res_exp = ar.resid[~rec_q]
        resid_du = res_exp.clip(*res_exp.quantile([0.025, 0.975])).to_numpy()
        lo, hi = a["rstar"]["user_range"]
        cb = a["central_banks"]["fed"]
        init_q = q.dropna(subset=["pi", "u"]).iloc[-1]
        tp = try_series("ACMTP10") if try_series("ACMTP10") is not None else try_series("THREEFYTP10")
        p = scn.EngineParams(
            c=coefs["c"],
            rho=coefs["rho"],
            kappa=coefs["kappa"],
            theta=coefs["theta"],
            resid_pi=resid_pi,
            rf_rho=float(t["rho"]),
            rf_a=float(t["a"]),
            rf_b=float(t["b (inflation)"]),
            rf_c=float(t["c (output gap)"]) if t["c (output gap)"] == t["c (output gap)"] else 0.0,
            resid_i=resid_i,
            resid_du=resid_du,
            okun=float(a["rules"]["unemployment_gap"]["okun"]),
            ustar=float(q["ustar"].dropna().iloc[-1]),
            rstar=float((lo + hi) / 2),
            pi_star=float(cb["inflation_target"]),
            max_step_q=2 * float(cb["max_step_bp"]) / 100,
            n_obs=n_pc,
        )
        init = {
            "pi": float(init_q["pi"]),
            "u": float(init_q["u"]),
            "i": float(pb["current"]["i"]),
            "oil4_base": float(q["oil4"].dropna().iloc[-1]),
            "tp": float(tp.dropna().iloc[-1]) if tp is not None else 0.0,
        }
        sc = load_scenarios()
        scen = {k: v.model_dump() for k, v in sc.scenarios.items()}
        sims = scn.run_monte_carlo(p, init, scen, n_per=n_per, quarters=sc.horizon_quarters, seed=1)
        last_q = init_q.name
        fut = pd.date_range(last_q + pd.offsets.QuarterBegin(1), periods=sc.horizon_quarters, freq="QS")
        # market-mapping betas: quarterly changes of 2Y / 10Y on changes in the policy rate
        qq = (
            pd.DataFrame(
                {
                    "i": qi,
                    "y2": panels.monthly("DGS2").resample("QS").mean(),
                    "y10": panels.monthly("DGS10").resample("QS").mean(),
                }
            )
            .diff()
            .dropna()
        )
        b2 = ols_beta(qq["y2"], qq["i"])
        b10 = ols_beta(qq["y10"], qq["i"])
        pot = get_series("GDPPOT")
        g_star = float(100 * np.log(pot).diff(4).dropna().iloc[-1])
        y2_now = float(panels.monthly("DGS2").dropna().iloc[-1])
        priced, priced_src = pol.priced_rate_proxy(
            y2_now, init["i"], panels.market_priced("fed", a["market_pricing"].get("fed_terminal_rate"))
        )
        out = {
            "params": p,
            "init": init,
            "scenarios": scen,
            "base_weights": {k: v.probability for k, v in sc.scenarios.items()},
            "sims": sims,
            "future": fut,
            "phillips": pc_tab,
            "phillips_n": n_pc,
            "history": q,
            "policy_hist": qi,
            "beta2": b2,
            "beta10": b10,
            "g_star": g_star,
            "priced_12m": priced,
            "priced_src": priced_src,
            "as_of": last_q,
            "rf_table": rf.value,
        }
        ids = ["PCEPILFE", "UNRATE", "NROU", "DCOILBRENTEU", "DFF", "DGS2", "DGS10", "GDPPOT", "ACMTP10"]
        return stamp(out, ids, last_q)

    return load_or_compute("scenarios:US", compute, force=force)


def ols_beta(y: pd.Series, x: pd.Series) -> tuple[float, float]:
    r = ols_hac(y, x.to_frame("x"))
    return float(r.params["x"]), float(r.bse["x"])


def scenario_results(sb: dict, weights: dict[str, float]) -> dict:
    """Mix the per-scenario Monte Carlo with `weights` (cheap; called by the page on every edit)."""
    sims, fut, init = sb["sims"], sb["future"], sb["init"]
    tot = sum(weights.values())
    w = {k: v / tot for k, v in weights.items()}
    out: dict[str, Any] = {"weights": w}
    qs = [0.05, 0.16, 0.5, 0.84, 0.95]
    for var in ("i", "pi", "u", "y10"):
        vals, ww = scn.mixture(sims, w, var)
        out[f"q_{var}"] = pd.DataFrame(scn.weighted_quantile(vals, ww, qs).T, index=fut, columns=qs)
        out[f"mean_{var}"] = pd.Series(np.average(vals, axis=0, weights=ww), index=fut)
    vals_i, ww = scn.mixture(sims, w, "i")
    vals_u, _ = scn.mixture(sims, w, "u")
    out["moves"] = scn.moves_probabilities(vals_i, ww, init["i"])
    out["recession_prob"] = scn.recession_probability(vals_u, ww, init["u"])
    rows = []
    for k, s in sims.items():
        rows.append(
            {
                "scenario": sb["scenarios"][k]["label"],
                "probability": w[k],
                "policy rate 4Q (median)": float(np.median(s["mc"]["i"][:, 3])),
                "policy rate 8Q (median)": float(np.median(s["mc"]["i"][:, -1])),
                "core PCE 4Q (median)": float(np.median(s["mc"]["pi"][:, 3])),
                "P(Sahm-type trigger)": float(scn.sahm_trigger(s["mc"]["u"], init["u"]).mean()),
            }
        )
    tab = pd.DataFrame(rows).set_index("scenario")
    tab.loc["Probability-weighted"] = [
        1.0,
        float(np.sum(tab["probability"] * tab["policy rate 4Q (median)"])),
        float(np.sum(tab["probability"] * tab["policy rate 8Q (median)"])),
        float(np.sum(tab["probability"] * tab["core PCE 4Q (median)"])),
        out["recession_prob"],
    ]
    out["table"] = tab
    out["reverse"] = scn.reverse_stress(sims, w, sb["priced_12m"])
    # fans: mode = modal scenario's deterministic path; mean = probability-weighted deterministic paths;
    # sigma = dispersion of the modal scenario's Monte Carlo paths (bootstrap of historical errors)
    modal = max(w, key=lambda k: w[k])
    out["modal"] = modal
    fan = {}
    for var in ("i", "pi", "growth"):
        if var == "growth":
            det = {
                k: sb["g_star"] - sb["params"].okun * 4 * np.diff(np.r_[init["u"], s["det"]["u"][0]])
                for k, s in sims.items()
            }
            mc_modal = sb["g_star"] - sb["params"].okun * 4 * np.diff(
                np.c_[np.full(len(sims[modal]["mc"]["u"]), init["u"]), sims[modal]["mc"]["u"]], axis=1
            )
        else:
            det = {k: s["det"][var][0] for k, s in sims.items()}
            mc_modal = sims[modal]["mc"][var]
        mode = pd.Series(det[modal], index=fut)
        mean = pd.Series(sum(w[k] * det[k] for k in det), index=fut)
        sig = pd.Series(mc_modal.std(0), index=fut)
        fan[var] = fans.fan_quantiles(mode, sig, mean)
    out["fans"] = fan
    # market mapping of the weighted change in the expected policy rate at 4 quarters
    d_pol = np.array([out["mean_i"].iloc[3] - init["i"], 0.25, 0.5, -0.5])
    from macro.transmission import real_yield_betas  # noqa: F401  (betas from the transmission bundle)

    tb = transmission_bundle()
    rb = tb["real_betas"]
    spx = rb[(rb["asset"] == "S&P 500") & (rb["regime"] == "all")].iloc[0]
    out["mapping"] = scn.market_mapping(
        d_pol, sb["beta2"], sb["beta10"], (float(spx["b_real"]), float(spx["se_real"]))
    )
    return out


def regime_bundle(force: bool = False) -> dict:
    def compute() -> dict:
        gdp = get_series("GDPC1")
        pot = get_series("GDPPOT")
        g4 = 100 * np.log(gdp).diff(4)
        trend = 100 * np.log(pot.reindex(gdp.index)).diff(4)
        pce = panels.monthly("PCEPILFE")
        core = (100 * (pce / pce.shift(12) - 1)).resample("QS").mean()
        tgt = float(assumptions()["central_banks"]["fed"]["inflation_target"])
        hist = rg.two_by_two(g4, trend, core, tgt)
        cpi_core = panels.monthly("CPILFESL")
        x = 100 * ((cpi_core / cpi_core.shift(3)) ** 4 - 1)
        ms = rg.markov_inflation(x.loc["1990":])
        return {"history": hist, "markov": ms, "target": tgt, "as_of": hist.index[-1]}

    return load_or_compute("regimes:US", compute, force=force)


def as_of_str(ts) -> str:
    return pd.Timestamp(ts).strftime("%Y-%m") if ts is not None else "n/a"


def _chg(series_id: str, days: int, kind: str) -> float:
    s = try_series(series_id)
    if s is None or len(s.dropna()) <= days:
        return np.nan
    s = s.dropna()
    return (
        float(100 * (s.iloc[-1] - s.iloc[-1 - days]))
        if kind == "bp"
        else float(100 * np.log(s.iloc[-1] / s.iloc[-1 - days]))
    )


def build_views(weights: dict[str, float] | None = None) -> dict:
    """Scorecard per central bank, commentary, weekly changes, priced vs model, market confirmation,
    and the structured view. Reads the cached bundles; cheap enough to run on every page load."""
    from macro.config import calendar

    a = assumptions()
    lo, hi = a["rstar"]["user_range"]
    mid = (lo + hi) / 2
    sb = scenario_bundle()
    w = weights or sb["base_weights"]
    sr = scenario_results(sb, w)
    fcb, cvb, gb, posb = fincond_bundle(), curves_bundle(), growth_bundle(), positioning_bundle()
    rows, comments = [], {}
    for bank in BANKS:
        pb = policy_bundle(bank)
        cur = pb["current"]
        tgt = float(a["central_banks"][bank]["inflation_target"])
        r93 = a["rules"]["taylor1993"]
        presc = pol.taylor(cur["pi"], cur["y"], mid, tgt, r93["a_pi"], r93["a_gap"])
        infl_gap = cur["pi"] - tgt
        pgap = presc - cur["i"]

        def add(metric, value, unit, status, note="", _bank=bank):
            rows.append({"bank": _bank.upper(), **vw.scorecard_row(metric, value, unit, status, note)})

        add(
            f"Inflation vs target ({pb['panel']['ids']['infl_label']})",
            infl_gap,
            "pp",
            vw.status_from(abs(infl_gap), (0.5, 1.0, 2.0)),
        )
        add(
            f"Policy gap (Taylor at r*={mid:.2f} minus actual)",
            pgap,
            "pp",
            vw.status_from(abs(pgap), (0.5, 1.0, 2.0)),
            "positive = rule above actual (behind the curve on this metric)",
        )
        if bank == "fed":
            g = fcb["gap"]["gap"]
            add(
                "Financial-conditions gap (FCI-lite)",
                g,
                "pp of growth",
                vw.status_from(abs(g), (0.25, 0.5, 1.0)),
            )
            sp = cvb["spreads"].iloc[-1]
            reg = cvb["regimes"]["regime"].iloc[-1]
            add(
                "Curve 3m10y / regime",
                float(sp["3m10y"]),
                "bp",
                "serious" if sp["3m10y"] < 0 else "good",
                reg,
            )
            rp = gb["recession"].value
            add("Recession probability, 12m (probit)", rp, "prob.", vw.status_from(rp, (0.2, 0.35, 0.5)))
            gq = float(gb["gar"][4].extra["quantiles"][0.05])
            add(
                "Growth-at-Risk 5%, 4Q ahead",
                gq,
                "% ann.",
                vw.status_from(gq, (0.0, -1.0, -2.0), higher_is_worse=False),
            )
            n_crowd = int((posb["table"]["flag"] != "").sum()) if posb["adjusted"] else 0
            add(
                "Crowded positions (CFTC TFF)",
                n_crowd,
                "count",
                "good" if n_crowd == 0 else "warning" if n_crowd <= 2 else "serious",
            )
        if bank == "ecb":
            lat = cvb["stress"]["latest"]
            flags = int((lat["level flag"] | lat["speed flag"]).sum())
            add(
                "Sovereign stress flags (OAT/BTP/Bonos-Bund)",
                flags,
                "count",
                "good" if flags == 0 else "serious",
            )
            ea = gb.get("ea_recession") or {}
            if "current" in ea:
                pe = ea["current"]["p"]
                add(
                    "Recession probability, 12m (EA probit)",
                    pe,
                    "prob.",
                    vw.status_from(pe, (0.2, 0.35, 0.5)),
                )
        if bank == "boj":
            jp = cvb["jgb"].dropna()
            add("JGB 10Y, 12-month change", float(100 * (jp.iloc[-1] - jp.iloc[-13])), "bp", "good")
        stance = "below" if pgap > 0 else "above"  # pgap = rule - actual
        comments[bank] = (
            f"{bank.upper()}: {pb['panel']['ids']['infl_label']} inflation is {cur['pi']:.1f}% "
            f"({infl_gap:+.1f} pp vs target); the policy rate ({cur['i']:.2f}%) is {abs(pgap):.2f} pp {stance} a Taylor (1993) "
            f"prescription with r* at the middle of the {lo:.2f}-{hi:.2f}% range."
        )
    score = pd.DataFrame(rows)
    # what changed over the last 5 business days
    changes = pd.DataFrame(
        [
            {"indicator": "US 2Y yield", "change": _chg("DGS2", 5, "bp"), "unit": "bp"},
            {"indicator": "US 10Y yield", "change": _chg("DGS10", 5, "bp"), "unit": "bp"},
            {"indicator": "10Y breakeven", "change": _chg("T10YIE", 5, "bp"), "unit": "bp"},
            {"indicator": "Euro area 2Y (AAA)", "change": _chg("EA_YC_2Y", 5, "bp"), "unit": "bp"},
            {"indicator": "Broad dollar", "change": _chg("DTWEXBGS", 5, "pct"), "unit": "%"},
            {"indicator": "EURUSD", "change": _chg("EURUSD", 5, "pct"), "unit": "%"},
            {"indicator": "USDJPY", "change": _chg("USDJPY", 5, "pct"), "unit": "%"},
            {"indicator": "S&P 500", "change": _chg("SPX", 5, "pct"), "unit": "%"},
            {"indicator": "Baa-10Y credit spread", "change": _chg("BAA10Y", 5, "bp"), "unit": "bp"},
        ]
    ).set_index("indicator")
    wk = gb["weekly"]
    nowcast_change = (
        float(wk["change"].iloc[-1]) if "change" in wk and wk["change"].notna().iloc[-1] else np.nan
    )
    # priced vs model (Fed)
    init = sb["init"]
    q_i = sr["q_i"]
    pvm = [
        {
            "bank": "FED",
            "item": "Policy rate in 4 quarters",
            "priced": sb["priced_12m"],
            "model (median)": q_i.iloc[3][0.5],
            "model 68% low": q_i.iloc[3][0.16],
            "model 68% high": q_i.iloc[3][0.84],
            "priced source": sb["priced_src"],
        }
    ]
    model_2y = float(sr["mean_i"].mean())
    pvm.append(
        {
            "bank": "FED",
            "item": "2Y yield (avg expected policy over 8Q)",
            "priced": float(panels.monthly("DGS2").dropna().iloc[-1]),
            "model (median)": model_2y,
            "model 68% low": float(sr["q_i"][0.16].mean()),
            "model 68% high": float(sr["q_i"][0.84].mean()),
            "priced source": "FRED DGS2",
        }
    )
    pvm.append(
        {
            "bank": "FED",
            "item": "10Y yield (engine, next quarter)",
            "priced": float(panels.monthly("DGS10").dropna().iloc[-1]),
            "model (median)": float(sr["q_y10"].iloc[0][0.5]),
            "model 68% low": float(sr["q_y10"].iloc[0][0.16]),
            "model 68% high": float(sr["q_y10"].iloc[0][0.84]),
            "priced source": "FRED DGS10",
        }
    )
    for bank in ("ecb", "boj"):
        pb = policy_bundle(bank)
        rf = pb["rf_full"].value
        if rf is None:
            continue
        t = rf["estimate"]
        c_gap = t["c (output gap)"] if t["c (output gap)"] == t["c (output gap)"] else 0.0
        target_rate = t["a"] + t["b (inflation)"] * pb["current"]["pi"] + c_gap * pb["current"]["y"]
        priced = pb["current"]["y2"]
        pvm.append(
            {
                "bank": bank.upper(),
                "item": "Policy rate (reaction-function long-run target)",
                "priced": priced if priced is not None else np.nan,
                "model (median)": target_rate,
                "model 68% low": np.nan,
                "model 68% high": np.nan,
                "priced source": "2Y AAA yield proxy" if priced is not None else "not available",
            }
        )
    pvm = pd.DataFrame(pvm)
    # market confirmation of the model's policy direction
    d4 = float(sr["mean_i"].iloc[3] - init["i"])
    view = "tightening" if d4 > 0.125 else "easing" if d4 < -0.125 else "on hold"
    moves = {
        "2Y yield": _chg("DGS2", 20, "bp"),
        "10Y breakeven": _chg("T10YIE", 20, "bp"),
        "Broad dollar": _chg("DTWEXBGS", 20, "pct"),
        "Credit spread": _chg("BAA10Y", 20, "bp"),
        "S&P 500": _chg("SPX", 20, "pct"),
    }
    conf = vw.market_confirmation(moves, view) if view != "on hold" else pd.DataFrame()
    cal = [e for e in calendar().events if e.date >= pd.Timestamp(gb["as_of"]).date()][:4]
    catalysts = [f"{e.date}: {e.label}{'' if e.verified else ' (date unverified)'}" for e in cal]
    nc = gb["nowcast"]
    evidence = [
        comments["fed"],
        f"GDP nowcast for {nc['target']}: {nc['point']:.1f}% annualised (68% band {nc['lo68']:.1f} to {nc['hi68']:.1f}).",
        f"Financial-conditions gap {fcb['gap']['gap']:+.2f} pp of growth (FCI-lite; positive = more tightening needed to close the output gap).",
        f"12-month recession probability {100 * gb['recession'].value:.0f}% (probit, {gb['recession'].extra['episodes']} episodes in sample).",
    ]
    view_txt = {
        "tightening": "The models imply further Fed tightening over the next four quarters",
        "easing": "The models imply Fed easing over the next four quarters",
        "on hold": "The models imply a broadly unchanged Fed policy rate over the next four quarters",
    }[view]
    vt = vw.view_template(
        view=f"{view_txt} (probability-weighted mean change {d4:+.2f} pp).",
        evidence=evidence,
        priced=f"Priced policy rate in 12 months: {sb['priced_12m']:.2f}% ({sb['priced_src']}); model median {q_i.iloc[3][0.5]:.2f}%.",
        change_view=[
            "Core inflation momentum (3m annualised) falling below target for two consecutive prints.",
            "A Sahm-type rise in unemployment.",
            "A sharp tightening of financial conditions (FCI-lite up 0.5 pp).",
        ],
        risks=[
            f"{sb['scenarios'][k]['label']} ({100 * v:.0f}%)"
            for k, v in sorted(sr["weights"].items(), key=lambda x: -x[1])
        ],
        catalysts=catalysts,
        implications=[
            f"A +25bp shift in the expected policy path is consistent with about {25 * sb['beta2'][0]:.0f}bp on the 2Y "
            f"and {25 * sb['beta10'][0]:.0f}bp on the 10Y (estimated sensitivities).",
            "Equity sensitivity to real yields is reported on the Transmission page with bands.",
        ],
    )
    return {
        "scorecard": score,
        "comments": comments,
        "changes": changes,
        "nowcast_change": nowcast_change,
        "priced_vs_model": pvm,
        "view": view,
        "confirmation": conf,
        "template": vt,
        "scenario": sr,
        "as_of": gb["as_of"],
    }


ARCHIVE_VARIABLES = {
    "US headline inflation yoy": ("CPIAUCSL", "yoy"),
    "EA headline inflation yoy": ("EA_HICP", "yoy"),
    "JP headline inflation yoy": ("JP_CPI", "yoy"),
    "US real GDP growth q/q annualised": ("GDPC1", "qoq_ann"),
}


def archive_outcomes() -> dict[str, pd.Series]:
    """Realised values (latest vintage) for every archived variable, indexed by target date."""
    out = {}
    for var, (sid, kind) in ARCHIVE_VARIABLES.items():
        s = try_series(sid)
        if s is None:
            continue
        out[var] = 100 * (s / s.shift(12) - 1) if kind == "yoy" else 400 * np.log(s).diff()
    return out


def track_record() -> tuple[pd.DataFrame, pd.DataFrame]:
    from macro import archive

    return archive.track_record(archive.read(), archive_outcomes())


# ------------------------------------------------------------------ systematic portfolio
PORTFOLIO_VARIANTS: dict[str, dict[str, Any]] = {
    "full model": {},
    "long only (H35)": {"long_only": True},
    "no tail hedge (H34)": {"tail_hedge": False},
    "no drawdown overlay": {"overlay": False},
    "no views, no overlay (core)": {"views": False, "overlay": False, "tail_hedge": False},
    "v0.2 style: long only, monthly, trend/macro/micro": {
        "long_only": True,
        "rebalance": "monthly",
        "tail_hedge": False,
        "families": ("trend", "macro", "micro"),
    },
}


def _committee_decisions() -> pd.DataFrame:
    from macro import fund_process as fp

    try:
        return fp.read_decisions()
    except Exception:  # noqa: BLE001 - an unreadable registry must not stop the portfolio
        return pd.DataFrame()


def portfolio_inputs():
    """Weekly USD returns, macro factors, fundamentals and news tone for src/macro/portfolio.py."""
    from macro import portfolio as pf

    cfg = pf.load_config()
    px = pf.usd_prices(try_series, cfg)
    missing = [a for a in ("SPY", "AGG", "BIL", "EFA", "EEM") if a not in px]
    if missing:
        raise ValueError(f"portfolio prices missing: {', '.join(missing)}")
    sox = try_series("SOX")
    if sox is not None:
        px["SOX"] = sox.dropna()
    r = pf.weekly_returns(px, try_series("DGS3MO"))
    stress = markets_bundle()["stress"].value
    macro = pf.macro_factors(try_series("EBP"), try_series("CPILFESL"), stress)
    fund = {k: s for k in ("MU_REV", "MU_GP", "NVDA_REV", "NVDA_GP") if (s := try_series(k)) is not None}
    tone = {
        k: s
        for k in ("NEWS_TONE_MEMORY", "NEWS_TONE_RECESSION", "NEWS_TONE_INFLATION", *pf.NEWS_TONE_OF.values())
        if (s := try_series(k)) is not None
    }
    regime = pf.regime_series(try_series("INDPRO"), try_series("CPIAUCSL"))
    carry = pf.carry_frame(try_series).reindex(r.index, method="ffill")
    hedge = pd.DataFrame()
    vix = try_series("VIXCLS")
    if vix is not None and "SPY" in px:
        wk = lambda s: s.dropna().resample("W-FRI").last()  # noqa: E731
        hedge = pd.DataFrame({"spot": wk(px["SPY"]), "vix": wk(vix), "rate": wk(try_series("DGS3MO"))})
        hedge["stress"] = stress.resample("W-FRI").last() if stress is not None else 0.0
        hedge["trend"] = pf.trend_series(r["SPY"])
        if "SOX" in px:  # SOX put proxy (H42): spot and its volatility relative to the S&P 500
            hedge["sox_spot"] = wk(px["SOX"])
            hedge["sox_vol_ratio"] = (r["SOX"].rolling(26).std() / r["SPY"].rolling(26).std()).clip(1.0, 4.0)
        hedge = hedge.reindex(r.index).ffill().dropna(subset=["spot", "vix", "rate"])
    return (
        cfg,
        px,
        pf.Inputs(
            r=r,
            macro=macro.reindex(r.index, method="ffill"),
            fundamentals=fund,
            tone=tone,
            regime=regime,
            carry=carry,
            house=pf.load_house_views(),
            committee=_committee_decisions(),
            hedge=hedge,
            positioning={
                sid: s for sid in set(pf.POSITIONING_OF.values()) if (s := try_series(sid)) is not None
            },
            events=pf.load_events(fundamentals=fund),
        ),
    )


def _portfolio_tests(inp, cfg) -> dict:
    """Pre-registered signal tests H29 (memory cycle) and H30 (news tone)."""
    from macro import portfolio as pf

    r = inp.r
    mem = [a for a in pf.MEMORY_BASKET if a in r]
    out: dict = {}
    if mem and "SOX" in r:
        rel = r[mem].mean(axis=1) - r["SOX"]
        fwd13 = (1 + rel).rolling(13).apply(np.prod, raw=True).shift(-13) - 1
        cyc = pf.memory_cycle(inp.fundamentals.get("MU_REV"))
        if not cyc.empty:
            sig = cyc.copy()
            sig.index = [r.index[r.index.searchsorted(d)] if d <= r.index[-1] else pd.NaT for d in sig.index]
            sig = sig[sig.index.notna()]
            out["H29 memory cycle"] = pf.information_coefficient(sig, fwd13.reindex(sig.index))
        fwd4 = (1 + rel).rolling(4).apply(np.prod, raw=True).shift(-4) - 1
        tm = inp.tone.get("NEWS_TONE_MEMORY")
        if tm is not None:
            w = tm.dropna().resample("W-FRI").mean()
            z = (w - w.rolling(52).mean()) / w.rolling(52).std()
            out["H30 news: memory tone"] = pf.information_coefficient(
                z.iloc[::4], fwd4.reindex(z.index).iloc[::4]
            )
    trec = inp.tone.get("NEWS_TONE_RECESSION")
    if trec is not None and "SPY" in r:
        w = trec.dropna().resample("W-FRI").mean()
        z = (w - w.rolling(52).mean()) / w.rolling(52).std()
        fwd = (1 + r["SPY"]).rolling(4).apply(np.prod, raw=True).shift(-4) - 1
        out["H30 news: recession tone"] = pf.information_coefficient(
            z.iloc[::4], fwd.reindex(z.index).iloc[::4]
        )
    return out


def _hedge_now(inp, target: pd.Series, cfg: dict) -> dict:
    """The tail hedge the rules would buy at the next monthly roll, at today's VIX."""
    from macro import portfolio as pf

    if inp.hedge.empty or "tail_hedge" not in cfg["model"]:
        return {}
    hx = inp.hedge.iloc[-1]
    th = cfg["model"]["tail_hedge"]
    ratio = pf.hedge_ratio(float(hx["stress"]), float(hx["trend"]), cfg)
    eq = max(
        float(target[[a for a in target.index if cfg["universe"][a]["sleeve"] in pf.EQUITY_SLEEVES]].sum()), 0
    )
    prem = pf.bs_put(
        1.0,
        th["moneyness"],
        4 / pf.WEEKS,
        float(hx["rate"]) / 100,
        float(hx["vix"]) / 100 * (1 + th["skew_premium"]),
    )
    return {
        "hedge ratio": ratio,
        "hedged share of NAV": ratio * eq,
        "premium (% of NAV)": ratio * eq * prem,
        "VIX": float(hx["vix"]),
    }


def portfolio_bundle(force: bool = False) -> dict:
    """Systematic balanced portfolio: walk-forward backtest with ablations, pre-registered tests,
    the current target and its risk, and the paper book (src/macro/portfolio.py, portfolio_live.py)."""
    from macro import portfolio as pf
    from macro import portfolio_live as pl
    from macro import stress_test as stt
    from macro.versions import MODEL_VERSIONS

    def compute() -> dict:
        cfg, px, inp = portfolio_inputs()
        r = inp.r
        news_h32 = pf.news_test(r, inp.tone)
        cfg["model"]["confidence"]["news"] = pf.news_confidence(news_h32)  # pre-registered gate (H32)
        cfg["model"]["confidence"]["committee"] = pf.committee_confidence(inp.committee)  # Brier gate (H52)
        bench = pf.benchmark_returns(r, cfg)
        cash = r["BIL"]
        # The 20-year walk-forward (6 variants, weekly) takes minutes: it runs once a day; the other
        # refreshes reuse it and only recompute today's target, risk and trades.
        prev = results.previous("portfolio")
        fresh = (
            isinstance(prev, dict)
            and prev.get("version") == MODEL_VERSIONS["portfolio"]
            and pd.Timestamp.now(tz="UTC") - prev.get("backtest_computed", pd.Timestamp(0, tz="UTC"))
            < pd.Timedelta(hours=20)
        )
        if fresh and isinstance(prev, dict):
            runs, alt, bt_time = prev["backtests"], prev["alternative_returns"], prev["backtest_computed"]
        else:
            from macro.utils import is_demo

            variants = PORTFOLIO_VARIANTS
            if is_demo():  # synthetic data: two variants are enough to exercise the code
                variants = {
                    k: v for k, v in PORTFOLIO_VARIANTS.items() if k in ("full model", "long only (H35)")
                }
            runs = {k: pf.backtest(inp, cfg, **v) for k, v in variants.items()}
            alt = {k: pf.backtest_rule(inp, cfg, fn) for k, fn in pf.ALTERNATIVES.items()}
            bt_time = pd.Timestamp.now(tz="UTC")
        start = runs["full model"]["returns"].index[0]
        b = bench.loc[start:]
        table = pd.DataFrame({k: pf.metrics(v["returns"], cash, b) for k, v in runs.items()})
        table["benchmark 60/40"] = pd.Series(pf.metrics(b, cash))
        alternatives = pd.DataFrame({k: pf.metrics(v.loc[start:], cash, b) for k, v in alt.items()})
        alternatives["our model"] = table["full model"]
        alternatives["benchmark 60/40"] = table["benchmark 60/40"]
        active = {k: (v["returns"] - b).dropna() for k, v in runs.items()}
        active |= {k: (v.loc[start:] - b).dropna() for k, v in alt.items()}
        trial_sr = [float(a.mean() / a.std()) for a in active.values() if a.std() > 0]
        dsr = pf.deflated_sharpe(active["full model"], trial_sr)
        # current target, with the overlay state of the paper book
        book = pl.read_book()
        nav, drifted = pl.paper_nav(book, px)
        dd = float(1 - nav.iloc[-1] / nav.max()) if not nav.empty else 0.0
        state = int(book["overlay"].iloc[-1]) if not book.empty else 0
        state = pf.overlay_scale(dd, state, cfg)
        t = r.index[-1]
        cur = drifted  # empty before the first paper rebalance: the first trades build the book
        # committee powers (fund_process.add_action): de-risk the volatility budget, freeze instruments
        from macro import fund_process as fpw
        from macro.utils import is_demo as _demo

        today_c = px.index[-1] if _demo() else pd.Timestamp.today().normalize()
        acts = fpw.active_actions(fpw.read_actions(), today_c)
        vol_scale = pf.scale_of(state, cfg) * acts["derisk"]
        tg = pf.target_at(inp, t, cfg, vol_scale=vol_scale, w_prev=cur if not cur.empty else None)
        target = (
            pf.apply_band(tg["weights"], cur, cfg["model"]["no_trade_band"])
            if not drifted.empty
            else tg["weights"]
        )
        target = fpw.apply_freeze(target, cur, [a for a in acts["frozen"] if a in target.index])
        # what the committee's views change in the book: the same target without the committee family
        no_c = pf.target_at(
            inp,
            t,
            cfg,
            families=tuple(f for f in pf.FAMILIES if f != "committee"),
            vol_scale=vol_scale,
            w_prev=cur if not cur.empty else None,
        )["weights"]
        committee_impact = fpw.committee_impact(tg["weights"], no_c)
        risk = pf.risk_report(target, tg["cov"], tg["w_eq"], r)
        # contribution of each view family to expected returns
        contrib = {}
        for fam in tg["views"]:
            mu_wo, _ = pf.black_litterman(
                tg["cov"], tg["w_eq"], {k: v for k, v in tg["views"].items() if k != fam}, cfg
            )
            contrib[fam] = tg["mu"] - mu_wo
        # scenarios: conditional moves from the weekly covariance, in percent
        wk = tg["cov"] / pf.WEEKS * 1e4  # (% per week)²
        scen = {}
        for name, shock in (
            ("US equities −10%", {"SPY": -10.0}),
            ("Long Treasuries −8% (rates shock)", {"TLT": -8.0}),
            ("Memory bust: SK Hynix −25%", {"HYNIX": -25.0}),
            ("Gold +10%", {"GLD": 10.0}),
        ):
            sh = {k: v for k, v in shock.items() if k in wk.index}
            if not sh:
                continue
            cd = stt.conditional(wk, sh, 1.0)
            moves = pd.concat([pd.Series(sh), cd["expected move"]])
            scen[name] = float((target.reindex(moves.index).fillna(0) * moves).sum())
        episodes = {}
        for name, a, e, _ in stt.EPISODES:
            seg = r.loc[a:e, target.index]
            if seg.empty or seg.notna().mean().mean() < 0.5:
                continue
            port = (1 + seg.fillna(0) @ target).prod() - 1
            bseg = (1 + bench.loc[a:e]).prod() - 1
            episodes[name] = {"portfolio (current weights)": port, "benchmark": bseg}
        # forward stress tests with limits, and loss post-mortems (src/macro/fund_process.py)
        from macro import fund_process as fp

        w_bench = pd.Series(cfg.get("equilibrium", {}), dtype=float)
        th = cfg["model"].get("tail_hedge") or {}
        hn = _hedge_now(inp, target, cfg)
        forward = fp.forward_stress(
            target, w_bench, tg["cov"], fp.load_scenarios(), hn | {"moneyness": th.get("moneyness", 0.95)}
        )
        held = pl.holdings_at(book)
        pm_weights = held if len(held) >= 2 else runs["full model"]["weights"]
        pm_source = "paper book" if len(held) >= 2 else "backtest (full model)"
        lose = fp.losers(pm_weights, r, threshold=0.01, weeks=4)
        vw = pd.DataFrame(tg["views"])
        post_mortems = [
            fp.post_mortem(a, pm_weights, r, cfg, 4, vw) | {"loss": float(v)} for a, v in lose.items()
        ]
        # performance by period (week, month, year to date, calendar years) of the model and the 60/40
        perf_series = {"model (backtest)": runs["full model"]["returns"], "benchmark 60/40": b}
        if len(nav) > 1:
            perf_series["paper book"] = nav.pct_change().dropna()
        performance = fp.performance_summary(perf_series)
        calendar = fp.calendar_table(runs["full model"]["returns"], b)
        # operational checks (src/macro/fund_checks.py): funds one can buy, liquidity, model health
        from macro import fund_checks as fchk

        fund_r = {}
        for k in fchk.FUND_BENCHMARKS:
            if k in r:
                fund_r[k] = r[k]
            elif (s := try_series(k)) is not None:
                fund_r[k] = pf.weekly_returns(s.dropna().to_frame(k))[k]
        fund_table = fchk.fund_benchmarks(runs["full model"]["returns"], b, cash, fund_r, pf.metrics)
        lq = cfg.get("liquidity", {})
        liquidity = fchk.liquidity(
            target,
            lq.get("adv_usd", {}),
            float(cfg["live"].get("notional_usd", 1e8)),
            lq.get("participation", 0.10),
            lq.get("max_days", 1.0),
            lq.get("max_share_adv", 0.01),
        )
        health = fchk.model_health(
            runs["full model"],
            r,
            target,
            cfg,
            risk,
            tg["status"],
            pf.scale_of(state, cfg),
            nav if not nav.empty else None,
        )
        from macro.utils import is_demo

        today = px.index[-1] if is_demo() else pd.Timestamp.today().normalize()  # demo data end in the past
        due = pl.rebalance_due(book, today, state, cfg)
        stale = pl.stale_assets(px, target.index[target.abs() > 1e-6], today, cfg["live"]["stale_days"])
        return {
            "config": cfg,
            "backtests": runs,
            "benchmark": b,
            "metrics": table,
            "alternatives": alternatives,
            "alternative_returns": alt,
            "backtest_computed": bt_time,
            "deflated_sharpe": dsr,
            "trials": len(trial_sr),
            "tests": _portfolio_tests(inp, cfg) | {"H32 company news tone (gate)": news_h32},
            "news_confidence": cfg["model"]["confidence"]["news"],
            "committee_confidence": cfg["model"]["confidence"]["committee"],
            "committee_actions": acts,
            "committee_impact": committee_impact,
            "committee_views": tg["views"].get("committee", pd.Series(dtype=float)),
            "target": target,
            "target_status": tg["status"],
            "views": tg["views"],
            "mu": tg["mu"],
            "pi": tg["pi"],
            "w_eq": tg["w_eq"],
            "cov": tg["cov"],
            "view_contribution": pd.DataFrame(contrib),
            "micro_table": pf.micro_table(
                r.loc[:t],
                [a for a in tg["cov"].index if cfg["universe"][a]["sleeve"] == "semis"],
                inp.fundamentals,
                t,
            ),
            "macro_now": inp.macro.loc[:t].iloc[-1] if not inp.macro.empty else pd.Series(dtype=float),
            "macro_history": inp.macro,
            "tone": inp.tone,
            "risk": risk,
            "fund_benchmarks": fund_table,
            "fund_benchmark_labels": dict(fchk.FUND_BENCHMARKS),
            "liquidity": liquidity,
            "liquidity_as_of": lq.get("as_of"),
            "health": health,
            "scenarios": pd.Series(scen),
            "episodes": pd.DataFrame(episodes).T,
            "overlay_state": state,
            "exposures": pf.factor_exposures(target, r),
            "risk_budget": pf.risk_budget(target, tg["cov"], r, cfg),
            "style_exposures": pf.style_exposures(target, r),
            "alpha_decomposition": pf.alpha_decomposition(runs["full model"]["returns"], r, b),
            "gross": float(target.abs().sum()),
            "net_equity": float(
                target[[a for a in target.index if cfg["universe"][a]["sleeve"] in pf.EQUITY_SLEEVES]].sum()
            ),
            "hedge_now": hn,
            "forward_stress": forward,
            "performance": performance,
            "calendar_returns": calendar,
            "post_mortems": post_mortems,
            "post_mortem_source": pm_source,
            "house_views": inp.house,
            "paper_nav": nav,
            "paper_drawdown": dd,
            "current": cur,
            "trades": pl.trades(target, cur, cfg["model"]["no_trade_band"]),
            "rebalance_due": due,
            "stale": stale,
            "version": MODEL_VERSIONS["portfolio"],
            "as_of": t,
            "prices_as_of": {a: px[a].dropna().index[-1] for a in target.index if a in px},
        }

    return load_or_compute("portfolio", compute, force=force)
