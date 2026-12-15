"""How today's target book would have behaved in each past macro regime (research only, no AI).

The regime of each month is the two-by-two of macro.regimes (growth vs potential, core inflation vs
target + margin), classified with the data as they stand today (ex post: this is a description of
history, not a signal). Today's weights are applied to each month's asset returns; months where an
asset did not exist yet are computed on the assets that did, with the covered share of the book
reported. A historical stress, not a forecast.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from macro import regimes as rg


def monthly_regimes(
    gdp: pd.Series, potential: pd.Series, core: pd.Series, target: float = 2.0, margin: float = 0.5
) -> pd.Series:
    """Regime label per month. Growth: 4-quarter growth of real GDP vs that of potential GDP, each
    quarter's value applied to its three months. Inflation: core inflation year on year."""
    g4 = 100 * (gdp.resample("QS").last().pct_change(4))
    p4 = 100 * (potential.resample("QS").last().pct_change(4))
    gm = g4.resample("MS").ffill(limit=2) if len(g4) else g4
    pm = p4.resample("MS").ffill(limit=2) if len(p4) else p4
    infl = 100 * core.resample("MS").last().pct_change(12)
    df = rg.two_by_two(gm, pm, infl, target, margin)
    return df["regime"]


def regime_stress(
    weights: pd.Series,
    monthly: pd.DataFrame,
    regime: pd.Series,
    bench: pd.Series | None = None,
    min_cover: float = 0.6,
) -> pd.DataFrame:
    """Per regime: months, mean monthly return, annualised volatility, worst month, share of
    positive months, of today's book (and of the benchmark), and the average covered weight."""
    w = weights[weights.abs() > 1e-6]
    r = monthly.reindex(columns=w.index)
    avail = r.notna()
    cover = (avail * w.abs()).sum(axis=1) / w.abs().sum()
    gross = (r.fillna(0.0) * w).sum(axis=1)
    scale = w.sum() / (avail * w).sum(axis=1).replace(0, np.nan)  # renormalise on the assets that existed
    book = (gross * scale)[cover >= min_cover]
    rows = []
    for name, idx in regime.groupby(regime).groups.items():
        b = book.reindex(idx).dropna()
        if len(b) < 6:
            continue
        row = {
            "regime": name,
            "months": len(b),
            "from": b.index.min().date().isoformat(),
            "mean": float(b.mean()),
            "vol": float(b.std() * np.sqrt(12)),
            "worst": float(b.min()),
            "hit": float((b > 0).mean()),
            "cover": float(cover.reindex(b.index).mean()),
        }
        if bench is not None:
            x = bench.reindex(b.index).dropna()
            row |= {
                "bench_mean": float(x.mean()) if len(x) else np.nan,
                "bench_worst": float(x.min()) if len(x) else np.nan,
            }
        rows.append(row)
    return pd.DataFrame(rows).sort_values("mean")


def ic_by_group(scores: dict, fwd: dict, groups: dict[str, str], min_assets: int = 3) -> pd.DataFrame:
    """Weekly cross-sectional IC of each family inside each group of assets (asset class).
    scores: week -> {family -> Series(asset -> score)}; fwd: week -> Series(asset -> next-week return).
    Returns one row per (week, family, group)."""
    rows = []
    for t, fams in scores.items():
        f = fwd.get(t)
        if f is None:
            continue
        for fam, sc in fams.items():
            d = pd.concat([sc, f], axis=1, join="inner").dropna()
            d["g"] = [groups.get(a, "") for a in d.index]
            for g, x in d.groupby("g"):
                if len(x) < min_assets or x.iloc[:, 0].nunique() < 2 or x.iloc[:, 1].nunique() < 2:
                    continue
                rows.append(
                    {
                        "t": t,
                        "family": fam,
                        "group": g,
                        "ic": float(x.iloc[:, 0].rank().corr(x.iloc[:, 1].rank())),
                        "n": len(x),
                    }
                )
    return pd.DataFrame(rows)


def ic_group_table(ic: pd.DataFrame, recent: int = 52) -> pd.DataFrame:
    """Mean IC per family and group over the whole history and the last `recent` weeks, with t-stats."""
    if ic.empty:
        return pd.DataFrame()
    out = []
    last = sorted(ic["t"].unique())[-recent:]
    for (fam, g), x in ic.groupby(["family", "group"]):
        y = x.sort_values("t")
        r = y[y["t"].isin(last)]["ic"]
        a = y["ic"]
        t_all = a.mean() / (a.std() / np.sqrt(len(a))) if len(a) > 8 and a.std() > 0 else np.nan
        t_rec = r.mean() / (r.std() / np.sqrt(len(r))) if len(r) > 8 and r.std() > 0 else np.nan
        out.append(
            {
                "family": fam,
                "group": g,
                "weeks": len(a),
                "assets": float(y["n"].mean()),
                "IC full": float(a.mean()),
                "t full": float(t_all),
                f"IC {recent}w": float(r.mean()) if len(r) else np.nan,
                f"t {recent}w": float(t_rec),
            }
        )
    return pd.DataFrame(out).sort_values(["family", "group"])
