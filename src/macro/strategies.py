"""In-house systematic strategies, built from the universe's own prices and held like any instrument.

Each strategy is a daily NAV series computed point in time: positions are set at a Friday close from
data up to that close and held from the next session to the following Friday. The NAV is the
collateral (cash) plus the excess returns of the positions, net of trading costs. Because the result
is just another price series, every part of the fund treats it like an ETF: the covariance, the view
families, the committee's decisions, the optimiser, the risk reports and the desk.

- TREND, global trend (an in-house CTA): time-series momentum on liquid futures proxies across
  equities, bonds, commodities and currencies. Signal = mean of the signs of the 1-, 3- and 12-month
  excess returns (Hurst, Ooi and Pedersen 2017, "A Century of Evidence on Trend-Following Investing");
  each market sized to an equal share of the volatility target with its 60-day volatility
  (Moskowitz, Ooi and Pedersen 2012, "Time Series Momentum").
- CRISIS, downturn protection ("crisis risk offset"): when US equities trade below their 10-month
  average (Faber 2007) or volatility is in its top fifth of the past year, the sleeve is short equities
  and long Treasuries, gold and the dollar; otherwise it keeps a small long in Treasuries and gold,
  the assets that have usually offset equity sell-offs. It is meant to pay in long bear markets, at the
  cost of lagging in quick V-shaped recoveries.

Parameters live in config/portfolio.yaml (strategies:); changing one is a model change (research log)."""

from __future__ import annotations

import numpy as np
import pandas as pd

YEAR = 252


def _cash(px: pd.DataFrame, cash: str) -> pd.Series:
    """Daily cash return: the T-bill ETF where it exists, 0 before."""
    if cash in px:
        return px[cash].pct_change(fill_method=None).fillna(0.0)
    return pd.Series(0.0, index=px.index)


def _fridays(idx: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """Last trading day of each week."""
    s = pd.Series(idx, index=idx)
    return pd.DatetimeIndex(s.groupby(idx.to_period("W-FRI")).max().to_numpy())


def _run(weights: pd.DataFrame, rets: pd.DataFrame, cash: pd.Series, cost_bp: float) -> pd.Series:
    """NAV from weekly target weights (set at each rebalance close, held from the next session)."""
    w = weights.reindex(rets.index).ffill().shift(1).fillna(0.0)
    excess = rets.sub(cash, axis=0).fillna(0.0)
    turnover = weights.fillna(0.0).diff().abs().sum(axis=1).reindex(rets.index).shift(1).fillna(0.0)
    r = cash + (w * excess).sum(axis=1) - turnover * cost_bp / 1e4
    return 100 * (1 + r).cumprod()


def trend_weights(px: pd.DataFrame, markets: list[str], cfg: dict, cash: pd.Series) -> pd.DataFrame:
    """Weekly TREND positions: sign blend of 1/3/12-month excess returns, inverse-volatility sized;
    `sizing: covariance` targets the sleeve's volatility on its covariance (H68) instead of target/√n."""
    mk = [m for m in markets if m in px]
    rets = px[mk].pct_change(fill_method=None)
    ex = rets.sub(cash, axis=0)
    growth = (1 + ex.fillna(0.0)).cumprod().where(px[mk].notna())
    vol = rets.rolling(cfg.get("vol_days", 60), min_periods=40).std() * np.sqrt(YEAR)
    days = {1: 21, 3: 63, 12: 252}
    sig = sum(np.sign(growth / growth.shift(d) - 1) for d in days.values()) / len(days)
    reb = _fridays(px.index)
    sig, vol = sig.loc[reb], vol.loc[reb]
    live = sig.notna() & vol.notna() & (vol > 0)
    if cfg.get("sizing", "independent") == "covariance":  # H68
        w = covariance_sized((sig * vol.rdiv(1.0)).where(live, 0.0), rets, cfg.get("target_vol", 0.10))
    else:
        n = live.sum(axis=1).replace(0, np.nan)
        per_market = cfg.get("target_vol", 0.10) / np.sqrt(n)  # independent markets: equal risk shares
        w = (sig * vol.rdiv(1.0)).mul(per_market, axis=0).where(live, 0.0)
    gross = w.abs().sum(axis=1)
    cap = cfg.get("max_gross", 3.0)
    return w.mul((cap / gross).clip(upper=1.0).fillna(1.0), axis=0)


def covariance_sized(raw: pd.DataFrame, daily: pd.DataFrame, target: float, days: int = 252) -> pd.DataFrame:
    """Scale each week's raw positions so that the sleeve's ex-ante volatility equals `target`
    (research log H68): Ledoit-Wolf correlation of the last `days` daily returns, so that correlated
    markets (equity indices, bond maturities, metals) are not counted as independent bets."""
    from macro.portfolio import ledoit_wolf_corr  # lazy: portfolio imports this module

    out = pd.DataFrame(0.0, index=raw.index, columns=raw.columns)
    for t, a in raw.iterrows():
        on = a[a != 0].index
        if not len(on):
            continue
        h = daily.loc[:t, on].iloc[-days:]
        h = h.loc[:, h.notna().sum() >= days // 2]
        if h.shape[1] == 0:
            continue
        sd = h.std()
        z = ((h - h.mean()) / sd).fillna(0.0).to_numpy()
        corr, _ = ledoit_wolf_corr(z)
        S = corr * np.outer(sd, sd) * YEAR
        x = a[h.columns].to_numpy()
        v = float(np.sqrt(x @ S @ x))
        if v > 0:
            out.loc[t, h.columns] = x * target / v
    return out


def crisis_weights(px: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Weekly CRISIS positions: defensive basket in a downturn, a small diversifier long otherwise."""
    eq, defensive = cfg.get("equity", "SPY"), cfg.get("defensive", ["TLT", "GLD", "UUP"])
    cols = [c for c in [eq, *defensive] if c in px]
    rets = px[cols].pct_change(fill_method=None)
    vol = rets.rolling(60, min_periods=40).std() * np.sqrt(YEAR)
    sma = px[eq].rolling(210, min_periods=200).mean()  # about 10 months
    eq_vol = rets[eq].rolling(21, min_periods=15).std() * np.sqrt(YEAR)
    high_vol = eq_vol > eq_vol.rolling(YEAR, min_periods=200).quantile(0.8)
    down = (px[eq] < sma) | high_vol
    reb = _fridays(px.index)
    down, vol = down.loc[reb], vol.loc[reb]
    tv = cfg.get("target_vol", 0.10)
    w = pd.DataFrame(0.0, index=reb, columns=cols)
    legs = [c for c in defensive if c in cols]
    for t in reb:
        v = vol.loc[t]
        on = [c for c in legs if pd.notna(v.get(c)) and v[c] > 0]
        if down.loc[t] and pd.notna(v.get(eq)) and v[eq] > 0:
            k = len(on) + 1
            w.loc[t, eq] = -tv / np.sqrt(k) / v[eq]
            for c in on:
                w.loc[t, c] = tv / np.sqrt(k) / v[c]
        else:
            for c in [c for c in on if c != "UUP"]:
                w.loc[t, c] = cfg.get("calm_weight", 0.25) / max(1, len([c for c in on if c != "UUP"]))
    return w


def build(px: pd.DataFrame, spec: dict) -> dict[str, pd.Series]:
    """NAV of each strategy in config/portfolio.yaml `strategies:` (empty when it is absent)."""
    out: dict[str, pd.Series] = {}
    if not spec or px.empty:
        return out
    cash = _cash(px, spec.get("cash", "BIL"))
    rets = px.pct_change(fill_method=None)
    for sid, cfg in spec.get("sleeves", {}).items():
        kind = cfg.get("kind")
        if kind == "trend":
            w = trend_weights(px, cfg["markets"], cfg, cash)
        elif kind == "crisis":
            w = crisis_weights(px, cfg)
        else:
            continue
        nav = _run(w, rets[w.columns], cash, cfg.get("cost_bp", 5.0))
        first = w.index[w.abs().sum(axis=1) > 0]
        if len(first):
            out[sid] = nav.loc[first[0] :]
    return out


def latest_positions(px: pd.DataFrame, spec: dict, sid: str) -> pd.Series:
    """The positions a strategy holds now (set at the last weekly close), for the desk."""
    cfg = spec["sleeves"][sid]
    cash = _cash(px, spec.get("cash", "BIL"))
    w = trend_weights(px, cfg["markets"], cfg, cash) if cfg["kind"] == "trend" else crisis_weights(px, cfg)
    return w.iloc[-1] if not w.empty else pd.Series(dtype=float)


def regime_of_crisis(px: pd.DataFrame, spec: dict, sid: str = "CRISIS") -> bool:
    """True when the downturn sleeve is in its defensive (short-equity) state now."""
    pos = latest_positions(px, spec, sid)
    eq = spec["sleeves"][sid].get("equity", "SPY")
    return bool(pos.get(eq, 0.0) < 0)
