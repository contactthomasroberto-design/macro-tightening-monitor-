"""Fetch the extra free sources of the macro bulletin (macro.extra_sources) into archive/extra/.

Each source is fetched on its own: one failure keeps that source's previous file and does not stop
the others. Run by the refresh workflow before scripts/macro_briefing.py. No AI, no paid data.
"""

from __future__ import annotations

import pandas as pd

import _bootstrap  # noqa: F401
from macro import extra_sources as xs

OUT = _bootstrap.ROOT / "archive" / "extra"


def _save(name: str, obj: pd.Series | pd.DataFrame) -> None:
    if obj is None or len(obj) == 0:
        raise ValueError("empty")
    df = obj.rename("value").to_frame() if isinstance(obj, pd.Series) else obj
    df.to_csv(OUT / f"{name}.csv", index=isinstance(obj, pd.Series) or name == "oecd_cli", index_label="date")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    today = pd.Timestamp.today().normalize()
    since3 = (today - pd.DateOffset(years=4)).date().isoformat()
    jobs = {
        "snb_policy": xs.fetch_snb,
        "boe_bank_rate": xs.fetch_boe,
        "oecd_cli": xs.fetch_oecd,
        "auctions": lambda: xs.fetch_auctions((today - pd.DateOffset(years=2)).date().isoformat()),
        "cftc_commodities": lambda: xs.fetch_cftc_disagg(since3),
        "release_calendar": lambda: xs.fetch_release_calendar(today),
        **{f"eia_{k}": (lambda k=k: xs.fetch_eia(k)) for k in xs.EIA},
    }
    ok, failed = [], []
    for name, fn in jobs.items():
        try:
            _save(name, fn())
            ok.append(name)
        except Exception as exc:  # noqa: BLE001 - keep the previous file, report and go on
            failed.append(f"{name} ({type(exc).__name__}: {str(exc)[:80]})")
    print(f"extra feeds: {len(ok)} ok, {len(failed)} kept from the previous run: {'; '.join(failed) or '-'}")


if __name__ == "__main__":
    main()
