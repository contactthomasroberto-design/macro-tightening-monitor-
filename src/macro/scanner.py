"""Wide-universe scanner: the whole market, held or not (config/scanner.yaml).

Every refresh, GitHub fetches about 170 listed ETFs covering every asset class and computes, for each, the
same plain statistics: returns over a day, a week, one, three and twelve months and year to date,
volatility, a trend score, the distance to its one-year high, how unusual the last month was, and how it
co-moves with the S&P 500 and with the model book. A diversification screen then asks, for each instrument
we do not hold, what a 5 % slice (taken pro rata from the book) would have done to the book's Sharpe ratio
and drawdown over the last three years.

It is a screen, not a test: three years, no costs, chosen after the fact. An instrument enters the
investable universe (config/portfolio.yaml) only after a pre-registered walk-forward test in the lab and the
owner's decision. No AI and no opinion here: only arithmetic on public prices.
"""

from __future__ import annotations

import time
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from macro.config import ROOT

SCANNER = ROOT / "config" / "scanner.yaml"
DAYS = {"w1": 5, "m1": 21, "m3": 63, "y1": 252}


def load(path: Path = SCANNER) -> dict[str, str]:
    """ticker -> asset class, in file order (a ticker listed twice keeps its first class)."""
    with open(path, encoding="utf-8") as fh:
        classes = yaml.safe_load(fh)["classes"]
    out: dict[str, str] = {}
    for cls, tickers in classes.items():
        for t in tickers:
            out.setdefault(str(t), cls)
    return out


def fetch_prices(tickers: list[str], years: int = 3, pause: float = 0.4) -> tuple[pd.DataFrame, list[str]]:
    """Daily closes (adjusted when Yahoo gives them) for `years` years. Stops at the first rate-limit
    answer so the rest of the pipeline is not blocked; returns the prices and the tickers it missed."""
    from macro.data.http import SourceError, get
    from macro.data.sources import YAHOO_API

    now = pd.Timestamp.now(tz="UTC")
    params = {
        "period1": int((now - pd.DateOffset(years=years)).timestamp()),
        "period2": int(now.timestamp()),
        "interval": "1d",
    }
    cols, missed = {}, []
    for i, t in enumerate(tickers):
        try:
            js = get(f"{YAHOO_API}/{t}", params).json()
            res = js["chart"]["result"][0]
            ind = res["indicators"]
            close = (ind.get("adjclose") or [{}])[0].get("adjclose") or ind["quote"][0]["close"]
            s = pd.Series(
                np.array(close, dtype=float), index=pd.to_datetime(res["timestamp"], unit="s").normalize()
            )
            cols[t] = s[~s.index.duplicated(keep="last")].dropna()
        except SourceError as exc:
            missed.append(t)
            if "HTTP 429" in str(exc):
                missed += tickers[i + 1 :]
                break
        except (KeyError, IndexError, TypeError, ValueError):
            missed.append(t)
        time.sleep(pause)
    return pd.DataFrame(cols).sort_index(), missed


def _ret(s: pd.Series, n: int) -> float:
    return float(s.iloc[-1] / s.iloc[-1 - n] - 1) if len(s) > n else np.nan


def metrics(
    px: pd.DataFrame,
    classes: dict[str, str],
    held: dict[str, float],
    universe: set[str],
    book: pd.Series | None = None,
) -> pd.DataFrame:
    """One row per ticker with a price. `held`: current weight of each held instrument; `universe`: the
    investable universe; `book`: the model book's NAV (any frequency), for the correlation column."""
    rows = []
    spy = px["SPY"].dropna().pct_change() if "SPY" in px else None
    bookw = book.dropna().resample("W-FRI").last().pct_change().dropna() if book is not None else None
    for t in px.columns:
        s = px[t].dropna()
        s = s[s > 0]
        if len(s) < 30:
            continue
        r = s.pct_change().dropna()
        last = s.index[-1]
        prev_year = s[s.index.year < last.year]
        vol = float(r.iloc[-63:].std() * np.sqrt(252))
        vol_long = float(r.std() * np.sqrt(252))
        m1 = _ret(s, 21)
        # trend: average of the 1, 3 and 12-month returns, each scaled by the volatility over its horizon
        parts = [
            _ret(s, n) / (vol_long * np.sqrt(n / 252)) for n in (21, 63, 252) if len(s) > n and vol_long > 0
        ]
        hi = float(s.iloc[-252:].max())
        row = {
            "ticker": t,
            "classe": classes.get(t, ""),
            "statut": "détenu"
            if abs(held.get(t, 0.0)) > 1e-5
            else ("univers" if t in universe else "hors univers"),
            "poids": held.get(t, 0.0),
            "date": last.date().isoformat(),
            "d1": _ret(s, 1),
            **{k: _ret(s, n) for k, n in DAYS.items()},
            "ytd": float(s.iloc[-1] / prev_year.iloc[-1] - 1) if len(prev_year) else np.nan,
            "vol": vol,
            "trend": float(np.mean(parts)) if parts else np.nan,
            "dd_1y": float(s.iloc[-1] / hi - 1),
            "z_m1": m1 / (vol_long * np.sqrt(21 / 252)) if vol_long > 0 else np.nan,
            "corr_spy": float(r.iloc[-252:].corr(spy.reindex(r.index).iloc[-252:]))
            if spy is not None and t != "SPY"
            else (1.0 if t == "SPY" else np.nan),
            "corr_book": np.nan,
        }
        if bookw is not None:
            rw = s.resample("W-FRI").last().pct_change().dropna()
            j = pd.concat([rw, bookw], axis=1, join="inner").dropna().iloc[-156:]
            if len(j) >= 26:
                row["corr_book"] = float(j.iloc[:, 0].corr(j.iloc[:, 1]))
        rows.append(row)
    return pd.DataFrame(rows)


def _sharpe(r: pd.Series, per_year: int = 52) -> float:
    return float(r.mean() / r.std() * np.sqrt(per_year)) if r.std() > 0 else np.nan


def _max_dd(r: pd.Series) -> float:
    nav = (1 + r).cumprod()
    return float((nav / nav.cummax() - 1).min())


def diversification(
    px: pd.DataFrame, book: pd.Series, held: dict[str, float], slice_: float = 0.05, weeks: int = 156
) -> pd.DataFrame:
    """For each instrument not held: the book's Sharpe and max drawdown with a `slice_` weight in it
    (taken pro rata from the book, rebalanced weekly), against the book alone, over the last `weeks`."""
    bookw = book.dropna().resample("W-FRI").last().pct_change().dropna().iloc[-weeks:]
    if len(bookw) < 52:
        return pd.DataFrame()
    base_s, base_dd = _sharpe(bookw), _max_dd(bookw)
    rows = []
    for t in px.columns:
        if abs(held.get(t, 0.0)) > 1e-5:
            continue
        rw = px[t].dropna().resample("W-FRI").last().pct_change().reindex(bookw.index)
        if rw.notna().sum() < 52:
            continue
        mix = ((1 - slice_) * bookw + slice_ * rw.fillna(0.0)).dropna()
        rows.append(
            {
                "ticker": t,
                "weeks": int(rw.notna().sum()),
                "sharpe_book": base_s,
                "sharpe_with": _sharpe(mix),
                "d_sharpe": _sharpe(mix) - base_s,
                "dd_book": base_dd,
                "dd_with": _max_dd(mix),
                "d_dd": _max_dd(mix) - base_dd,
                "corr_book": float(rw.corr(bookw)),
                "sharpe_alone": _sharpe(rw.dropna()),
            }
        )
    return pd.DataFrame(rows).sort_values("d_sharpe", ascending=False) if rows else pd.DataFrame()
