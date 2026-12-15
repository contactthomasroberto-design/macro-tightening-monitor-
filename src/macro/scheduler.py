"""Relay scheduler for the repository's workflows.

GitHub stopped firing this repository's `schedule:` triggers on 2026-11-25 (manual dispatches still
run), so the pulse, the daily refresh and the quant lab went silent. scripts/scheduler.py runs inside
.github/workflows/scheduler.yml, walks the clock minute by minute for a few hours, dispatches each
workflow at its usual slot unless a run of it already started around that slot (so nothing doubles
if GitHub's own schedule comes back), then relaunches itself.

The slots mirror the cron lines of the workflows themselves (UTC). Keep both in step.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class Slot:
    workflow: str
    minutes: tuple[int, ...]
    hours: tuple[int, ...] | None = None  # None: every hour
    weekdays: tuple[int, ...] | None = None  # Monday = 0; None: every day


SLOTS: tuple[Slot, ...] = (
    Slot("portfolio-monitor.yml", (7, 37)),
    # refresh.yml: 07:17, 10:47, 14:17, 16:47, 21:37 on weekdays
    Slot("refresh.yml", (17,), (7, 14), (0, 1, 2, 3, 4)),
    Slot("refresh.yml", (47,), (10, 16), (0, 1, 2, 3, 4)),
    Slot("refresh.yml", (37,), (21,), (0, 1, 2, 3, 4)),
    # quant-lab.yml: 06:13 on Wednesday and Saturday
    Slot("quant-lab.yml", (13,), (6,), (2, 5)),
)


def due(minute: datetime, slots: tuple[Slot, ...] = SLOTS) -> list[str]:
    """Workflows whose slot falls on this UTC minute (seconds ignored), without duplicates."""
    out: list[str] = []
    for s in slots:
        if minute.minute not in s.minutes:
            continue
        if s.hours is not None and minute.hour not in s.hours:
            continue
        if s.weekdays is not None and minute.weekday() not in s.weekdays:
            continue
        if s.workflow not in out:
            out.append(s.workflow)
    return out


def minutes_between(start: datetime, end: datetime) -> list[datetime]:
    """Whole UTC minutes in (start, end], so a late tick still catches the slots it slept through."""
    m = start.replace(second=0, microsecond=0) + timedelta(minutes=1)
    out = []
    while m <= end:
        out.append(m)
        m += timedelta(minutes=1)
    return out


def already_ran(run_starts: list[datetime], slot: datetime, window_min: int = 20) -> bool:
    """True when a run of the workflow was created within `window_min` minutes of the slot, before or
    after it: GitHub's own schedule fired (often late) or an earlier tick dispatched it."""
    lo, hi = slot - timedelta(minutes=window_min), slot + timedelta(minutes=window_min)
    return any(lo <= t <= hi for t in run_starts)
