"""Signal measurement beyond the weekly cross-sectional IC (research log H66).

The model lab's IC ranks every asset of every class against next week's raw return. A slow signal
(five-year reversal, carry) is then judged on the wrong horizon and against the wrong comparison. Here
each family is measured asset by asset, through time, against the volatility-normalised return of the
next h weeks, at several horizons, overall and by sleeve.

- IC(f, h): mean over assets of the Spearman correlation, through time, between the family's score at s
  and the asset's return from s to s+h divided by its trailing volatility (non-overlapping s, every h
  weeks, so that overlapping returns do not repeat the same information).
- t(f, h): t-statistic of the per-date average, across assets, of (centred score rank × normalised
  return), on the same non-overlapping dates. Score ranks are taken over each asset's whole history:
  a diagnostic, not a tradable signal.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

HORIZONS = (1, 4, 13, 26)


def forward_normalised(r: pd.DataFrame, h: int, vol_weeks: int = 52) -> pd.DataFrame:
    """Return from s to s+h, divided by the trailing weekly volatility at s × √h."""
    lr = np.log1p(r)
    fwd = lr.rolling(h).sum().shift(-h)
    vol = r.rolling(vol_weeks, min_periods=26).std() * np.sqrt(h)
    return fwd / vol


def ts_ic(scores: pd.DataFrame, r: pd.DataFrame, h: int, min_obs: int = 20) -> dict:
    """Time-series IC of one family's score panel (dates × assets) at horizon h."""
    y = forward_normalised(r, h).reindex(index=scores.index, columns=scores.columns)
    dates = scores.index[::h]
    x, y = scores.loc[dates], y.loc[dates]
    ok = x.notna() & y.notna()
    per_asset = {}
    for a in x.columns:
        m = ok[a]
        if m.sum() >= min_obs and x.loc[m, a].nunique() > 1:
            per_asset[a] = float(x.loc[m, a].rank().corr(y.loc[m, a].rank()))
    xr = x.where(ok).rank(pct=True) - 0.5
    c = (xr * y.where(ok)).mean(axis=1).dropna()
    t = float(c.mean() / (c.std(ddof=1) / np.sqrt(len(c)))) if len(c) > 8 and c.std() > 0 else np.nan
    ic = float(np.mean(list(per_asset.values()))) if per_asset else np.nan
    return {"IC": ic, "t": t, "assets": len(per_asset), "dates": len(c)}


def ic_table(
    panels: dict[str, pd.DataFrame], r: pd.DataFrame, groups: dict[str, str] | None = None
) -> pd.DataFrame:
    """One row per family (and per group when `groups` maps assets to sleeves) and horizon."""
    rows = []
    for fam, sc in panels.items():
        sets = {"toutes classes": list(sc.columns)}
        if groups:
            for g in sorted(set(groups.values())):
                cols = [a for a in sc.columns if groups.get(a) == g]
                if len(cols) >= 2:
                    sets[g] = cols
        for g, cols in sets.items():
            for h in HORIZONS:
                res = ts_ic(sc[cols], r[cols], h)
                rows.append({"famille": fam, "classe": g, "horizon (sem.)": h, **res})
    return pd.DataFrame(rows)


def reading(tab: pd.DataFrame) -> pd.DataFrame:
    """H66's reading (amended before the first run), on the all-classes rows. A persistent signal keeps
    roughly the same t at every horizon but its IC grows (about √h): "lente" when the IC at 26 weeks is
    positive and above the IC at one week; "sans preuve" when |t| < 2 at every horizon; "rapide" otherwise."""
    a = tab[tab["classe"] == "toutes classes"]
    t = a.pivot(index="famille", columns="horizon (sem.)", values="t")
    ic = a.pivot(index="famille", columns="horizon (sem.)", values="IC")
    out = pd.DataFrame(index=t.index)
    for h in (1, 13, 26):
        out[f"IC {h} sem."] = ic.get(h)
    for h in (1, 26):
        out[f"t {h} sem."] = t.get(h)
    slow = (ic.get(26) > 0) & (ic.get(26) > ic.get(1))
    none = (t.abs() < 2).all(axis=1)
    out["lecture"] = np.where(none, "sans preuve", np.where(slow, "lente", "rapide"))
    return out
