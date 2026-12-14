"""Panels of the public dashboard site: one failing panel never stops the others."""

import json

import numpy as np
import pandas as pd

from macro import site_panels as sp


def test_site_skips_a_failing_panel_and_writes_the_rest(tmp_path):
    s = sp.Site(tmp_path)
    idx = pd.date_range("2000-01-31", periods=400, freq="ME")
    s.add(
        "Macro",
        "ok",
        "Série",
        "line",
        lambda: sp.series_frame(pd.Series(np.arange(400.0), index=idx, name="x"), 10),
    )
    s.add("Macro", "bad", "Panne", "table", lambda: {}["missing"])
    s.add(
        "Macro", "k", "Chiffres", "kpis", lambda: sp.kpis([("a", 0.1, "pct", ""), ("b", "Calme", "text", "")])
    )
    s.write("2026-12-14")
    man = json.loads((tmp_path / "panels.json").read_text())
    assert [p["id"] for p in man["panels"]] == ["ok", "k"]
    df = pd.read_csv(tmp_path / "ok.csv")
    assert list(df.columns) == ["date", "x"] and len(df) == 121  # last 10 years, monthly
    assert not (tmp_path / "bad.csv").exists()


def test_recent_feeds_keep_only_the_last_hours_newest_first(tmp_path):
    arc = tmp_path / "archive"
    arc.mkdir()
    pd.DataFrame(
        {
            "first_seen": ["2026-12-10 08:00:00+00:00", "2026-12-14 09:00:00+00:00", "2026-12-14 11:00:00+00:00", "2026-12-15 09:00:00+00:00"],
            "published": ["", "", "", ""],
            "source": ["a", "b", "c", "d"],
            "title": ["old", "kept", "newest", "future"],
            "link": ["", "", "", ""],
            "tags": ["", "", "", ""],
            "sentiment": [0.1, -0.5, 0.7, 0.0],
            "novelty": [1.0, 1.0, 1.0, 1.0],
        }
    ).to_csv(arc / "news_scored.csv", index=False)  # fmt: skip
    out = tmp_path / "out"
    out.mkdir()
    assert sp.recent_feeds(out, arc, now=pd.Timestamp("2026-12-14 12:00", tz="UTC"), hours=72) == [
        "news_recent.csv"
    ]
    df = pd.read_csv(out / "news_recent.csv")
    assert df["title"].tolist() == ["newest", "kept"]


def test_inflation_panels_show_year_on_year_rates_not_index_levels():
    idx = pd.date_range("2020-01-31", periods=36, freq="ME")
    levels = pd.DataFrame({"headline": 100 * 1.03 ** (np.arange(36) / 12)}, index=idx)
    out = sp.yoy(levels, ["headline", "missing"])
    assert list(out.columns) == ["headline"]
    assert out["headline"].iloc[:12].isna().all()
    assert np.allclose(out["headline"].iloc[12:], 3.0)
