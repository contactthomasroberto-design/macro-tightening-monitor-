"""Morning macro bulletin, computed by GitHub without AI: what was published, where markets moved, what
comes next. Pure functions here; scripts/macro_briefing.py reads the data and writes the files.

Each figure comes from a series of config/series.yaml with its source; nothing is forecast or opined.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
import pandas as pd

LEVEL_UNITS = (
    "percent",
    "percentage points",
    "claims",
    "diffusion",
    "standard deviations",
    "0/1",
    "probability",
)
PERIODS = {"M": 12, "Q": 4, "W": 52, "D": 252}


def is_level(units: str) -> bool:
    """A rate or a spread is read as a level and a change; an index or an amount as a growth rate."""
    u = units.lower()
    return any(u.startswith(k) for k in LEVEL_UNITS)


def reading(s: pd.Series, freq: str, units: str) -> dict | None:
    """Latest reading of a released series, the previous one, and what is read: level and change in
    points for a rate, year-on-year growth for an index or an amount (payrolls: monthly change)."""
    s = s.dropna()
    if len(s) < 2:
        return None
    if units.lower().startswith("thousands") and freq == "M" and "SAAR" not in units:  # payrolls
        d = s.diff()
        return {
            "date": s.index[-1],
            "kind": "variation",
            "value": float(d.iloc[-1]),
            "prev": float(d.iloc[-2]),
            "unit": "k",
        }
    if is_level(units):
        return {
            "date": s.index[-1],
            "kind": "niveau",
            "value": float(s.iloc[-1]),
            "prev": float(s.iloc[-2]),
            "unit": "pt",
        }
    n = PERIODS.get(freq, 12)
    if len(s) <= n + 1:
        return None
    yoy = s / s.shift(n) - 1
    return {
        "date": s.index[-1],
        "kind": "sur un an",
        "value": float(yoy.iloc[-1]),
        "prev": float(yoy.iloc[-2]),
        "unit": "%",
    }


def new_releases(
    specs: list, get: Callable[[str], pd.Series | None], state: dict[str, str]
) -> tuple[list[dict], dict[str, str]]:
    """Released series (monthly, quarterly, weekly) whose latest observation is newer than in `state`
    (the previous bulletin). Returns the readings and the updated state. On the first run (empty state)
    nothing is called new: the state is only recorded."""
    out, new_state = [], dict(state)
    for sp in specs:
        s = get(sp.id)
        if s is None or s.dropna().empty:
            continue
        last = s.dropna().index[-1].date().isoformat()
        seen = state.get(sp.id)
        new_state[sp.id] = last
        if seen is None or last <= seen:
            continue
        r = reading(s, sp.freq, sp.units)
        if r:
            out.append(
                {"id": sp.id, "description": sp.description, "freq": sp.freq, "region": sp.region, **r}
            )
    return out, new_state


def moves(s: pd.Series | None, pct: bool) -> dict | None:
    """Latest value and its change over 1 day, 1 week (5 obs) and 1 month (21 obs): in % for a price, in
    basis points for a rate (pct=False)."""
    if s is None:
        return None
    s = s.dropna()
    if len(s) < 22:
        return None
    last = float(s.iloc[-1])

    def ch(n: int) -> float:
        return last / float(s.iloc[-1 - n]) - 1 if pct else 100 * (last - float(s.iloc[-1 - n]))

    return {"date": s.index[-1], "value": last, "d1": ch(1), "w1": ch(5), "m1": ch(21)}


def next_releases(
    specs: list, get: Callable[[str], pd.Series | None], today: pd.Timestamp, days: int = 10
) -> list[dict]:
    """Estimated next publication of monthly and quarterly series: the period after the latest one, plus
    the series' usual publication lag. An estimate from the catalogue, not an official calendar."""
    out = []
    step = {"M": pd.DateOffset(months=1), "Q": pd.DateOffset(months=3)}
    for sp in specs:
        if sp.freq not in step:
            continue
        s = get(sp.id)
        if s is None or s.dropna().empty:
            continue
        nxt = s.dropna().index[-1] + step[sp.freq]
        eta = (nxt + step[sp.freq] - pd.Timedelta(days=1)) + pd.Timedelta(days=int(sp.release_lag_days))
        if today <= eta <= today + pd.Timedelta(days=days):
            out.append({"id": sp.id, "description": sp.description, "period": nxt, "eta": eta})
    return sorted(out, key=lambda r: r["eta"])


def fmt_reading(r: dict) -> tuple[str, str]:
    """(value, previous) formatted in French."""

    def f(v: float) -> str:
        if r["unit"] == "%":
            return f"{100 * v:+.1f} %".replace(".", ",")
        if r["unit"] == "k":
            return f"{v:+,.0f} k".replace(",", " ")
        if abs(v) >= 1000:
            return f"{v:,.0f}".replace(",", " ")
        return f"{v:.2f}".replace(".", ",")

    return f(r["value"]), f(r["prev"])


def history_position(s: pd.Series | None, years: int = 20) -> dict | None:
    """Where the latest value sits in its own history: percentile rank and z-score over the last `years`
    (or all the history available, if shorter), with the window's start. A statistic, not a judgement."""
    if s is None:
        return None
    s = s.dropna()
    if len(s) < 24:
        return None
    w = s[s.index >= s.index[-1] - pd.DateOffset(years=years)]
    last = float(w.iloc[-1])
    sd = float(w.std())
    return {
        "date": w.index[-1],
        "value": last,
        "start": w.index[0],
        "pct": float((w <= last).mean()),
        "z": (last - float(w.mean())) / sd if sd > 0 else np.nan,
        "min": float(w.min()),
        "max": float(w.max()),
    }


def spread(a: pd.Series | None, b: pd.Series | None, freq: str = "MS") -> pd.Series | None:
    """a - b on common dates, both brought to the same frequency (last observation of each period)."""
    if a is None or b is None:
        return None
    j = pd.concat([a.resample(freq).last(), b.resample(freq).last()], axis=1, join="inner").dropna()
    return (j.iloc[:, 0] - j.iloc[:, 1]) if len(j) else None


# Series where a higher print is worse news for activity (their surprise sign is flipped).
WORSE_WHEN_UP = ("UNRATE", "EA_UNRATE", "ICSA", "CCSA")


def surprises(s: pd.Series, units: str, window: int = 6, scale_years: int = 10) -> pd.DataFrame:
    """Statistical surprise of each monthly print: the change actually published (month-on-month % for an
    index or an amount, change in points for a rate or a survey) against the average of the `window`
    previous changes, divided by the typical (median) size of that gap over `scale_years`. The benchmark is the
    series' own recent trend, not economists' consensus (which is not free): a "surprise" here means a
    break from the trend."""
    s = s.dropna()
    payroll_like = units.lower().startswith("thousands") and "SAAR" not in units
    x = s.diff() if is_level(units) or payroll_like else 100 * s.pct_change()
    x = x.replace([np.inf, -np.inf], np.nan).dropna()
    gap = x - x.shift(1).rolling(window).mean()
    # robust scale (1.4826 x median absolute gap): one 2020-sized print must not flatten every later surprise
    sd = 1.4826 * gap.abs().rolling(12 * scale_years, min_periods=36).median().shift(1)
    z = (gap / sd).replace([np.inf, -np.inf], np.nan)
    return pd.DataFrame({"change": x, "expected": x - gap, "z": z}).dropna()


def surprise_index(
    parts: dict[str, tuple[pd.DataFrame, int]], asof: pd.Timestamp, half_life: int = 30, horizon: int = 90
) -> tuple[float, pd.DataFrame]:
    """Decay-weighted average of the surprises published in the last `horizon` days. `parts`: series id ->
    (surprises frame indexed by reference period, publication lag in days). Returns the index and the
    contributing prints. Positive = data stronger than their trend (after flipping WORSE_WHEN_UP)."""
    rows = []
    for sid, (df, lag) in parts.items():
        if df.empty:
            continue
        pub = df.index + pd.offsets.MonthEnd(0) + pd.Timedelta(days=int(lag))
        sign = -1.0 if sid in WORSE_WHEN_UP else 1.0
        for period, p, (_, r) in zip(df.index, pub, df.iterrows(), strict=True):
            age = (asof - p).days
            if 0 <= age <= horizon:
                rows.append(
                    {
                        "id": sid,
                        "period": period,
                        "published": p,
                        "z": sign * float(np.clip(r["z"], -4, 4)),
                        "change": float(r["change"]),
                        "expected": float(r["expected"]),
                        "w": 0.5 ** (age / half_life),
                    }
                )
    d = pd.DataFrame(rows)
    if d.empty:
        return np.nan, d
    return float((d["z"] * d["w"]).sum() / d["w"].sum()), d.sort_values("published", ascending=False)


def finite(x: float) -> bool:
    return x is not None and bool(np.isfinite(x))
