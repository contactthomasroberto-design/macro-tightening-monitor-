from datetime import UTC, datetime, timedelta

from macro.scheduler import already_ran, due, minutes_between


def _t(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=UTC)


def test_due_slots():
    # Tuesday 2026-12-15
    assert due(_t("2026-12-15 03:07")) == ["portfolio-monitor.yml"]
    assert due(_t("2026-12-15 03:08")) == []
    assert due(_t("2026-12-15 07:17")) == ["refresh.yml"]
    assert due(_t("2026-12-15 10:47")) == ["refresh.yml"]
    assert due(_t("2026-12-15 21:37")) == ["portfolio-monitor.yml", "refresh.yml"]
    assert due(_t("2026-12-15 06:13")) == []  # quant lab is Wednesday and Saturday
    assert due(_t("2026-12-16 06:13")) == ["quant-lab.yml"]
    assert due(_t("2026-12-19 07:17")) == []  # Saturday: no refresh


def test_minutes_between_catches_slept_minutes():
    ms = minutes_between(_t("2026-12-15 10:45:30"), _t("2026-12-15 10:48:05"))
    assert [m.minute for m in ms] == [46, 47, 48]
    assert minutes_between(_t("2026-12-15 10:45:30"), _t("2026-12-15 10:45:59")) == []


def test_already_ran_dedupes_late_schedule_and_previous_dispatch():
    slot = _t("2026-12-15 14:17")
    assert already_ran([slot + timedelta(minutes=12)], slot)
    assert already_ran([slot - timedelta(minutes=3)], slot)
    assert not already_ran([slot - timedelta(minutes=30)], slot)
    assert not already_ran([], slot)
