"""Whole-market scanner and macro bulletin (computed by GitHub, no AI)."""

from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pandas as pd

from macro import briefing as br
from macro import scanner as sc


def _px(n: int = 800, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range(end="2026-12-14", periods=n)
    spy = 100 * np.exp(np.cumsum(rng.normal(0.0004, 0.01, n)))
    tlt = 100 * np.exp(np.cumsum(rng.normal(0.0, 0.008, n)))
    return pd.DataFrame({"SPY": spy, "TLT": tlt, "UP": np.linspace(50, 100, n)}, index=idx)


def test_scanner_config_loads_every_class():
    classes = sc.load()
    assert len(classes) > 100
    assert {"Crédit", "Matières premières", "Crypto", "Devises"} <= set(classes.values())


def test_metrics_returns_status_and_year_to_date():
    px = _px()
    m = sc.metrics(
        px,
        {"SPY": "Actions US", "TLT": "Obligations d'État", "UP": "Test"},
        held={"SPY": 0.3},
        universe={"SPY", "TLT"},
    ).set_index("ticker")
    assert m.loc["SPY", "statut"] == "détenu"
    assert m.loc["TLT", "statut"] == "univers"
    assert m.loc["UP", "statut"] == "hors univers"
    s = px["UP"]
    expected = s.iloc[-1] / s[s.index.year < 2026].iloc[-1] - 1
    assert np.isclose(m.loc["UP", "ytd"], expected)
    assert np.isclose(m.loc["UP", "d1"], s.iloc[-1] / s.iloc[-2] - 1)
    assert m.loc["UP", "trend"] > 0  # a steadily rising line has a positive trend score
    assert m.loc["SPY", "corr_spy"] == 1.0


def test_diversification_skips_held_and_is_neutral_for_the_book_itself():
    px = _px()
    book = px["SPY"]
    d = sc.diversification(px.assign(BOOK=book), book, held={"SPY": 1.0}).set_index("ticker")
    assert "SPY" not in d.index
    assert abs(d.loc["BOOK", "d_sharpe"]) < 1e-9  # adding the book to itself changes nothing
    assert np.isclose(d.loc["BOOK", "corr_book"], 1.0)


def test_reading_level_growth_and_payrolls():
    m = pd.date_range("2024-01-01", periods=26, freq="MS")
    rate = br.reading(pd.Series(np.linspace(4, 5, 26), m), "M", "percent")
    assert rate["kind"] == "niveau" and np.isclose(rate["value"], 5.0)
    cpi = br.reading(pd.Series(100 * 1.003 ** np.arange(26), m), "M", "index 1982-84=100")
    assert cpi["kind"] == "sur un an" and np.isclose(cpi["value"], 1.003**12 - 1)
    nfp = br.reading(pd.Series(150000 + 100 * np.arange(26.0), m), "M", "thousands of persons")
    assert nfp["kind"] == "variation" and np.isclose(nfp["value"], 100)


def test_new_releases_records_state_first_then_reports_only_newer():
    m = pd.date_range("2024-01-01", periods=26, freq="MS")
    s = pd.Series(np.linspace(4, 5, 26), m)
    spec = SimpleNamespace(id="X", description="x", freq="M", region="US", units="percent")
    new, state = br.new_releases([spec], lambda _: s, {})
    assert new == [] and state == {"X": "2026-02-01"}
    new, _ = br.new_releases([spec], lambda _: s, state)
    assert new == []
    longer = pd.concat([s, pd.Series([5.1], [pd.Timestamp("2026-03-01")])])
    new, state = br.new_releases([spec], lambda _: longer, state)
    assert [r["id"] for r in new] == ["X"] and state["X"] == "2026-03-01"


def test_moves_in_percent_and_basis_points():
    s = pd.Series(np.arange(1.0, 31.0), pd.bdate_range("2026-11-01", periods=30))
    p = br.moves(s, pct=True)
    assert np.isclose(p["d1"], 30 / 29 - 1) and np.isclose(p["w1"], 30 / 25 - 1)
    b = br.moves(s / 100, pct=False)  # a rate in %: +0.01 point a day = +1 bp
    assert np.isclose(b["d1"], 1.0) and np.isclose(b["m1"], 21.0)
    assert br.moves(s.iloc[:10], pct=True) is None


def test_next_releases_estimates_from_lag():
    s = pd.Series([1.0, 2.0], pd.to_datetime(["2026-10-01", "2026-11-01"]))
    spec = SimpleNamespace(id="X", description="x", freq="M", release_lag_days=15)
    out = br.next_releases([spec], lambda _: s, pd.Timestamp("2026-12-15"), days=40)
    assert (
        out and out[0]["period"] == pd.Timestamp("2026-12-01") and out[0]["eta"] == pd.Timestamp("2027-01-15")
    )
    assert br.next_releases([spec], lambda _: s, pd.Timestamp("2026-12-01")) == []


def test_fmt_reading_french_and_large_levels():
    assert br.fmt_reading({"unit": "%", "value": 0.037, "prev": 0.041}) == ("+3,7 %", "+4,1 %")
    assert br.fmt_reading({"unit": "pt", "value": 193000.0, "prev": 4.1}) == ("193 000", "4,10")


def test_history_position_percentile_and_window():
    idx = pd.date_range("2000-01-01", periods=400, freq="MS")
    s = pd.Series(np.arange(400.0), idx)
    h = br.history_position(s, years=20)
    assert h["pct"] == 1.0 and h["z"] > 1.5  # the latest point is the highest of a rising series
    assert h["start"] == idx[-1] - pd.DateOffset(years=20)
    assert br.history_position(s.iloc[:10]) is None


def test_spread_aligns_daily_and_monthly():
    d = pd.Series(4.0, pd.bdate_range("2026-01-01", "2026-03-31"))
    m = pd.Series([2.5, 2.6, 2.7], pd.date_range("2026-01-01", periods=3, freq="MS"))
    s = br.spread(d, m)
    assert list(s.round(2)) == [1.5, 1.4, 1.3]
