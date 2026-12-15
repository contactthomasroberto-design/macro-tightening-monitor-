"""Does the committee know more than a naive forecaster? Computed by GitHub without AI.

The naive forecast of a bet is the historical frequency of its event: over the ten years before the
bet's date, how often did a move of the bet's length (in calendar days) take the target past the
threshold, starting from today's value (level bets) or from zero (return bets). It is what one
would say knowing only the series' own history, point in time.

- `edge` = analyst probability − naive probability: the analyst's actual opinion. A 70% "S&P above
  −3% in a month" is bearish when history says 80%.
- skill against the naive forecaster: 1 − Brier(analyst) / Brier(naive), per analyst and for the team.
  Positive = the analyst adds information to history; negative = history alone would have done better.
- consensus check: on one committee date, each bet's edge is turned into a risk-on (+) or risk-off (−)
  stance from the target's correlation with the S&P 500. When nearly all of the day's bets lean the same
  way, the team is flagged: one model playing many roles shares one view of the world."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd


def naive_probability(
    s: pd.Series | None,
    date,
    horizon,
    metric: str,
    direction: str,
    threshold: float,
    years: int = 10,
    min_obs: int = 60,
) -> float | None:
    """Historical frequency of the bet's event over `years` before `date` (None if too little data)."""
    if s is None:
        return None
    s = s.dropna().astype(float)
    t0, t1 = pd.Timestamp(date), pd.Timestamp(horizon)
    h = (t1 - t0).days
    s = s.loc[: t0 + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1)]
    if h <= 0 or len(s) < min_obs:
        return None
    s = s[~s.index.duplicated(keep="last")]
    hist = s.loc[t0 - pd.DateOffset(years=years) :]
    starts = hist.index[hist.index + pd.Timedelta(days=h) <= s.index[-1]]
    if len(starts) < min_obs:
        return None
    ends = s.reindex(starts + pd.Timedelta(days=h), method="ffill").to_numpy()
    begins = s.reindex(starts).to_numpy()
    x0 = float(s.iloc[-1])
    if metric == "return":
        ok = begins != 0
        x = ends[ok] / begins[ok] - 1
    else:
        x = x0 + (ends - begins)
    x = x[np.isfinite(x)]
    if len(x) < min_obs:
        return None
    hit = x > threshold if direction == "above" else x < threshold
    # never exactly 0 or 1: a frequency is an estimate (add-one smoothing)
    return float((hit.sum() + 1) / (len(hit) + 2))


def add_naive(df: pd.DataFrame, get: Callable[[str], pd.Series | None]) -> pd.DataFrame:
    """Decisions with their naive probability and edge (analyst − naive)."""
    out = df.copy()
    cache: dict[str, pd.Series | None] = {}
    naive = []
    for _, d in out.iterrows():
        k = str(d["target"])
        if k not in cache:
            try:
                cache[k] = get(k)
            except Exception:  # noqa: BLE001 - a missing series leaves the bet without a baseline
                cache[k] = None
        naive.append(
            naive_probability(
                cache[k],
                d["date"],
                d["horizon"],
                str(d["metric"]),
                str(d["direction"]),
                float(d["threshold"]),
            )
        )
    out["naive"] = naive
    out["edge"] = out["probability"].astype(float) - pd.to_numeric(out["naive"], errors="coerce")
    return out


def skill_vs_naive(df: pd.DataFrame) -> pd.DataFrame:
    """Per analyst and for the team: resolved bets with a baseline, Brier of the analyst, of the naive
    forecaster and of a coin (0.25), skill against the naive forecaster, mean |edge| on all bets."""
    cols = ["resolved_vs_naive", "Brier", "Brier naive", "skill vs naive", "mean abs edge"]
    if df.empty:
        return pd.DataFrame(columns=cols)
    d = df.copy()
    d["naive"] = pd.to_numeric(d["naive"], errors="coerce")
    d["edge"] = pd.to_numeric(d["edge"], errors="coerce")

    def row(g: pd.DataFrame) -> pd.Series:
        r = g[(g["status"] == "resolved") & g["naive"].notna()]
        o = r["outcome"].astype(float)
        b = float(((r["probability"].astype(float) - o) ** 2).mean()) if len(r) else np.nan
        bn = float(((r["naive"] - o) ** 2).mean()) if len(r) else np.nan
        return pd.Series(
            {
                "resolved_vs_naive": len(r),
                "Brier": b,
                "Brier naive": bn,
                "skill vs naive": 1 - b / bn if len(r) and bn > 0 else np.nan,
                "mean abs edge": float(g["edge"].abs().mean()) if g["edge"].notna().any() else np.nan,
            }
        )

    t = d.groupby("agent").apply(row, include_groups=False)
    t.loc["team"] = row(d)
    return t[cols]


def risk_sign(s: pd.Series | None, spx: pd.Series | None, date, metric: str, years: int = 3) -> float:
    """+1 if the target moves with the S&P 500 (daily changes, `years` before date), −1 if against, 0 if
    the correlation is weaker than 0.2 or unknown."""
    if s is None or spx is None:
        return 0.0
    t0 = pd.Timestamp(date)
    a = s.dropna().loc[t0 - pd.DateOffset(years=years) : t0]
    b = spx.dropna().loc[t0 - pd.DateOffset(years=years) : t0]
    da = a.pct_change() if metric == "return" else a.diff()
    j = pd.concat([da, b.pct_change()], axis=1, join="inner").dropna()
    if len(j) < 120:
        return 0.0
    c = float(j.iloc[:, 0].corr(j.iloc[:, 1]))
    return 0.0 if not np.isfinite(c) or abs(c) < 0.2 else float(np.sign(c))


def consensus(
    df: pd.DataFrame,
    get: Callable[[str], pd.Series | None],
    spx_id: str = "SPY",
    min_bets: int = 5,
    min_edge: float = 0.05,
    share: float = 0.8,
) -> pd.DataFrame:
    """For each committee date: bets with a clear edge and a clear link to risk, the share leaning
    risk-on, and a flag when `share` or more lean the same way. Needs `naive`/`edge` columns."""
    if df.empty or "edge" not in df:
        return pd.DataFrame(columns=["date", "bets", "risk_on", "risk_off", "share_same", "flag"])
    spx = get(spx_id)
    cache: dict[str, pd.Series | None] = {}
    rows = []
    for date, g in df.groupby(pd.to_datetime(df["date"]).dt.date):
        on = off = 0
        for _, d in g.iterrows():
            e = d["edge"]
            if not np.isfinite(e) or abs(e) < min_edge:
                continue
            k = str(d["target"])
            if k not in cache:
                cache[k] = get(k)
            rs = risk_sign(cache[k], spx, d["date"], str(d["metric"]))
            if rs == 0:
                continue
            stance = (1 if d["direction"] == "above" else -1) * np.sign(e) * rs
            on += stance > 0
            off += stance < 0
        n = on + off
        same = max(on, off) / n if n else np.nan
        rows.append(
            {
                "date": str(date),
                "bets": int(n),
                "risk_on": int(on),
                "risk_off": int(off),
                "share_same": same,
                "flag": bool(n >= min_bets and same >= share),
            }
        )
    return pd.DataFrame(rows)


def proposals_naive(
    props: pd.DataFrame, get: Callable[[str], pd.Series | None], min_edge: float = 0.05
) -> pd.DataFrame:
    """Desk proposals with their naive probability and edge, computed by GitHub so that no meeting or
    committee spends tokens recomputing them. A proposal's target is its `target` field, else its ticker;
    its metric is `metric`, else a return from the proposal date. `low_edge` marks proposals within
    `min_edge` of the naive forecast: they add nothing (docs/research/STANDARDS.md)."""
    if props.empty:
        return props.assign(naive=pd.Series(dtype=float), edge=pd.Series(dtype=float), low_edge=False)
    d = props.copy()
    d["target"] = [
        t if isinstance(t, str) and t.strip() else k for t, k in zip(d["target"], d["ticker"], strict=True)
    ]
    d["metric"] = [m if m in ("level", "return") else "return" for m in d["metric"]]
    ok = (
        pd.to_numeric(d["threshold"], errors="coerce").notna()
        & pd.to_numeric(d["probability"], errors="coerce").notna()
        & pd.to_datetime(d["horizon"], errors="coerce").notna()
        & d["direction"].isin(["above", "below"])
    )
    d["naive"] = np.nan
    if ok.any():
        v = d[ok].copy()
        v["horizon"] = pd.to_datetime(v["horizon"])
        v["probability"] = v["probability"].astype(float)
        d.loc[ok, "naive"] = add_naive(v, get)["naive"].to_numpy()
    d["naive"] = pd.to_numeric(d["naive"], errors="coerce")
    d["edge"] = pd.to_numeric(d["probability"], errors="coerce") - d["naive"]
    d["low_edge"] = d["edge"].abs() < min_edge
    return d
