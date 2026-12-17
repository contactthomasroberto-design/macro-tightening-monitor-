"""Rule-based model learning (owner decision, 17/12/2026; research log H65).

The committee may change the model, but only through a written rule, never on an impression:

1. A proposal is filed in config/model_proposals.yaml: a hypothesis and a change limited to the keys in
   ALLOWED (family confidences, view scale, trend horizons, covariance half-life, turnover aversion,
   strategy floors). The committee cannot touch its own weight, the house and news gates, the risk
   limits, the universe, the benchmark or the owner's semiconductor sleeve.
2. It must be registered at least `min_registered_days` before it is tested (no test-then-register).
3. It is tested once, inside the quarterly window, by the quant lab (scripts/model_governance.py, GitHub
   Actions, no AI): walk-forward backtest of the current model and of the candidate on the universe
   without the owner's 2026 picks, same weeks, same costs. It passes only if every criterion holds
   (`passes`): Sharpe gain over the whole sample, no loss in either half nor since 2019, drawdown no
   more than one point worse.
4. At most one change per window: the passing proposal with the largest Sharpe gain is adopted and takes
   effect on the first day of the next month (archive rule: a version changes between monthly windows),
   which leaves the owner at least a week to veto it (`veto: true`).
5. An adopted change applies through `apply` in portfolio.load_config and names the portfolio version
   ("0.4.2+P001"); the changelog row is written when it is adopted.
"""

from __future__ import annotations

import copy
from pathlib import Path
from statistics import NormalDist

import numpy as np
import pandas as pd
import yaml

from macro.config import ROOT

PATH = ROOT / "config" / "model_proposals.yaml"

# key -> (low, high) bounds; None for a list value checked by its own rule
ALLOWED: dict[str, tuple[float, float] | None] = {
    **{f"model.confidence.{f}": (0.0, 0.6) for f in ("trend", "macro", "regime", "value", "carry", "micro")},
    "model.view_scale": (0.10, 0.50),
    "model.turnover_aversion": (1.0, 10.0),
    "model.cov_halflife_weeks": (13.0, 520.0),
    "model.trend_horizons": None,
    "strategies.floors.TREND": (0.0, 0.15),
    "strategies.floors.CRISIS": (0.0, 0.10),
}

DEFAULTS = {
    "window_months": [3, 6, 9, 12],
    "window_from_day": 15,
    "min_registered_days": 14,
    "max_tests_per_window": 3,
    "min_sharpe_gain": 0.05,
    "max_drawdown_worse": 0.01,
    "split": "2016-01-01",
    "recent": "2019-01-01",
    "alpha": 0.05,
}


def load(path: Path = PATH) -> dict:
    if not Path(path).exists():
        return {"rules": dict(DEFAULTS), "proposals": []}
    with open(path, encoding="utf-8") as fh:
        d = yaml.safe_load(fh) or {}
    d["rules"] = DEFAULTS | (d.get("rules") or {})
    d["proposals"] = d.get("proposals") or []
    return d


def save(d: dict, path: Path = PATH) -> None:
    head = Path(path).read_text(encoding="utf-8").split("\nrules:")[0] if Path(path).exists() else ""
    body = yaml.safe_dump(
        {"rules": d["rules"], "proposals": d["proposals"]}, allow_unicode=True, sort_keys=False
    )
    Path(path).write_text((head + "\n" if head else "") + body, encoding="utf-8")


def validate(change: dict) -> list[str]:
    """Problems with a proposed change; empty when every key is allowed and within bounds."""
    errs = []
    if not change:
        return ["aucun changement"]
    for k, v in change.items():
        if k not in ALLOWED:
            errs.append(f"{k} : clé non autorisée")
            continue
        b = ALLOWED[k]
        if b is None:
            ok = (
                isinstance(v, list)
                and 1 <= len(v) <= 4
                and all(isinstance(x, int) and 4 <= x <= 104 for x in v)
            )
            if not ok:
                errs.append(f"{k} : 1 à 4 horizons entiers entre 4 et 104 semaines")
        elif not isinstance(v, (int, float)) or not b[0] <= float(v) <= b[1]:
            errs.append(f"{k} : hors des bornes {b[0]}-{b[1]}")
    return errs


def apply_change(cfg: dict, change: dict) -> dict:
    out = copy.deepcopy(cfg)
    for k, v in change.items():
        node = out
        parts = k.split(".")
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = v
    return out


def in_force(d: dict, today) -> list[dict]:
    """Adopted, not vetoed, effective on or before today, in adoption order."""
    t = pd.Timestamp(today).normalize()
    return [
        p
        for p in d["proposals"]
        if p.get("status") == "adopted" and not p.get("veto") and pd.Timestamp(p["effective"]) <= t
    ]


def apply(cfg: dict, today=None, path: Path = PATH) -> dict:
    """The owner's configuration with every change in force applied, oldest first."""
    today = pd.Timestamp.now(tz="UTC").tz_localize(None) if today is None else today
    for p in in_force(load(path), today):
        cfg = apply_change(cfg, p["change"])
    return cfg


def version(base: str, today=None, path: Path = PATH) -> str:
    today = pd.Timestamp.now(tz="UTC").tz_localize(None) if today is None else today
    ids = [p["id"] for p in in_force(load(path), today)]
    return base + ("+" + "+".join(ids) if ids else "")


def in_window(today, rules: dict) -> bool:
    t = pd.Timestamp(today)
    return t.month in rules["window_months"] and t.day >= int(rules["window_from_day"])


def effective_date(today) -> pd.Timestamp:
    t = pd.Timestamp(today)
    return (t + pd.offsets.MonthBegin(1)).normalize()


def diff_t(cur_ret: pd.Series, cand_ret: pd.Series, block: int = 13) -> float:
    """t-statistic of the mean weekly return difference (candidate − current), on non-overlapping
    13-week block means so that autocorrelation does not inflate it."""
    d = (cand_ret - cur_ret).dropna()
    n = len(d) // block
    if n < 8:
        return float("nan")
    b = d.iloc[-n * block :].to_numpy().reshape(n, block).mean(axis=1)
    sd = b.std(ddof=1)
    return float(b.mean() / (sd / np.sqrt(n))) if sd > 0 else float("nan")


def required_t(n_trials: int, alpha: float = 0.05) -> float:
    """One-sided threshold with a Bonferroni correction for every proposal ever tested: each new
    test on the same history makes the next adoption harder (Harvey & Liu)."""
    return float(NormalDist().inv_cdf(1 - alpha / max(1, n_trials)))


def trials(d: dict) -> int:
    return sum(1 for p in d["proposals"] if p.get("tested"))


def passes(
    cur: dict, cand: dict, rules: dict, t: float | None = None, n_trials: int = 1
) -> tuple[bool, list[str]]:
    """Every criterion, with the reason of each failure. `cur` and `cand` hold Sharpe (whole sample,
    first half, second half, since 2019) and max drawdown (negative); `t` is `diff_t` of the weekly
    returns and must clear `required_t(n_trials)`."""
    why = []
    if t is not None:
        need = required_t(n_trials, float(rules.get("alpha", 0.05)))
        if not t >= need:
            why.append(f"différence non significative (t {t:.2f} < {need:.2f} pour {n_trials} essai(s))")
    gain = cand["Sharpe"] - cur["Sharpe"]
    if gain < rules["min_sharpe_gain"]:
        why.append(f"gain de Sharpe {gain:+.3f} < {rules['min_sharpe_gain']}")
    for k in ("Sharpe 1re moitié", "Sharpe 2e moitié", "Sharpe récent"):
        if cand[k] < cur[k]:
            why.append(f"{k} en baisse ({cand[k] - cur[k]:+.3f})")
    if cand["max drawdown"] < cur["max drawdown"] - rules["max_drawdown_worse"]:
        why.append(f"perte maximale pire de {cur['max drawdown'] - cand['max drawdown']:.1%}")
    return not why, why


def due(d: dict, today) -> list[dict]:
    """Pending proposals that may be tested today: inside the window, registered long enough ago,
    valid, within the per-window test budget (oldest first)."""
    r = d["rules"]
    if not in_window(today, r):
        return []
    t = pd.Timestamp(today)
    window = f"{t:%Y-%m}"
    used = sum(1 for p in d["proposals"] if p.get("window") == window and p.get("status") != "pending")
    out = []
    for p in sorted(d["proposals"], key=lambda p: str(p.get("registered"))):
        if p.get("status", "pending") != "pending":
            continue
        if (t - pd.Timestamp(p["registered"])).days < int(r["min_registered_days"]):
            continue
        out.append(p)
    return out[: max(0, int(r["max_tests_per_window"]) - used)]


def adopt(d: dict, today) -> dict | None:
    """The passing proposal of this window with the largest Sharpe gain, if no change was adopted in
    this window yet. Marks it adopted with its effective date."""
    window = f"{pd.Timestamp(today):%Y-%m}"
    if any(p.get("status") == "adopted" and p.get("window") == window for p in d["proposals"]):
        return None
    ok = [p for p in d["proposals"] if p.get("status") == "passed" and p.get("window") == window]
    if not ok:
        return None
    best = max(ok, key=lambda p: p["result"]["gain"])
    for p in ok:
        if p is not best:  # one change per window: the others go back to the queue for the next window
            p["status"] = "pending"
            p["note"] = f"réussie en {window}, reportée (un seul changement par fenêtre)"
            p.pop("window", None)
    best["status"] = "adopted"
    best["effective"] = f"{effective_date(today):%Y-%m-%d}"
    best.setdefault("veto", False)
    return best
