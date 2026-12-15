"""Explaining the book (src/macro/explain.py) and checking forecasts against a naive forecaster
(src/macro/forecast_check.py)."""

import numpy as np
import pandas as pd
import pytest

from macro import explain as ex
from macro import forecast_check as fc
from macro import portfolio as pf


def _setup(omega=None):
    rng = np.random.default_rng(0)
    assets = ["SPY", "AGG", "GLD", "EWJ"]
    x = rng.normal(size=(300, 4)) * [0.03, 0.01, 0.02, 0.025]
    x[:, 3] += 0.6 * x[:, 0]
    cov = pd.DataFrame(np.cov(x.T) * 52, index=assets, columns=assets)
    w_eq = pd.Series([0.6, 0.4, 0.0, 0.0], index=assets)
    views = {
        "trend": pd.Series({"SPY": 0.5, "GLD": -0.4, "EWJ": 0.2}),
        "carry": pd.Series({"AGG": 0.6, "SPY": np.nan}),
        "committee": pd.Series({"EWJ": 0.4}),
        "news": pd.Series({"SPY": 1.0}),  # confidence 0: ignored
    }
    model = {
        "risk_aversion": 2.5,
        "tau": 0.05,
        "view_scale": 0.25,
        "confidence": {"trend": 0.3, "carry": 0.15, "committee": 0.05, "news": 0.0},
    }
    if omega:
        model["omega"] = omega
    return cov, w_eq, views, {"model": model}


@pytest.mark.parametrize("omega", [None, "correlated"])
def test_family_parts_add_up_to_the_black_litterman_posterior(omega):
    cov, w_eq, views, cfg = _setup(omega)
    parts = ex.bl_parts(cov, w_eq, views, cfg)
    mu, pi = pf.black_litterman(cov, w_eq, views, cfg)
    assert set(parts.columns) == {"trend", "carry", "committee"}  # zero-confidence family left out
    assert np.allclose(parts.sum(axis=1), mu - pi, atol=1e-12)


def test_drivers_shares_and_sentences():
    cov, w_eq, views, cfg = _setup()
    tilts = ex.family_tilts(ex.bl_parts(cov, w_eq, views, cfg), cov, 2.5)
    target = pd.Series({"SPY": 0.5, "AGG": 0.38, "GLD": -0.03, "EWJ": 0.15})
    drv = ex.drivers(target, w_eq, tilts, {"EWJ": "Actions japonaises"})
    assert list(drv["asset"])[0] == "EWJ"  # largest tilt first
    pour = drv[[c for c in drv.columns if c.startswith("pour_")]]
    assert np.allclose(pour.sum(axis=1)[pour.sum(axis=1) > 0], 1.0)
    s = ex.sentence(drv.iloc[0])
    assert s.startswith("Actions japonaises (EWJ) : acheté hors indice de 15,0 pts") and "Porté par" in s
    shares = ex.book_shares(drv)
    assert abs(shares.sum() - 1) < 1e-9
    lines = ex.summary(drv, shares)
    assert len(lines) == 4 and lines[0].startswith("Les écarts du livre")


def test_a_tilt_no_family_asks_for_is_said_to_come_from_the_constraints():
    row = {
        "asset": "AGG",
        "name": "AGG",
        "target": 0.30,
        "benchmark": 0.40,
        "active": -0.10,
        "views_tilt": 0.05,  # the views ask for more AGG, the book holds less: constraints
        "against": "portage",
        "pour_carry": 0.0,
    }
    assert "Aucune famille de signaux ne le porte" in ex.sentence(row)


def _rw(n=4000, seed=1, drift=0.0003):
    idx = pd.bdate_range("2008-01-01", periods=n)
    return pd.Series(100 * np.exp(np.cumsum(np.random.default_rng(seed).normal(drift, 0.01, n))), index=idx)


def test_naive_probability_is_point_in_time_and_sensible():
    s = _rw()
    date, hz = s.index[3000], s.index[3000] + pd.Timedelta(days=30)
    p0 = fc.naive_probability(s, date, hz, "return", "above", 0.0)
    assert 0.5 < p0 < 0.7  # positive drift: a bit more than a coin
    p_far = fc.naive_probability(s, date, hz, "return", "above", 0.5)
    assert p_far < 0.01
    # data after the bet's date must not change its naive probability
    s2 = s.copy()
    s2.loc[s.index > date] *= 3
    assert fc.naive_probability(s2, date, hz, "return", "above", 0.0) == p0
    # a level bet starts from today's value
    lvl = fc.naive_probability(s, date, hz, "level", "below", float(s.loc[:date].iloc[-1]))
    assert 0.3 < lvl < 0.5
    assert fc.naive_probability(s.iloc[:30], s.index[29], hz, "return", "above", 0.0) is None


def test_skill_against_the_naive_forecaster_and_consensus_flag():
    spx = _rw(seed=2)
    other = spx * 0.5 + _rw(seed=3) * 0.1  # moves with the S&P 500
    get = {"SPY": spx, "EWJ": other, "XLF": other, "HYG": other, "XLE": other, "LQD": other}.get
    d0 = str(spx.index[3000].date())
    hz = str((spx.index[3000] + pd.Timedelta(days=30)).date())
    rows = []
    for i, t in enumerate(["SPY", "EWJ", "XLF", "HYG", "XLE", "LQD"]):
        rows.append(
            {
                "id": f"b{i}",
                "date": d0,
                "agent": "a" if i < 3 else "b",
                "target": t,
                "metric": "return",
                "direction": "above",
                "threshold": 0.0,
                "horizon": hz,
                "probability": 0.95,
                "status": "resolved",
                "outcome": 1 if i % 2 else 0,
            }
        )
    nv = fc.add_naive(pd.DataFrame(rows), get)
    assert nv["naive"].between(0.3, 0.8).all() and (nv["edge"] > 0.1).all()
    sk = fc.skill_vs_naive(nv)
    assert sk.loc["team", "resolved_vs_naive"] == 6
    assert sk.loc["team", "skill vs naive"] < 0  # confident and right half the time: worse than history
    cons = fc.consensus(nv, get)
    assert bool(cons.iloc[0]["flag"]) and cons.iloc[0]["risk_on"] == 6


def test_complexity_budget_holds():
    cfg = pf.load_config()
    active = [f for f, c in cfg["model"]["confidence"].items() if float(c) > 0]
    budget = int(cfg["model"]["max_families"])
    assert len(active) <= budget, (
        f"{len(active)} active view families for a budget of {budget}: drop one first"
    )


def test_a_tilt_the_views_explain_only_in_part_says_so():
    row = {
        "asset": "SPY",
        "name": "Actions US",
        "target": 0.20,
        "benchmark": 0.38,
        "active": -0.18,
        "views_tilt": -0.045,
        "against": "",
        "pour_value": 0.6,
        "pour_trend": 0.4,
    }
    s = ex.sentence(row)
    assert "Porté par : valeur 60 %, tendance 40 %." in s and "qu'une partie de l'écart" in s


def test_survivorship_free_universe_drops_the_owner_picks():
    cfg = pf.load_config()
    clean = pf.survivorship_free(cfg)
    assert not set(pf.OWNER_PICKS) & set(clean["universe"])
    assert clean["sleeves"]["semis"]["min"] == 0.0 and clean["universe"]["SOXX"]["min"] == 0.0
    assert set(pf.OWNER_PICKS) <= set(cfg["universe"])  # the live config is untouched


def test_house_views_are_reading_not_a_signal_family():
    assert float(pf.load_config()["model"]["confidence"]["house"]) == 0.0


def test_live_book_against_the_backtest_rebases_on_the_first_week():
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import export_dashboard as ed

    days = pd.bdate_range("2026-11-20", "2026-12-11")
    nav = pd.Series(np.linspace(1.0, 1.03, len(days)), index=days)
    weeks = pd.date_range("2026-11-13", "2026-12-11", freq="W-FRI")
    rets = pd.Series(0.01, index=weeks)
    b = {"paper_nav": nav, "backtests": {"full model": {"returns": rets}}, "benchmark": rets / 2}
    out = ed.live_vs_backtest(b)
    assert out.iloc[0][["paper book", "backtested model", "benchmark 60/40"]].tolist() == [1.0, 1.0, 1.0]
    assert abs(out.iloc[-1]["backtested model"] - 1.01**3) < 1e-9  # three weeks after the start
    assert abs(out.iloc[-1]["gap"] - (1.03 - 1.01**3)) < 1e-6
    assert ed.live_vs_backtest({"paper_nav": nav.iloc[:1]}).empty
