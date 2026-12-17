"""H66, H68, H69: signal measurement by horizon, TREND sized on its covariance, vol-targeted baselines."""

import numpy as np
import pandas as pd

from macro import portfolio as pf
from macro import signal_research as sr
from macro import strategies

RNG = np.random.default_rng(1)


def test_slow_signal_shows_at_long_horizon_not_at_one_week():
    idx = pd.date_range("2000-01-07", periods=1200, freq="W-FRI")
    cols = [f"A{i}" for i in range(8)]
    drift = pd.DataFrame(
        np.repeat(RNG.normal(0, 1, (24, 8)), 50, axis=0)[: len(idx)], idx, cols
    )  # slow regimes
    r = 0.0015 * drift + pd.DataFrame(RNG.normal(0, 0.02, (len(idx), 8)), idx, cols)
    tab = sr.ic_table({"lente": drift}, r)
    ic = tab.set_index("horizon (sem.)")["IC"]
    assert ic[26] > ic[1] > 0
    assert sr.reading(tab).loc["lente", "lecture"] == "lente"


def test_noise_is_without_evidence():
    idx = pd.date_range("2000-01-07", periods=800, freq="W-FRI")
    cols = list("ABCDEF")
    r = pd.DataFrame(RNG.normal(0, 0.02, (len(idx), 6)), idx, cols)
    sc = pd.DataFrame(RNG.normal(0, 1, (len(idx), 6)), idx, cols)
    assert sr.reading(sr.ic_table({"bruit": sc}, r)).loc["bruit", "lecture"] == "sans preuve"


def test_covariance_sizing_does_not_count_clones_as_independent():
    days = pd.bdate_range("2010-01-01", periods=400)
    base = RNG.normal(0, 0.01, len(days))
    daily = pd.DataFrame({"A": base, "B": base + RNG.normal(0, 1e-4, len(days)), "C": base * 1.0}, index=days)
    raw = pd.DataFrame({"A": [100.0], "B": [100.0], "C": [100.0]}, index=[days[-1]])
    w = strategies.covariance_sized(raw, daily, 0.10)
    S = daily.cov().to_numpy() * 252
    x = w.iloc[0].to_numpy()
    assert abs(np.sqrt(x @ S @ x) - 0.10) < 0.01  # the sleeve hits its target
    naive = 0.10 / np.sqrt(3) / (daily.std() * np.sqrt(252))  # target/√n: three clones ≈ 17 % volatility
    assert np.sqrt(naive.to_numpy() @ S @ naive.to_numpy()) > 0.15


def test_baseline_universe_has_no_cash_strategies_or_picks():
    cfg = pf.load_config()
    u = pf.baseline_universe(cfg)["universe"]
    assert "BIL" not in u and "TREND" not in u and "CRISIS" not in u
    assert not set(pf.OWNER_PICKS) & set(u)


def test_ex_ante_vol_is_trailing():
    idx = pd.date_range("2000-01-07", periods=300, freq="W-FRI")
    ret = pd.Series(RNG.normal(0, 0.02, len(idx)), idx)
    v = pf.ex_ante_vol(ret)
    assert v.iloc[:51].isna().all()
    assert abs(v.iloc[200] - ret.iloc[45:201].std() * np.sqrt(52)) < 1e-12
