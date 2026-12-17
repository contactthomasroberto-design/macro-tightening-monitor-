"""H65: the committee changes the model only by rule."""

import numpy as np
import pandas as pd
import yaml

from macro import model_governance as gov

R = dict(gov.DEFAULTS)
CUR = {
    "Sharpe": 0.60,
    "Sharpe 1re moitié": 0.5,
    "Sharpe 2e moitié": 0.7,
    "Sharpe récent": 0.6,
    "max drawdown": -0.15,
}


def prop(i, reg="2026-12-01", change=None, status="pending"):
    return {"id": i, "registered": reg, "change": change or {"model.confidence.value": 0.0}, "status": status}


def test_only_allowed_keys_within_bounds():
    assert gov.validate({"model.confidence.value": 0.05}) == []
    assert gov.validate({"model.trend_horizons": [4, 52]}) == []
    assert gov.validate({"model.confidence.committee": 0.15})  # its own weight
    assert gov.validate({"risk.vol_cap": 2.0})
    assert gov.validate({"model.confidence.trend": 0.9})
    assert gov.validate({})


def test_every_criterion_must_hold():
    good = dict(
        CUR, **{"Sharpe": 0.66, "Sharpe 1re moitié": 0.55, "Sharpe 2e moitié": 0.75, "Sharpe récent": 0.65}
    )
    assert gov.passes(CUR, good, R)[0]
    assert not gov.passes(CUR, dict(good, Sharpe=0.63), R)[0]  # gain too small
    assert not gov.passes(CUR, dict(good, **{"Sharpe 1re moitié": 0.4}), R)[0]  # one half worse
    assert not gov.passes(CUR, dict(good, **{"max drawdown": -0.17}), R)[0]


def test_window_registration_and_budget():
    d = {
        "rules": R,
        "proposals": [prop("P001"), prop("P002", reg="2026-12-10"), prop("P003"), prop("P004"), prop("P005")],
    }
    assert gov.due(d, "2026-11-20") == []  # outside the window
    ids = [p["id"] for p in gov.due(d, "2026-12-20")]
    assert "P002" not in ids  # registered 10 days before
    assert len(ids) == 3


def test_one_change_per_window_effective_next_month_and_veto(tmp_path):
    a = prop("P001", status="passed") | {"window": "2026-12", "result": {"gain": 0.06}}
    b = prop("P002", status="passed", change={"model.view_scale": 0.3}) | {
        "window": "2026-12",
        "result": {"gain": 0.09},
    }
    d = {"rules": R, "proposals": [a, b]}
    best = gov.adopt(d, "2026-12-20")
    assert best["id"] == "P002" and best["effective"] == "2027-01-01"
    assert a["status"] == "pending"  # back in the queue
    assert gov.adopt(d, "2026-12-27") is None  # one per window
    path = tmp_path / "p.yaml"
    path.write_text(yaml.safe_dump(d))
    cfg = {"model": {"view_scale": 0.25}}
    assert gov.apply(cfg, pd.Timestamp("2026-12-31"), path)["model"]["view_scale"] == 0.25
    assert gov.apply(cfg, pd.Timestamp("2027-01-01"), path)["model"]["view_scale"] == 0.3
    assert gov.version("0.4.2", pd.Timestamp("2027-01-02"), path) == "0.4.2+P002"
    b["veto"] = True
    path.write_text(yaml.safe_dump(d))
    assert gov.apply(cfg, pd.Timestamp("2027-01-02"), path)["model"]["view_scale"] == 0.25


def test_live_file_has_no_change_in_force():
    d = gov.load()
    assert gov.in_force(d, pd.Timestamp("2026-12-17")) == []


def test_significance_gets_harder_with_every_trial():
    good = dict(
        CUR, **{"Sharpe": 0.66, "Sharpe 1re moitié": 0.55, "Sharpe 2e moitié": 0.75, "Sharpe récent": 0.65}
    )
    assert gov.passes(CUR, good, R, t=2.0, n_trials=1)[0]
    assert not gov.passes(CUR, good, R, t=2.0, n_trials=10)[0]  # 2.0 < 2.58
    assert gov.required_t(10) > gov.required_t(1)


def test_block_t_of_return_difference():
    idx = pd.date_range("2005-01-07", periods=1040, freq="W-FRI")
    noise = pd.Series(np.random.default_rng(0).normal(0, 0.01, len(idx)), idx)
    cur = noise
    assert gov.diff_t(cur, cur + 0.002) > 5  # a clear, steady edge
    assert np.isnan(gov.diff_t(cur, cur))  # no difference at all: no evidence
    assert not gov.passes(CUR, CUR, R, t=float("nan"))[0]
