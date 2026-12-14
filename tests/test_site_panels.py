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
