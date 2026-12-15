"""Naive probability, edge and the three voices of every desk proposal of the last 30 days, computed
without AI right after the desk meetings (docs/dashboard/proposals_check.csv). The meeting and the
committee read this table instead of recomputing the numbers (token budget, owner decision 2026-12-15).

    MACRO_MODE=live python scripts/check_proposals.py
"""

from __future__ import annotations

import pandas as pd

import _bootstrap  # noqa: F401
from macro.data import store
from process_controls import PROPOSALS_CHECK, proposals_check


def get(k: str) -> pd.Series | None:
    try:
        s = store().read(k)
    except Exception:  # noqa: BLE001 - a missing series leaves the proposal without a baseline
        return None
    return None if s is None or s.dropna().empty else s.dropna()


def main() -> int:
    r = proposals_check(pd.Timestamp.today().normalize(), get)
    if r is None:
        print("no proposals in the last 30 days")
        return 0
    show = r[["date", "agent", "ticker", "direction", "threshold", "probability", "naive", "edge", "voices"]]
    print(show.to_string(index=False))
    print(
        f"-> {PROPOSALS_CHECK.relative_to(PROPOSALS_CHECK.parents[2])} ; {int(r['low_edge'].sum())} within 5 points of the naive forecast, "
        f"{int((r['voices'] < 3).sum())} without the three voices"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
