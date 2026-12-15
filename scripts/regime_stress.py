"""Today's target book in each past macro regime -> docs/dashboard/regime_stress.csv (no AI).

Run by the refresh workflow after export_dashboard.py (it reads positions.csv for today's target)."""

from __future__ import annotations

import pandas as pd

import _bootstrap  # noqa: F401
from macro import portfolio as pf
from macro import regime_stress as rs
from macro.config import ROOT
from macro.data import store

DASH = ROOT / "docs" / "dashboard"


def get(sid: str) -> pd.Series | None:
    try:
        s = store().read(sid)
    except Exception:  # noqa: BLE001
        return None
    return None if s is None or s.dropna().empty else s.dropna()


def main() -> int:
    pos = pd.read_csv(DASH / "positions.csv")
    w = pos.set_index("asset")["target"].astype(float)
    cfg = pf.load_config()
    px = pf.usd_prices(get, cfg)
    monthly = px.resample("ME").last().pct_change(fill_method=None)
    monthly.index = monthly.index.to_period("M").to_timestamp()
    eq = monthly["ACWI"].fillna(0.66 * monthly["SPY"] + 0.21 * monthly["EFA"] + 0.13 * monthly["EEM"])
    bench = (cfg["benchmark"]["ACWI"] * eq + cfg["benchmark"]["AGG"] * monthly["AGG"]).dropna()
    gdp, pot, core = get("GDPC1"), get("GDPPOT"), get("PCEPILFE")
    if gdp is None or pot is None or core is None:
        print("regime stress skipped: GDP, potential GDP or core PCE missing")
        return 0
    reg = rs.monthly_regimes(gdp, pot, core)
    t = rs.regime_stress(w, monthly.iloc[1:], reg, bench)
    t["current"] = t["regime"] == reg.dropna().iloc[-1]
    t.round(6).to_csv(DASH / "regime_stress.csv", index=False)
    print(
        f"regime stress: {len(t)} regimes, current = {reg.dropna().iloc[-1]} ({reg.dropna().index[-1]:%m/%Y})"
    )
    print(t.round(4).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
