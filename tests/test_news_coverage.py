"""News cover the whole market (owner request 2026-12-16: 70% of the headlines were memory chips)."""

import importlib
import sys

import numpy as np
import pandas as pd

from macro import news
from macro.config import ROOT

sys.path.insert(0, str(ROOT / "scripts"))


def _df(counts: dict[str, int]) -> pd.DataFrame:
    rows = []
    t0 = pd.Timestamp("2026-12-16", tz="UTC")
    for src, n in counts.items():
        rows += [
            {"title": f"{src} {i}", "source": src, "published": t0 - pd.Timedelta(minutes=i)}
            for i in range(n)
        ]
    return pd.DataFrame(rows).sort_values("published", ascending=False)


def test_one_feed_cannot_crowd_out_the_rest():
    df = _df({"chips": 300, "rates": 40, "fx": 5})
    out = news.apply_quota(df, max_share=0.15, min_keep=10)
    cap = int(np.ceil(0.15 * len(df)))
    assert (out["source"] == "chips").sum() == cap
    assert (out["source"] == "rates").sum() == 40 and (out["source"] == "fx").sum() == 5
    # the newest are kept
    assert (
        out[out["source"] == "chips"]["published"].min()
        == df[df["source"] == "chips"]["published"].iloc[cap - 1]
    )


def test_coverage_counts_each_class_once_per_headline():
    df = pd.DataFrame({"tags": [["Micron", "Fed"], ["Micron"], ["Rates"], []]})
    cov = news.coverage(
        df, {"Semis": ["Micron", "SK Hynix"], "Taux": ["Rates"], "Banques": ["Fed"], "FX": ["Dollar"]}
    )
    assert cov.loc["Semis", "headlines"] == 2 and cov.loc["FX", "headlines"] == 0
    assert cov.loc["Semis", "share"] == 2 / 3


def test_config_maps_every_class_tag_and_entity_to_known_names():
    cfg = news.load()
    tags = set(cfg["tags"])
    assert all(t in tags for ts in cfg["classes"].values() for t in ts)
    assert set(cfg["scoring"]["entities"]) <= tags
    import yaml

    uni = set(
        yaml.safe_load((ROOT / "config" / "portfolio.yaml").read_text(encoding="utf-8"))["universe"]
    ) | {"MARKET"}
    assert all(a in uni for e in cfg["scoring"]["entities"].values() for a in e["assets"])
    # memory chips are one feed among many
    assert sum("Memory chips" in f["name"] for f in cfg["feeds"]) == 1 and len(cfg["feeds"]) >= 20


def test_coverage_flags_and_cached_sentiment(tmp_path, monkeypatch):
    sn = importlib.import_module("score_news")
    monkeypatch.setattr(sn, "COVERAGE", tmp_path / "cov.csv")
    t = pd.Timestamp("2026-12-16 12:00", tz="UTC")
    arch = pd.DataFrame(
        {
            "first_seen": [t] * 10,
            "tags": [["Micron"]] * 8 + [["Rates"]] * 2,
            "title": [f"h{i}" for i in range(10)],
            "sentiment": [0.5] * 10,
        }
    )
    cfg = {
        "coverage": {"max_share": 0.3, "min_headlines": 3},
        "classes": {"Semis": ["Micron"], "Taux": ["Rates"], "FX": ["Dollar"]},
    }
    cov = sn.news_coverage(arch, cfg)
    assert cov.loc["Semis", "flag"] == "trop dominant" and cov.loc["FX", "flag"] == "peu couvert"
    assert (tmp_path / "cov.csv").exists()
    calls = []
    fn = sn.cached_sentiment(arch, lambda ts: calls.append(list(ts)) or np.full(len(ts), -0.2))
    assert list(fn(["h0", "new"])) == [0.5, -0.2] and calls == [["new"]]


def test_desk_dossier_news_are_the_desk_classes_without_repeats():
    ep = importlib.import_module("evening_prep")
    now = pd.Timestamp("2026-12-16 12:00", tz="UTC")
    arch = pd.DataFrame(
        {
            "first_seen": [now] * 3,
            "published": [now] * 3,
            "title": ["Yields jump - Bloomberg", "Yields jump - Bloomberg.com", "Micron falls"],
            "source": ["Bloomberg (via Google News)"] * 3,
            "tags": [["Rates"], ["Rates"], ["Micron"]],
            "sentiment": [-0.8, -0.7, -0.9],
            "novelty": [1.0, 1.0, 1.0],
            "link": ["u1", "u2", "u3"],
        }
    )
    cfg = news.load()
    out = ep.news_lines(arch, cfg, ["Taux"], now)
    assert len(out) == 1 and "Yields jump" in out[0]
    assert "peu couverte" in ep.news_lines(arch, cfg, ["Changes"], now)[0]
