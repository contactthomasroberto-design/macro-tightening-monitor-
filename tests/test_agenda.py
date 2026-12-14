import pandas as pd

from macro import agenda


def _bets(rows):
    return pd.DataFrame(rows, columns=["agent", "target", "horizon", "status"])


def test_points_bets_and_idle_rank_analysts():
    today = pd.Timestamp("2026-12-14")  # Monday
    watch = {"europe-analyst": ["OAT-Bund z +4.9"] * 9, "fx-strategist": ["yen z +2.5"]}
    bets = _bets(
        [["fx-strategist", "USDJPY", "2026-12-18", "open"], ["fx-strategist", "FXY", "2027-03-01", "open"]]
    )
    hist = pd.DataFrame(
        {
            "date": ["2026-12-13"] * (len(agenda.ANALYSTS) - 2),
            "agent": [a for a in agenda.ANALYSTS if a not in ("europe-analyst", "fx-strategist")],
        }
    )
    t = agenda.score(watch, bets, hist, today)
    top = t.set_index("agent")
    assert top.loc["europe-analyst", "points"] == 9
    assert top.loc["fx-strategist", "bets_due"] == 1  # the March bet is not due
    # capped points (4) + never sat (2) vs 1 point + 2 x 1 bet + never sat (2)
    assert list(t["agent"][:2]) == ["europe-analyst", "fx-strategist"]
    plan = agenda.select(t, today)
    assert plan["mode"] == "séance courte" and len(plan["analysts"]) == agenda.SEATS
    assert plan["analysts"][:2] == ["europe-analyst", "fx-strategist"]
    assert plan["always"] == ["chief-investment-officer", "risk-manager"] and plan["quants"] == []


def test_friday_is_the_full_committee():
    t = agenda.score({}, _bets([]), agenda.read_history(), pd.Timestamp("2026-12-18"))
    plan = agenda.select(t, pd.Timestamp("2026-12-18"))
    assert set(plan["analysts"]) == set(agenda.ANALYSTS)
    assert plan["strategy_review"] and plan["quants"] == list(agenda.WEEKLY)


def test_todays_earlier_refresh_does_not_count_as_a_seat(tmp_path):
    today = pd.Timestamp("2026-12-15")
    hist = pd.DataFrame({"date": ["2026-12-15"], "agent": ["europe-analyst"]})
    t = agenda.score({}, _bets([]), hist, today).set_index("agent")
    assert t.loc["europe-analyst", "idle_days"] == 14


def test_write_keeps_one_line_set_per_day(tmp_path):
    t = agenda.score(
        {"europe-analyst": ["x"]},
        _bets([]),
        agenda.read_history(tmp_path / "h.csv"),
        pd.Timestamp("2026-12-15"),
    )
    plan = agenda.select(t, pd.Timestamp("2026-12-15"))
    for _ in range(2):
        agenda.write(plan, t, tmp_path / "a.md", tmp_path / "a.json", tmp_path / "h.csv")
    h = agenda.read_history(tmp_path / "h.csv")
    assert len(h) == len(plan["analysts"])
    assert "Dossier de chaque analyste" in (tmp_path / "a.md").read_text(encoding="utf-8")


def test_a_strategy_desk_sits_every_evening():
    today = pd.Timestamp("2026-12-15")
    watch = {a: ["x"] * 4 for a in agenda.ANALYSTS[:6]}
    t = agenda.score(watch, _bets([]), agenda.read_history(), today)
    plan = agenda.select(t, today)
    assert set(plan["analysts"]) & set(agenda.STRATEGY)
    assert len(plan["analysts"]) == agenda.SEATS
