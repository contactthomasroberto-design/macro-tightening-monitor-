"""Token budget (owner decision 2026-12-15): GitHub computes what the desk meetings and the committee
used to recompute, and the desk dossier is self-contained."""

import importlib
import sys

import numpy as np
import pandas as pd

from macro import forecast_check as fc
from macro.config import ROOT

sys.path.insert(0, str(ROOT / "scripts"))


def _walk(n=4000, seed=1):
    idx = pd.bdate_range("2010-01-01", periods=n)
    return pd.Series(100 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0, 0.01, n))), index=idx)


def test_proposals_get_their_naive_probability_and_edge():
    s = _walk()
    d0 = s.index[-200]
    props = pd.DataFrame(
        [
            {
                "date": d0,
                "agent": "a",
                "ticker": "X",
                "direction": "above",
                "threshold": -0.5,
                "horizon": d0 + pd.Timedelta(days=30),
                "probability": 0.99,
                "target": None,
                "metric": None,
            },
            {
                "date": d0,
                "agent": "b",
                "ticker": "X",
                "direction": "above",
                "threshold": 0.0,
                "horizon": d0 + pd.Timedelta(days=30),
                "probability": "n.d.",
                "target": None,
                "metric": None,
            },
            {
                "date": d0,
                "agent": "c",
                "ticker": "IGNORED",
                "direction": "above",
                "threshold": 0.0,
                "horizon": d0 + pd.Timedelta(days=30),
                "probability": 0.5,
                "target": "X",
                "metric": "return",
            },
        ]
    )
    out = fc.proposals_naive(props, lambda k: s if k == "X" else None)
    # a −50 % drop in a month never happened: the naive is close to 1 and a 0.99 adds nothing
    assert out.loc[0, "naive"] > 0.95 and bool(out.loc[0, "low_edge"])
    # unreadable probability: no baseline, no crash
    assert np.isnan(out.loc[1, "naive"])
    # `target` overrides the ticker
    assert 0.3 < out.loc[2, "naive"] < 0.7
    assert abs(out.loc[2, "edge"] - (0.5 - out.loc[2, "naive"])) < 1e-12


def test_dossier_flags_missing_closes_and_suspect_quotes(monkeypatch):
    ep = importlib.import_module("evening_prep")
    today = pd.Timestamp("2026-12-15")
    fresh = pd.Series([1.0, 1.0], index=pd.to_datetime(["2026-12-14", "2026-12-15"]))
    stale = pd.Series([1.0, 1.0], index=pd.to_datetime(["2026-12-10", "2026-12-11"]))
    monkeypatch.setattr(ep, "get", lambda t: {"OK": fresh, "OLD": stale}.get(t))
    scan = pd.DataFrame(
        {"ticker": ["OK", "EWY"], "date": ["2026-12-15"] * 2, "d1": [0.001, -0.14], "vol": [0.2, 0.25]}
    )
    out = "\n".join(ep.data_quality(["OK", "OLD", "NONE", "EWY"], scan, today))
    assert "OLD : dernière clôture au 11/12" in out
    assert "NONE : **aucune donnée**" in out
    assert "EWY" in out and "recouper" in out
    assert "OK :" not in out
    assert ep.data_quality(["OK"], scan.iloc[:1], today)[0].startswith("Rien à signaler")


def test_dossier_model_and_houses_sections():
    ep = importlib.import_module("evening_prep")
    why = pd.DataFrame(
        {
            "asset": ["SPY", "XLE"],
            "target": [0.2, 0.05],
            "benchmark": [0.38, 0.0],
            "active": [-0.18, 0.05],
            "against": [None, "valeur"],
            "pour_trend": [0.3, 0.5],
            "pour_value": [0.55, 0.0],
        }
    )
    rows = ep.model_lines(why, ["XLE"])
    assert len(rows) == 3 and "XLE" in rows[2] and "trend 50 %" in rows[2] and "valeur" in rows[2]
    views = [
        {"institution": "Old", "date": "2025-01-01", "stances": {"XLE": 1}},
        {"institution": "New", "date": "2026-12-01", "stances": {"XLE": -0.5, "SPY": 1}, "url": "u"},
    ]
    h = ep.house_lines(views, ["XLE"], pd.Timestamp("2026-12-15"))
    assert h == ["- New (01/12/2026) : XLE -0,5 — u"]
