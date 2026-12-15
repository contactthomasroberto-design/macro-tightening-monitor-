"""Export the small files behind the fund dashboard (a claude.ai page) to docs/dashboard/.

MACRO_MODE=live python scripts/export_dashboard.py

Run by the refresh workflow after run_all.py, so it only reads computed results. Every file is a
plain CSV the dashboard attaches as a source:

- headline.csv    one row: date, model version, gross, net equity, overlay, volatility, VaR, ES, ...
- positions.csv   per instrument: name, sleeve, target and current weight, trade
- sleeves.csv     target weight by sleeve (long, short, net)
- backtest.csv    weekly walk-forward NAV of the model and its 60/40 benchmark (start = 100)
- paper.csv       daily NAV of the paper book since its first rebalance (start = 100), drawdown
- metrics.csv     backtest metrics, model vs benchmark
- scenarios.csv   stress scenarios on the current target (P&L in % of NAV)
- strategies.csv  in-house strategy sleeves (TREND, CRISIS): weekly NAV, start = 100
The fund's bets (archive/decisions.csv) and daily strategy record (archive/strategy_metrics.csv) are
attached as they are."""

from __future__ import annotations

import json

import numpy as np
import pandas as pd

import _bootstrap  # noqa: F401
from macro import explain as ex
from macro import portfolio as pf
from macro import portfolio_live as pl
from macro import site_panels as sp
from macro.config import ROOT
from macro.pipeline import portfolio_bundle

OUT = ROOT / "docs" / "dashboard"


def _f(x) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return None if not np.isfinite(v) else round(v, 6)


def price_date(b: dict) -> pd.Timestamp:
    """Last price date. b["as_of"] labels the current week by its Friday, which may be ahead."""
    dates = [pd.Timestamp(d) for d in (b.get("prices_as_of") or {}).values() if pd.notna(d)]
    return min(max(dates), pd.Timestamp(b["as_of"])) if dates else pd.Timestamp(b["as_of"])


def _clip_dates(df: pd.DataFrame, last: pd.Timestamp) -> pd.DataFrame:
    """A partial week labelled by its coming Friday is dated by its last price instead."""
    df.index = pd.DatetimeIndex([min(d, last) for d in df.index], name="date")
    return df[~df.index.duplicated(keep="last")]


def headline(b: dict) -> pd.DataFrame:
    risk = b.get("risk", {})
    nav = b.get("paper_nav", pd.Series(dtype=float))
    as_of = price_date(b)
    row = {
        "as_of": as_of.date().isoformat(),
        "version": b.get("version"),
        "target_status": b.get("target_status"),
        "gross": _f(b.get("gross")),
        "net_equity": _f(b.get("net_equity")),
        "overlay_state": int(b.get("overlay_state", 0)),
        "rebalance_due": bool(b.get("rebalance_due")),
        "volatility": _f(risk.get("volatility")),
        "benchmark_volatility": _f(risk.get("benchmark volatility")),
        "tracking_error": _f(risk.get("tracking error")),
        "var95_1w": _f(risk.get("VaR 95% (1 week)")),
        "es95_1w": _f(risk.get("expected shortfall 95% (1 week)")),
        "paper_return": _f(nav.iloc[-1] / nav.iloc[0] - 1) if len(nav) > 1 else None,
        "paper_drawdown": _f(-b.get("paper_drawdown", 0.0)),
        "paper_start": nav.index[0].date().isoformat() if len(nav) else None,
        "deflated_sharpe": _f(b.get("deflated_sharpe")),
        "stale_assets": " ".join(map(str, b.get("stale") or [])),
    }
    return pd.DataFrame([row])


def positions(b: dict, rets: pd.DataFrame | None = None) -> pd.DataFrame:
    """Target and current weights per instrument, with its day and year-to-date return (USD)."""
    uni = b["config"]["universe"]
    rets = rets if rets is not None else pd.DataFrame(columns=["d1", "ytd", "asof"])
    tgt = b["target"]
    cur = b.get("current", pd.Series(dtype=float))
    ids = sorted(set(tgt.index[tgt.abs() > 1e-5]) | set(cur.index[cur.abs() > 1e-5]))
    rows = []
    for a in ids:
        u = uni.get(a, {})
        t, c = float(tgt.get(a, 0.0)), float(cur.get(a, 0.0))
        rows.append(
            {
                "asset": a,
                "name": u.get("name", a),
                "sleeve": u.get("sleeve", ""),
                "target": round(t, 5),
                "current": round(c, 5),
                "trade": round(t - c, 5),
                "in_house": bool(u.get("synthetic", False)),
                "d1": _f(rets["d1"].get(a)) if a in rets.index else None,
                "ytd": _f(rets["ytd"].get(a)) if a in rets.index else None,
                "price_date": rets["asof"].get(a) if a in rets.index else None,
            }
        )
    return pd.DataFrame(rows).sort_values("target", key=abs, ascending=False)


def sleeves(pos: pd.DataFrame) -> pd.DataFrame:
    g = pos.groupby("sleeve")["target"]
    df = pd.DataFrame({"long": g.apply(lambda s: s[s > 0].sum()), "short": g.apply(lambda s: s[s < 0].sum())})
    df["net"] = df["long"] + df["short"]
    return df.round(5).reset_index().sort_values("net", ascending=False)


def _nav(r: pd.Series) -> pd.Series:
    return 100 * (1 + r.fillna(0.0)).cumprod()


def backtest(b: dict) -> pd.DataFrame:
    m = b["backtests"]["full model"]["returns"]
    bench = b["benchmark"].reindex(m.index)
    df = pd.DataFrame({"model": _nav(m), "benchmark": _nav(bench)})
    df["model_drawdown"] = df["model"] / df["model"].cummax() - 1
    df = _clip_dates(df, price_date(b))
    return df.round(4).reset_index()


def paper(b: dict) -> pd.DataFrame:
    nav = b.get("paper_nav", pd.Series(dtype=float))
    if nav.empty:
        return pd.DataFrame(columns=["date", "nav", "drawdown"])
    df = pd.DataFrame({"nav": 100 * nav / nav.iloc[0]})
    df["drawdown"] = df["nav"] / df["nav"].cummax() - 1
    df.index.name = "date"
    return df.round(5).reset_index()


def metrics(b: dict) -> pd.DataFrame:
    t = b["metrics"]
    keep = [k for k in t.index if not isinstance(t.loc[k, "full model"], (dict, list))]
    df = t.loc[keep, ["full model", "benchmark 60/40"]].rename(
        columns={"full model": "model", "benchmark 60/40": "benchmark"}
    )
    df.index.name = "metric"
    return df.apply(pd.to_numeric, errors="coerce").round(4).reset_index()


def scenarios(b: dict) -> pd.DataFrame:
    s = b.get("scenarios", pd.Series(dtype=float))
    s = pd.to_numeric(s, errors="coerce").dropna()
    return pd.DataFrame({"scenario": s.index, "pnl": s.round(5).to_numpy()}).sort_values("pnl")


def strategies_nav(last: pd.Timestamp) -> pd.DataFrame:
    from macro.pipeline import portfolio_inputs

    cfg, px, _ = portfolio_inputs()
    ids = [k for k, v in cfg["universe"].items() if v.get("synthetic")]
    if not ids:
        return pd.DataFrame(columns=["date"])
    df = px.reindex(columns=[i for i in ids if i in px]).dropna(how="all")
    df = df.resample("W-FRI").last().dropna(how="all")
    df = 100 * df / df.bfill().iloc[0]
    df = _clip_dates(df, last)
    return df.round(3).reset_index()


def bundles():
    """Cached getter of the computed macro bundles (SITE_PICKLES=<dir> reads stored results instead,
    for a local preview without recomputing)."""
    import os
    import pickle

    from macro import pipeline as pp

    calls = {
        "growth": pp.growth_bundle,
        "inflation": lambda: pp.inflation_bundle("US"),
        "inflation_ea": lambda: pp.inflation_bundle("EA"),
        "policy": lambda: pp.policy_bundle("fed"),
        "leading": pp.leading_bundle,
        "regimes": pp.regime_bundle,
        "scenarios": pp.scenario_bundle,
        "markets": pp.markets_bundle,
        "curves": pp.curves_bundle,
        "positioning": pp.positioning_bundle,
        "forecast_book": pp.forecast_book_bundle,
        "stress": pp.stress_bundle,
    }
    files = {"growth": "growth__US", "inflation": "inflation__US", "inflation_ea": "inflation__EA", "policy": "policy__fed",
             "leading": "leading__US", "regimes": "regimes__US", "scenarios": "scenarios__US", "markets": "markets__all",
             "curves": "curves__all", "positioning": "positioning__all", "forecast_book": "forecast_book__all",
             "stress": "stress_test__all"}  # fmt: skip
    cache: dict = {}
    src = os.environ.get("SITE_PICKLES")

    def get(name: str) -> dict:
        if name not in cache:
            if src:
                with open(f"{src}/{files[name]}.pkl", "rb") as fh:
                    cache[name] = pickle.load(fh)[1]
            else:
                cache[name] = calls[name]()
        return cache[name]

    return get


def attribution_table(px: pd.DataFrame, pos: pd.DataFrame) -> pd.DataFrame:
    """What each line of the paper book added to its NAV since the first rebalance, over the last month
    (21 trading days) and the last week (5), in share of NAV; reconciles exactly with paper.csv."""
    book = pl.read_book()
    if book.empty:
        return pd.DataFrame()
    nav, _ = pl.paper_nav(book, px)
    c = pl.contributions(book, px)
    if c.empty:
        return pd.DataFrame()
    meta = pos.set_index("asset") if "asset" in pos else pd.DataFrame()
    out = pd.DataFrame(
        {
            "since_start": pl.attribution(c, nav),
            "m1": pl.attribution(c, nav, 21),
            "w1": pl.attribution(c, nav, 5),
        }
    )
    out["sleeve"] = [meta["sleeve"].get(a, "") if "sleeve" in meta else "" for a in out.index]
    out["name"] = [meta["name"].get(a, "") if "name" in meta else "" for a in out.index]
    out = out.rename_axis("asset").reset_index().sort_values("since_start", ascending=False)
    total = {
        "asset": "TOTAL",
        "since_start": out["since_start"].sum(),
        "m1": out["m1"].sum(),
        "w1": out["w1"].sum(),
        "sleeve": "",
        "name": f"rendement du livre papier depuis le {nav.index[0]:%d/%m/%Y}",
    }
    return pd.concat([out, pd.DataFrame([total])], ignore_index=True).round(6)


def positioning_why(b: dict) -> tuple[pd.DataFrame, dict]:
    """Why the book is positioned as it is (src/macro/explain.py): each instrument's tilt against the
    60/40 and the share of each signal family pushing it, plus the headline sentences."""
    cfg = b["config"]
    cov = b.get("cov")
    if cov is None:
        raise ValueError("bundle without covariance (computed again at the next model run)")
    parts = ex.bl_parts(cov, b["w_eq"], b["views"], cfg)
    tilts = ex.family_tilts(parts, cov, float(cfg["model"]["risk_aversion"]))
    names = {a: v.get("name", a) for a, v in cfg["universe"].items()}
    drv = ex.drivers(b["target"], b["w_eq"], tilts, names)
    drv = drv[drv["active"].abs() >= 0.005].reset_index(drop=True)
    shares = ex.book_shares(drv)
    conf = {k: float(v) for k, v in cfg["model"]["confidence"].items() if float(v) > 0}
    out = {
        "as_of": str(price_date(b).date()),
        "sentences": ex.summary(drv, shares),
        "family_shares": {k: round(float(v), 4) for k, v in shares.items()},
        "confidence": conf,
        "committee_weight": float(b.get("committee_confidence", conf.get("committee", 0.0))),
        "families_active": len(conf),
        "families_budget": int(pf.load_config()["model"].get("max_families", 0)) or None,
        # backtestable families (walk-forward since 2005) against those measured forward only
        "tested_share": round(float(shares.reindex(list(pf.IC_FAMILIES)).fillna(0).sum()), 4)
        if len(shares)
        else None,
        "untested": sorted(f for f in conf if f not in pf.IC_FAMILIES),
    }
    return drv.round(5), out


def live_vs_backtest(b: dict) -> pd.DataFrame:
    """The paper book against the backtested model over the same weeks, both rebased to 1 at the book's
    first week: the gap is what the backtest does not cover (families without history, the committee's
    actions, timing of trades and data revisions)."""
    nav = b.get("paper_nav", pd.Series(dtype=float))
    runs = b.get("backtests") or {}
    if nav is None or len(nav) < 2 or "full model" not in runs:
        return pd.DataFrame(columns=["date", "paper book", "backtested model", "benchmark 60/40", "gap"])
    wk = nav.resample("W-FRI").last().dropna()
    start = wk.index[0]
    model = runs["full model"]["returns"].loc[start:]
    bench = b.get("benchmark", pd.Series(dtype=float)).loc[start:]
    model = model[model.index > start]
    bench = bench[bench.index > start]
    out = pd.DataFrame({"paper book": wk / wk.iloc[0]})
    out["backtested model"] = (1 + model).cumprod().reindex(out.index).ffill().fillna(1.0)
    out["benchmark 60/40"] = (1 + bench).cumprod().reindex(out.index).ffill().fillna(1.0)
    out["gap"] = out["paper book"] - out["backtested model"]
    return out.rename_axis("date").reset_index().assign(date=lambda d: d["date"].dt.date).round(6)


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    print("feeds:", sp.recent_feeds(OUT, ROOT / "archive"))
    b = portfolio_bundle()
    try:
        from macro.pipeline import try_series

        cfg = b["config"]
        ids = sorted(set(b["target"].index) | set(b.get("current", pd.Series(dtype=float)).index))
        usd = pf.usd_prices(try_series, cfg)
        rets = pf.asset_returns(usd, ids)
    except Exception as e:  # noqa: BLE001  (positions still export without returns)
        print(f"asset returns skipped: {e}")
        rets, usd = None, None
    pos = positions(b, rets)
    files = {
        "headline.csv": headline(b),
        "positions.csv": pos,
        "sleeves.csv": sleeves(pos),
        "backtest.csv": backtest(b),
        "paper.csv": paper(b),
        "metrics.csv": metrics(b),
        "scenarios.csv": scenarios(b),
    }
    try:
        files["strategies.csv"] = strategies_nav(price_date(b))
    except Exception as e:  # noqa: BLE001  (the dashboard shows the rest)
        print(f"strategies.csv skipped: {e}")
    if usd is not None:
        try:
            files["attribution.csv"] = attribution_table(usd, pos)
        except Exception as e:  # noqa: BLE001
            print(f"attribution.csv skipped: {e}")
    try:
        why, why_json = positioning_why(b)
        files["why.csv"] = why
        (OUT / "why.json").write_text(
            json.dumps(why_json, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )
    except Exception as e:  # noqa: BLE001
        print(f"why.csv skipped: {e}")
    try:
        files["live_vs_backtest.csv"] = live_vs_backtest(b)
    except Exception as e:  # noqa: BLE001
        print(f"live_vs_backtest.csv skipped: {e}")
    for name, df in files.items():
        df.to_csv(OUT / name, index=False)
    site = sp.Site(OUT)
    sp.portfolio_panels(site, b)
    get = bundles()
    sp.macro_panels(site, get)
    sp.market_panels(site, get)
    site.write(str(price_date(b).date()))
    print(f"{len(site.panels)} panels -> {OUT.relative_to(ROOT)}/panels.json")
    (OUT / "manifest.json").write_text(
        json.dumps({"as_of": str(price_date(b).date()), "files": sorted(files)}, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"{len(files)} files -> {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
