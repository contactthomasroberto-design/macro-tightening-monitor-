"""Construction lab: H66-H69, pre-registered on 17/12/2026 before any run (GitHub Actions, no AI).

MACRO_MODE=live python scripts/construction_lab.py   # docs/research/quant/construction.md,
                                                     # archive/quant_lab/construction.json,
                                                     # archive/quant_lab/family_ic_horizons.csv

H66  each family measured asset by asset, through time, at 1, 4, 13 and 26 weeks (signal_research).
H67  TREND against the AQR time-series momentum factor (public data set, read-only, not stored) and
     against DBMF and KMLM, monthly, over their common periods.
H68  TREND sized on its covariance (strategies.covariance_sized) against target/√n, same signal.
H69  no-view baselines that mean something: ERC and HRP without cash, strategies or the owner's picks,
     scaled monthly to the 60/40's ex-ante volatility (leverage ≤ 2).
"""

from __future__ import annotations

import copy
import dataclasses
import io
import json

import numpy as np
import pandas as pd
import requests

import _bootstrap  # noqa: F401
from macro import pipeline, strategies
from macro import portfolio as pf
from macro import signal_research as sr
from macro.config import ROOT

OUT = ROOT / "docs" / "research" / "quant" / "construction.md"
JSON = ROOT / "archive" / "quant_lab" / "construction.json"
IC_CSV = ROOT / "archive" / "quant_lab" / "family_ic_horizons.csv"
AQR_URL = (
    "https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx"
)
RECENT = "2019-01-01"


def md(df: pd.DataFrame, digits: int = 3) -> str:
    d = df.reset_index() if df.index.name or not isinstance(df.index, pd.RangeIndex) else df
    fmt = lambda v: f"{v:.{digits}f}" if isinstance(v, float) else str(v)  # noqa: E731
    return "\n".join(
        ["| " + " | ".join(map(str, d.columns)) + " |", "|" + "---|" * len(d.columns)]
        + ["| " + " | ".join(fmt(v) for v in r) + " |" for r in d.itertuples(index=False)]
    )


def aqr_tsmom() -> pd.Series | None:
    """Monthly excess returns of AQR's TSMOM factor (all assets); None when unavailable."""
    try:
        resp = requests.get(AQR_URL, timeout=60, headers={"User-Agent": "research-lab"})
        resp.raise_for_status()
        d = pd.read_excel(io.BytesIO(resp.content), "TSMOM Factors", header=None)
        head = d.index[d.iloc[:, 1].astype(str).str.strip() == "TSMOM"][0]
        s = d.iloc[head + 1 :, [0, 1]].dropna()
        return pd.Series(s.iloc[:, 1].astype(float).to_numpy(), index=pd.to_datetime(s.iloc[:, 0])).to_period(
            "M"
        )
    except Exception as exc:  # noqa: BLE001 - a missing external file must not stop the lab
        print(f"AQR TSMOM unavailable: {exc}")
        return None


def monthly_excess(daily_nav: pd.Series, cash_daily: pd.Series) -> pd.Series:
    r = daily_nav.pct_change(fill_method=None).dropna()
    ex = r - cash_daily.reindex(r.index).fillna(0.0)
    return ((1 + ex).groupby(ex.index.to_period("M")).prod() - 1).iloc[1:-1]


def daily_stats(nav: pd.Series, cash_daily: pd.Series) -> dict:
    r = nav.pct_change(fill_method=None).dropna()
    ex = r - cash_daily.reindex(r.index).fillna(0.0)
    dd = nav / nav.cummax() - 1
    return {
        "from": f"{r.index[0]:%Y-%m}",
        "annual return": float(nav.iloc[-1] / nav.iloc[0]) ** (252 / len(r)) - 1,
        "volatility": float(r.std() * np.sqrt(252)),
        "Sharpe": float(ex.mean() / r.std() * np.sqrt(252)),
        "max drawdown": float(dd.min()),
    }


def corr(a: pd.Series, b: pd.Series) -> tuple[float, int]:
    d = pd.concat([a, b], axis=1, join="inner").dropna()
    return (float(d.corr().iloc[0, 1]), len(d)) if len(d) >= 24 else (np.nan, len(d))


def weekly_from_nav(nav: pd.Series, index: pd.DatetimeIndex) -> pd.Series:
    return nav.resample("W-FRI").last().pct_change(fill_method=None).reindex(index)


def summary(ret: pd.Series, cash: pd.Series) -> dict:
    m = pf.metrics(ret, cash)
    rec = ret.loc[RECENT:]
    return {
        "annual return": m["annual return"],
        "volatility": m["volatility"],
        "Sharpe": m["Sharpe"],
        f"Sharpe since {RECENT[:4]}": pf.metrics(rec, cash)["Sharpe"],
        "max drawdown": m["max drawdown"],
    }


def main() -> int:
    day = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    cfg, px, inp = pipeline.portfolio_inputs()
    r = inp.r
    cash_w = r["BIL"]
    assets = [a for a in cfg["universe"] if a in r.columns]
    start = pd.Timestamp(cfg["backtest"]["start"])
    res: dict = {"date": day}
    md_parts = [f"# Laboratoire de construction (H66-H69), {day}", ""]

    # ---------------------------------------------------------------- H66
    weeks = r.index[(r.index > start) & (r.index <= r.index[-1])]
    views = {s: pf._views_cached(inp, s, assets, cfg) for s in weeks}
    panels = {
        f: pd.DataFrame({s: v[f] for s, v in views.items() if f in v}).T.reindex(columns=assets)
        for f in pf.IC_FAMILIES
    }
    sleeves = {a: cfg["universe"][a].get("sleeve", "") for a in assets}
    tab = sr.ic_table(panels, r[assets], sleeves)
    IC_CSV.parent.mkdir(parents=True, exist_ok=True)
    tab.round(4).to_csv(IC_CSV, index=False)
    read = sr.reading(tab)
    res["H66"] = read.round(3).reset_index().to_dict("records")
    md_parts += [
        "## H66 : chaque famille mesurée actif par actif, à plusieurs horizons",
        "",
        "IC en série temporelle (rang du score contre rendement futur normalisé par la volatilité), dates "
        "non chevauchantes ; t sur les mêmes dates. Lecture fixée avant le premier calcul : « lente » si l'IC à "
        "26 semaines est positif et dépasse l'IC à 1 semaine ; « sans preuve » si |t| < 2 à tous les horizons.",
        "",
        md(read),
        "",
        "Détail par classe d'actifs : `archive/quant_lab/family_ic_horizons.csv`.",
        "",
    ]

    # ---------------------------------------------------------------- H67 and H68
    spec = cfg.get("strategies") or {}
    cash_d = strategies._cash(px, spec.get("cash", "BIL"))
    nav_now = px["TREND"].dropna()
    alt = copy.deepcopy(spec)
    alt["sleeves"] = {"TREND": dict(spec["sleeves"]["TREND"], sizing="covariance")}
    nav_new = strategies.build(px.drop(columns=["TREND", "CRISIS"], errors="ignore"), alt)["TREND"]
    common = nav_now.index.intersection(nav_new.index)
    s_now = daily_stats(nav_now.loc[common], cash_d)
    s_new = daily_stats(nav_new.loc[common], cash_d)
    m_now, m_new = monthly_excess(nav_now, cash_d), monthly_excess(nav_new, cash_d)
    aqr = aqr_tsmom()
    comp = {}
    for name, ref in {
        "AQR TSMOM": aqr,
        "DBMF": monthly_excess(px["DBMF"].dropna(), cash_d) if "DBMF" in px else None,
        "KMLM": monthly_excess(px["KMLM"].dropna(), cash_d) if "KMLM" in px else None,
    }.items():
        if ref is None:
            continue
        c0, n0 = corr(m_now, ref)
        c1, n1 = corr(m_new, ref)
        comp[name] = {"TREND actuel": c0, "TREND H68": c1, "mois": max(n0, n1)}
    comp_df = pd.DataFrame(comp).T
    c_aqr = comp.get("AQR TSMOM", {}).get("TREND actuel", np.nan)
    res["H67"] = {
        "correlations": comp_df.round(3).reset_index().to_dict("records"),
        "faithful": None if np.isnan(c_aqr) else bool(c_aqr >= 0.5),
    }
    h68 = bool(
        0.08 <= s_new["volatility"] <= 0.12
        and s_new["Sharpe"] >= s_now["Sharpe"]
        and s_new["max drawdown"] > s_now["max drawdown"]
    )
    res["H68"] = {"confirmed": h68, "current": s_now, "covariance": s_new}
    trend_tab = pd.DataFrame({"actuel (cible/√n)": s_now, "H68 (covariance)": s_new}).T
    md_parts += [
        "## H67 : TREND est-il un vrai suivi de tendance ?",
        "",
        "Corrélation mensuelle des rendements excédentaires (périodes communes). Lecture fixée : ≥ 0,5 avec le "
        "facteur TSMOM d'AQR → construction fidèle ; < 0,5 → implémentation suspecte. Source : AQR, "
        "« Time Series Momentum: Factors, Monthly » (Moskowitz, Ooi et Pedersen 2012), lu sans être stocké.",
        "",
        md(comp_df) if len(comp_df) else "Données de référence indisponibles.",
        "",
        f"Verdict H67 : **{'construction fidèle' if res['H67']['faithful'] else ('implémentation suspecte' if res['H67']['faithful'] is False else 'non mesuré')}**.",
        "",
        "## H68 : TREND dimensionné sur sa covariance",
        "",
        "Même signal, mêmes marchés, mêmes coûts ; seul le dimensionnement change. Confirmé si volatilité "
        "réalisée entre 8 % et 12 %, Sharpe ≥ actuel et perte maximale meilleure.",
        "",
        md(trend_tab),
        "",
        f"Verdict H68 : **{'confirmé' if h68 else 'non confirmé'}**.",
        "",
    ]

    # effect on the model (information only, not a criterion)
    r2 = r.copy()
    r2["TREND"] = weekly_from_nav(nav_new, r.index).fillna(r["TREND"])
    inp2 = dataclasses.replace(inp, r=r2, cache={})
    clean = pf.survivorship_free(cfg)
    eff = {
        "Modèle sans sélection, TREND actuel": summary(pf.backtest(inp, clean)["returns"], cash_w),
        "Modèle sans sélection, TREND H68": summary(pf.backtest(inp2, clean)["returns"], cash_w),
    }
    eff_df = pd.DataFrame(eff).T
    res["H68_model"] = eff_df.round(4).reset_index().to_dict("records")
    md_parts += [
        "Effet sur le modèle (information, pas un critère) :",
        "",
        md(eff_df),
        "",
    ]

    # ---------------------------------------------------------------- H69
    base = pf.baseline_universe(cfg)
    bench = pf.benchmark_returns(r, cfg)
    tv = pf.ex_ante_vol(bench)
    runs = {
        "Modèle sans sélection": pf.backtest(inp, clean)["returns"],
        "ERC à la volatilité du 60/40": pf.backtest_rule(
            inp, base, pf.equal_risk_contribution, target_vol=tv
        ),
        "HRP à la volatilité du 60/40": pf.backtest_rule(
            inp, base, pf.hierarchical_risk_parity, target_vol=tv
        ),
        "60/40": bench.loc[start:],
    }
    idx = runs["Modèle sans sélection"].index
    for k in runs:
        runs[k] = runs[k].reindex(idx).dropna()
    base_tab = pd.DataFrame({k: summary(v, cash_w) for k, v in runs.items()}).T
    m0 = base_tab.loc["Modèle sans sélection"]
    beats = all(
        m0["Sharpe"] > base_tab.loc[b, "Sharpe"]
        and m0[f"Sharpe since {RECENT[:4]}"] > base_tab.loc[b, f"Sharpe since {RECENT[:4]}"]
        for b in ("ERC à la volatilité du 60/40", "HRP à la volatilité du 60/40")
    )
    res["H69"] = {
        "model_beats_no_view_baselines": bool(beats),
        "table": base_tab.round(4).reset_index().to_dict("records"),
    }
    md_parts += [
        "## H69 : le modèle bat-il une allocation sans vues ?",
        "",
        "ERC et HRP sans liquidités, sans stratégies maison ni sélection du gérant, ramenées chaque mois à la "
        "volatilité ex ante du 60/40 (levier ≤ 2, financé au taux des bons du Trésor), mêmes coûts.",
        "",
        md(base_tab),
        "",
        f"Verdict H69 : **{'le modèle bat les deux références' if beats else 'le modèle ne bat pas les deux références'}**.",
        "",
    ]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(md_parts), encoding="utf-8")
    JSON.write_text(json.dumps(res, indent=1, default=str, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("H67", "H68", "H69")}, default=str)[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
