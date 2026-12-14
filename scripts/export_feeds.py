"""Write the site's recent news and research feeds (docs/dashboard/news_recent.csv, research_recent.csv).

python scripts/export_feeds.py

Light on purpose: it only reads the archives, so the 30-minute pulse (portfolio-monitor.yml) can
refresh the site's feeds without running the model."""

from __future__ import annotations

import _bootstrap  # noqa: F401
from macro import site_panels as sp
from macro.config import ROOT

if __name__ == "__main__":
    out = ROOT / "docs" / "dashboard"
    out.mkdir(parents=True, exist_ok=True)
    sp.recent_feeds(out, ROOT / "archive")
    print("feeds written to", out)
