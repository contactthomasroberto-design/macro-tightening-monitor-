"""In-house strategy sleeves (TREND, CRISIS): point in time, sensible signs."""

import numpy as np
import pandas as pd

from macro import strategies

SPEC = {
    "cash": "BIL",
    "sleeves": {
        "TREND": {"kind": "trend", "markets": ["UP", "DOWN"], "target_vol": 0.10, "cost_bp": 5},
        "CRISIS": {"kind": "crisis", "equity": "UP", "defensive": ["DOWN"], "target_vol": 0.10, "cost_bp": 5},
    },
}


def _prices(n: int = 700, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2020-01-01", periods=n)
    up = 100 * np.exp(np.cumsum(0.002 + 0.005 * rng.standard_normal(n)))
    down = 100 * np.exp(np.cumsum(-0.002 + 0.005 * rng.standard_normal(n)))
    bil = 100 * np.exp(np.cumsum(np.full(n, 0.0001)))
    return pd.DataFrame({"UP": up, "DOWN": down, "BIL": bil}, index=idx)


def test_nav_uses_no_future_prices():
    px = _prices()
    cut = px.index[500]
    shocked = px.copy()
    shocked.loc[px.index > cut, ["UP", "DOWN"]] *= 0.5  # a crash after the cut
    base, alt = strategies.build(px, SPEC), strategies.build(shocked, SPEC)
    for sid in ("TREND", "CRISIS"):
        pd.testing.assert_series_equal(base[sid].loc[:cut], alt[sid].loc[:cut])


def test_trend_follows_the_sign_of_the_trend():
    px = _prices()
    pos = strategies.latest_positions(px, SPEC, "TREND")
    assert pos["UP"] > 0 and pos["DOWN"] < 0


def test_crisis_turns_defensive_below_its_average():
    px = _prices()
    assert not strategies.regime_of_crisis(px, SPEC)
    fall = px.copy()
    fall.loc[fall.index[-30:], "UP"] *= np.linspace(0.97, 0.6, 30)
    assert strategies.regime_of_crisis(fall, SPEC)
    pos = strategies.latest_positions(fall, SPEC, "CRISIS")
    assert pos["UP"] < 0 and pos["DOWN"] > 0


def test_empty_spec_builds_nothing():
    assert strategies.build(_prices(), {}) == {}
