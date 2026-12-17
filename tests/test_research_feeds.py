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


# ------------------------------------------------------------------ extra free sources (macro.extra_sources)
from macro import extra_sources as xs  # noqa: E402


def test_parse_snb_and_boe():
    snb = '﻿"CubeId";"snboffzisa"\n"PublishingDate";"2026-11-23 09:00"\n\n"Date";"D0";"Value"\n"2026-09";"LZ";"0.25"\n"2026-09";"SRF";"2.9"\n"2026-10";"LZ";"0"\n'
    s = xs.parse_snb(snb)
    assert list(s.values) == [0.25, 0.0] and s.index[-1] == pd.Timestamp("2026-10-01")
    b = xs.parse_boe("DATE,IUDBEDR\n11 Dec 2026,3.75\n14 Dec 2026,4\n")
    assert b.iloc[-1] == 4 and b.index[-1] == pd.Timestamp("2026-12-14")


def test_parse_oecd_wide():
    t = "REF_AREA,TIME_PERIOD,OBS_VALUE\nUSA,2026-10,100.9\nDEU,2026-10,101.0\nUSA,2026-11,101.0\n"
    df = xs.parse_oecd(t)
    assert df.loc["2026-11-01", "USA"] == 101.0 and np.isnan(df.loc["2026-11-01", "DEU"])


def test_auctions_types_terms_and_comparison():
    rows = [
        {
            "auction_date": f"2026-{m:02d}-10",
            "security_type": "Note",
            "security_term": t,
            "offering_amt": "39000000000",
            "bid_to_cover_ratio": str(b),
            "high_yield": "4.5",
            "high_investment_rate": "null",
            "indirect_bidder_accepted": "20",
            "primary_dealer_accepted": "10",
            "total_accepted": "40",
            "inflation_index_security": "No",
            "floating_rate": "No",
        }
        for m, t, b in [(7, "10-Year", 2.4), (8, "9-Year 11-Month", 2.6), (9, "9-Year 10-Month", 2.9)]
    ]
    rows.append(
        {
            **rows[0],
            "auction_date": "2026-12-20",
            "bid_to_cover_ratio": "null",
            "inflation_index_security": "Yes",
        }
    )
    df = xs.parse_auctions(rows)
    assert set(df["security_term"]) == {"10-Year"} and (df["security_type"] == "TIPS").sum() == 1
    t = xs.auction_table(df)
    last = t.iloc[0]
    assert last["btc"] == 2.9 and np.isclose(last["btc_prev"], 2.5) and np.isclose(last["indirect"], 0.5)
    up = xs.upcoming_auctions(df, pd.Timestamp("2026-12-15"))
    assert list(up["type"]) == ["TIPS"]


def test_positioning_percentile_and_seasonal_gap():
    d = pd.date_range("2024-01-02", periods=60, freq="W-TUE")
    c = pd.DataFrame({"date": d, "code": "088691", "net": np.arange(60.0), "oi": 100.0})
    t = xs.positioning_table(c, {"088691": "Or"})
    assert t.iloc[0]["pct"] == 1.0 and t.iloc[0]["d1w"] == 1.0 and np.isclose(t.iloc[0]["share_oi"], 0.59)
    w = pd.date_range("2019-01-04", "2026-12-04", freq="W-FRI")
    s = pd.Series(100.0, w)
    s.iloc[-1] = 110.0
    g = xs.seasonal_gap(s)
    assert np.isclose(g["gap"], 0.10) and g["d1w"] == 10.0


def test_release_dates_keep_watched_releases_only():
    js = {
        "release_dates": [
            {"release_id": 10, "release_name": "Consumer Price Index", "date": "2026-12-17"},
            {"release_id": 999, "release_name": "Other", "date": "2026-12-16"},
        ]
    }
    df = xs.parse_release_dates(js, {10: "Inflation (CPI)"})
    assert list(df["name"]) == ["Inflation (CPI)"]


def test_nominal_term():
    assert xs.nominal_term("29-Year 10-Month") == "30-Year"
    assert xs.nominal_term("17-Week") == "17-Week"


def test_surprise_index_sign_and_decay():
    m = pd.date_range("2010-01-01", periods=200, freq="MS")
    rng = np.random.default_rng(1)
    level = pd.Series(100 + np.cumsum(rng.normal(0.2, 0.1, 200)), m)
    level.iloc[-1] = level.iloc[-2] + 2.0  # a big jump in the last print
    sur = br.surprises(level, "index")
    assert sur["z"].iloc[-1] > 3
    asof = m[-1] + pd.offsets.MonthEnd(0) + pd.Timedelta(days=15)
    up, d = br.surprise_index({"X": (sur, 15)}, asof)
    down, _ = br.surprise_index({"UNRATE": (sur, 15)}, asof)
    assert up > 0 and down == -up and d.iloc[0]["id"] == "X"


def test_bulletin_json_has_no_nan():
    import importlib.util
    import json
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "scripts"))
    spec = importlib.util.spec_from_file_location("macro_briefing", root / "scripts" / "macro_briefing.py")
    mb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mb)
    out = json.dumps(mb._clean({"a": [float("nan"), np.float64(1.5)], "b": {"c": np.inf}}), allow_nan=False)
    assert out == '{"a": [null, 1.5], "b": {"c": null}}'


# ------------------------------------------------------------------ attribution and bet marks
def test_contributions_reconcile_with_paper_nav():
    from macro import portfolio_live as pl

    idx = pd.bdate_range("2026-01-01", periods=40)
    rng = np.random.default_rng(3)
    px = pd.DataFrame(100 * np.exp(np.cumsum(rng.normal(0, 0.01, (40, 3)), axis=0)), idx, columns=list("ABC"))
    book = pd.DataFrame(
        {
            "date": [idx[0]] * 3 + [idx[20]] * 3,
            "asset": list("ABC") * 2,
            "weight": [0.5, 0.3, 0.2, 0.2, 0.2, 0.6],
        }
    )
    nav, _ = pl.paper_nav(book, px)
    c = pl.contributions(book, px)
    assert np.isclose(pl.attribution(c, nav).sum(), nav.iloc[-1] - 1)
    assert np.isclose(pl.attribution(c, nav, 10).sum(), nav.iloc[-1] / nav.iloc[-11] - 1)


def test_mark_open_level_and_return():
    from macro import fund_process as fp

    idx = pd.bdate_range("2026-11-02", periods=30)
    s = pd.Series(np.linspace(100, 110, 30), idx)
    df = pd.DataFrame(
        [
            {
                "id": "a",
                "agent": "x",
                "claim": "c",
                "target": "T",
                "metric": "return",
                "direction": "above",
                "threshold": 0.05,
                "probability": 0.6,
                "date": idx[0],
                "horizon": "2026-12-31",
                "status": "open",
            },
            {
                "id": "b",
                "agent": "y",
                "claim": "c",
                "target": "T",
                "metric": "level",
                "direction": "below",
                "threshold": 105,
                "probability": 0.6,
                "date": idx[0],
                "horizon": "2026-12-31",
                "status": "open",
            },
            {
                "id": "c",
                "agent": "y",
                "claim": "c",
                "target": "NONE",
                "metric": "level",
                "direction": "below",
                "threshold": 1,
                "probability": 0.6,
                "date": idx[0],
                "horizon": "2026-12-31",
                "status": "open",
            },
        ]
    )
    m = fp.mark_open(df, lambda k: s if k == "T" else None, pd.Timestamp("2026-12-15")).set_index("id")
    assert np.isclose(m.loc["a", "now"], 0.10) and m.loc["a", "on_side"]
    assert m.loc["b", "on_side"] is False or not m.loc["b", "on_side"]
    assert m.loc["c", "on_side"] is None and m.loc["a", "days_left"] == 16


# ------------------------------------------------------------------ regime stress and IC by asset class
def test_regime_stress_renormalises_missing_assets():
    from macro import regime_stress as rs

    m = pd.date_range("2010-01-01", periods=24, freq="MS")
    monthly = pd.DataFrame({"A": 0.01, "B": 0.02}, index=m)
    monthly.loc[m[:12], "B"] = np.nan  # B starts in year 2
    reg = pd.Series(["X"] * 12 + ["Y"] * 12, m)
    t = rs.regime_stress(pd.Series({"A": 0.5, "B": 0.5}), monthly, reg, min_cover=0.4).set_index("regime")
    assert np.isclose(t.loc["X", "mean"], 0.01) and np.isclose(t.loc["X", "cover"], 0.5)
    assert np.isclose(t.loc["Y", "mean"], 0.015) and t.loc["Y", "hit"] == 1.0


def test_monthly_regimes_labels():
    from macro import regime_stress as rs

    q = pd.date_range("2000-01-01", periods=40, freq="QS")
    gdp = pd.Series(100 * 1.01 ** np.arange(40), q)  # about 4 % a year
    pot = pd.Series(100 * 1.005 ** np.arange(40), q)  # about 2 %
    core = pd.Series(
        100 * 1.002 ** np.arange(120), pd.date_range("2000-01-01", periods=120, freq="MS")
    )  # 2.4 %
    r = rs.monthly_regimes(gdp, pot, core).dropna()
    assert set(r) == {"Goldilocks (growth ≥ trend, inflation ≤ target)"}


def test_ic_by_group_within_class():
    from macro import regime_stress as rs

    a = list("ABCDEF")
    groups = dict(zip(a, ["eq", "eq", "eq", "bd", "bd", "bd"], strict=True))
    scores, fwd = {}, {}
    for k in range(20):
        t = pd.Timestamp("2026-01-02") + pd.Timedelta(weeks=k)
        scores[t] = {"trend": pd.Series([1.0, 2.0, 3.0, 1.0, 2.0, 3.0], a)}
        fwd[t] = pd.Series([0.01, 0.02, 0.03, 0.03, 0.02, 0.01], a)  # works on equities, inverted on bonds
    ic = rs.ic_by_group(scores, fwd, groups)
    tab = rs.ic_group_table(ic).set_index("group")
    assert np.isclose(tab.loc["eq", "IC full"], 1.0) and np.isclose(tab.loc["bd", "IC full"], -1.0)


# ------------------------------------------------------------------ evening preparation (macro.prep)
def test_unusual_moves_flags_big_and_skips_stale():
    from macro import prep

    idx = pd.bdate_range(end="2026-12-14", periods=300)
    rng = np.random.default_rng(5)
    calm = pd.Series(4 + np.cumsum(rng.normal(0, 0.01, 300)), idx)
    jump = calm.copy()
    jump.iloc[-1] = jump.iloc[-2] + 0.2  # 20 bp in a day, about 20 standard deviations
    old = jump[:-10]
    mv = prep.unusual_moves(
        {"A": (calm, "a", False), "B": (jump, "b", False), "C": (old, "c", False)},
        today=pd.Timestamp("2026-12-15"),
    )
    assert list(mv["id"]) == ["B"] and mv.iloc[0]["z"] > 5


def test_analogs_find_the_matching_past_month():
    from macro import prep

    m = pd.date_range("1990-01-01", periods=400, freq="MS")
    x = pd.Series(np.sin(np.arange(400) / 7.0), m)
    st = prep.state_matrix({"x": x, "y": x.shift(3).bfill()})
    an = prep.analogs(st, n=3)
    assert len(an) == 3 and an["distance"].iloc[0] < 0.1
    assert all(an["date"] < st.index[-24])
    gaps = an["date"].sort_values().diff().dropna().dt.days
    assert (gaps >= 180).all()


def test_what_followed_price_and_rate():
    from macro import prep

    m = pd.date_range("2000-01-01", periods=30, freq="MS")
    px = pd.Series(np.linspace(100, 129, 30), m)
    rate = pd.Series(np.linspace(5, 2.1, 30), m)
    f = prep.what_followed([m[0], m[-2]], {"P": (px, True), "R": (rate, False)}).set_index("date")
    assert np.isclose(f.loc[m[0], "P 12m"], 112 / 100 - 1) and np.isclose(f.loc[m[0], "R 3m"], -0.3)
    assert "P 3m" not in f.columns or np.isnan(f.loc[m[-2]].get("P 3m", np.nan))


def test_memory_keeps_the_analyst_text_and_refreshes_the_auto_block():
    from macro import prep

    dec = pd.DataFrame(
        [
            {
                "agent": "a",
                "status": "open",
                "date": "2026-12-01",
                "horizon": "2026-12-31",
                "probability": 0.6,
                "claim": "X monte",
                "outcome": None,
            }
        ]
    )
    first = prep.merge_memory(None, "a", "Analyste A", prep.memory_auto_block("a", dec))
    edited = first.replace("_(thèse, date, ce qui la ferait abandonner)_", "Ma thèse sur X")
    dec.loc[0, ["status", "outcome"]] = ["resolved", 1]
    again = prep.merge_memory(edited, "a", "Analyste A", prep.memory_auto_block("a", dec))
    assert "Ma thèse sur X" in again and "**gagné**" in again and again.count(prep.AUTO_START) == 1


def test_bets_due_and_prep_sheet():
    from macro import prep

    dec = pd.DataFrame(
        [
            {
                "id": "b1",
                "agent": "a",
                "claim": "c",
                "target": "SPY",
                "metric": "return",
                "direction": "above",
                "threshold": 0.0,
                "probability": 0.6,
                "date": "2026-12-01",
                "horizon": "2026-12-17",
                "status": "open",
            },
            {
                "id": "b2",
                "agent": "a",
                "claim": "c",
                "target": "SPY",
                "metric": "return",
                "direction": "above",
                "threshold": 0.0,
                "probability": 0.6,
                "date": "2026-12-01",
                "horizon": "2027-01-17",
                "status": "open",
            },
        ]
    )
    due = prep.bets_due(dec, pd.Timestamp("2026-12-15"))
    assert list(due["id"]) == ["b1"]
    md = prep.bet_prep_markdown(due.iloc[0], {"now": 0.012, "on_side": True})
    assert "+1.20 %" in md and "du bon côté" in md


def test_bet_prep_keeps_author_text():
    """Regression (comité du 16/12/2026): the 18:27 refresh blanked a sheet the author had completed."""
    from macro import prep

    d = {
        "id": "b1",
        "agent": "a",
        "claim": "c",
        "target": "AGG",
        "metric": "return",
        "direction": "below",
        "threshold": 0.0,
        "probability": 0.45,
        "date": "2026-11-18",
        "horizon": "2026-12-18",
    }
    blank = prep.bet_prep_markdown(d, {"now": 0.0107, "on_side": False})
    assert not prep.bet_prep_completed(blank)
    assert prep.refresh_bet_prep(None, blank) == blank
    assert prep.refresh_bet_prep(blank, blank) == blank

    done = blank.split(prep.AUTHOR_HEADER)[0] + prep.AUTHOR_HEADER + "\n\n1. **La thèse tient-elle ?** Non.\n"
    assert prep.bet_prep_completed(done)
    fresh = prep.bet_prep_markdown(d, {"now": 0.0105, "on_side": False})
    out = prep.refresh_bet_prep(done, fresh)
    assert "**La thèse tient-elle ?** Non." in out  # the author's text survives
    assert "+1.05 %" in out and "+1.07 %" not in out  # the GitHub header is refreshed


def test_bulletin_sections_split():
    from macro import prep

    s = prep.bulletin_sections("# T\n\n## 1. Un\nA\n## 4 bis. Deux\nB\n")
    assert set(s) == {"1", "4 bis"} and s["4 bis"].endswith("B")
