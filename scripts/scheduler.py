"""Dispatch the repository's workflows at their slots for a few hours (see src/macro/scheduler.py).

python scripts/scheduler.py --minutes 340

Needs GITHUB_TOKEN (actions: write) and GITHUB_REPOSITORY, both set by GitHub Actions. Standard
library only, so the job needs no install step.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request
from datetime import UTC, datetime, timedelta

import _bootstrap  # noqa: F401
from macro.scheduler import already_ran, due, minutes_between

API = "https://api.github.com"


def _call(method: str, path: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return json.loads(raw) if raw else {}


def _run_starts(repo: str, workflow: str) -> list[datetime]:
    runs = _call("GET", f"/repos/{repo}/actions/workflows/{workflow}/runs?per_page=20").get(
        "workflow_runs", []
    )
    return [datetime.fromisoformat(r["created_at"].replace("Z", "+00:00")) for r in runs]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=int, default=340)
    args = ap.parse_args()
    repo = os.environ["GITHUB_REPOSITORY"]
    start = datetime.now(UTC)
    # look back a few minutes so the gap between two relay runs is covered (already_ran dedupes)
    last = start - timedelta(minutes=5)
    failures = 0
    while (datetime.now(UTC) - start).total_seconds() < args.minutes * 60:
        now = datetime.now(UTC)
        for minute in minutes_between(last, now):
            for wf in due(minute):
                try:
                    if already_ran(_run_starts(repo, wf), minute):
                        print(f"{minute:%Y-%m-%d %H:%M} {wf}: already ran, skipped", flush=True)
                        continue
                    _call("POST", f"/repos/{repo}/actions/workflows/{wf}/dispatches", {"ref": "main"})
                    print(f"{minute:%Y-%m-%d %H:%M} {wf}: dispatched", flush=True)
                except Exception as exc:  # keep the relay alive; the next slot retries
                    failures += 1
                    print(f"{minute:%Y-%m-%d %H:%M} {wf}: FAILED {exc}", file=sys.stderr, flush=True)
        last = now
        time.sleep(60 - datetime.now(UTC).second + 1)
    print(f"relay done, {failures} failed dispatches", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
