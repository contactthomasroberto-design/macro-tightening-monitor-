"""Quarterly model governance (H65): test the committee's proposals and adopt at most one per window.

MACRO_MODE=live python scripts/model_governance.py   # config/model_proposals.yaml,
                                                     # docs/research/quant/governance.md

Runs in the quant lab (GitHub Actions, no AI). Outside the quarterly window it only writes the status
page. Inside it, each due proposal is backtested walk-forward against the current model on the universe
without the owner's 2026 picks, then the best passing one is adopted (effective next month, owner veto
possible until then) and its changelog row is written.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import _bootstrap  # noqa: F401
from macro import model_governance as gov
from macro import pipeline
from macro import portfolio as pf
from macro.config import ROOT
from macro.versions import PORTFOLIO_BASE

PAGE = ROOT / "docs" / "research" / "quant" / "governance.md"
CHANGELOG = ROOT / "docs" / "MODEL_CHANGELOG.md"
LOG = ROOT / "docs" / "research_log.md"


def stats(ret: pd.Series, cash: pd.Series, rules: dict) -> dict:
    def sh(x: pd.Series) -> float:
        return float(pf.metrics(x, cash.reindex(x.index))["Sharpe"]) if len(x) > 52 else np.nan

    return {
        "Sharpe": sh(ret),
        "Sharpe 1re moitié": sh(ret.loc[: rules["split"]]),
        "Sharpe 2e moitié": sh(ret.loc[rules["split"] :]),
        "Sharpe récent": sh(ret.loc[rules["recent"] :]),
        "max drawdown": float(pf.metrics(ret, cash)["max drawdown"]),
    }


def page(d: dict, today) -> str:
    r = d["rules"]
    lines = [
        "# Gouvernance du modèle : propositions du comité (H65)",
        "",
        f"Mis à jour le {today:%d/%m/%Y}. Fenêtres : à partir du {r['window_from_day']} des mois "
        f"{', '.join(map(str, r['window_months']))} ; un changement au plus par fenêtre, effectif le 1er du mois "
        "suivant ; le propriétaire peut opposer son veto (`veto: true`) jusque-là.",
        "",
        f"Critères (univers sans la sélection du gérant) : gain de Sharpe ≥ {r['min_sharpe_gain']}, pas de baisse "
        f"avant ni après {r['split'][:4]}, ni depuis {r['recent'][:4]}, perte maximale pas plus de "
        f"{r['max_drawdown_worse']:.0%} pire, et différence de rendement significative (t sur blocs de 13 semaines, "
        f"seuil à {r['alpha']:.0%} corrigé de Bonferroni par le nombre total d'essais : {gov.trials(d)} à ce jour). Inscription au moins {r['min_registered_days']} jours avant le test, "
        f"{r['max_tests_per_window']} tests au plus par fenêtre.",
        "",
        f"Version en vigueur : **{gov.version(PORTFOLIO_BASE, today)}**",
        "",
        "| Id | Inscrite | Auteur | Changement | Statut | Résultat |",
        "|---|---|---|---|---|---|",
    ]
    for p in d["proposals"]:
        res = p.get("result") or {}
        txt = f"gain {res['gain']:+.3f}" if "gain" in res else ""
        if res.get("why"):
            txt += " ; " + " ; ".join(res["why"])
        if p.get("effective"):
            txt += f" ; effectif le {p['effective']}" + (" (veto)" if p.get("veto") else "")
        ch = ", ".join(f"{k} = {v}" for k, v in (p.get("change") or {}).items())
        lines.append(
            f"| {p['id']} | {p.get('registered')} | {p.get('author', '')} | {ch} | {p.get('status')} | {txt} |"
        )
    if not d["proposals"]:
        lines.append("| — | | | | aucune proposition | |")
    return "\n".join(lines) + "\n"


def record(p: dict, today) -> None:
    v = f"{PORTFOLIO_BASE}+{p['id']}"
    ch = ", ".join(f"`{k}` = {v_}" for k, v_ in p["change"].items())
    res = p["result"]
    row = (
        f"| {pd.Timestamp(p['effective']):%Y-%m} | portfolio | {v} | Committee change {p['id']} adopted by rule "
        f"(H65): {ch}. {p.get('hypothesis', '')} | Sharpe gain {res['gain']:+.3f} on the universe without the "
        f"owner's picks, no loss in either half nor since 2019 | owner veto possible until {p['effective']} |\n"
    )
    with open(CHANGELOG, "a", encoding="utf-8") as fh:
        fh.write(row)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(
            f"| {today:%Y-%m-%d} | portfolio | **{p['id']} adopted by the governance rule (H65)**: {ch}; "
            f"effective {p['effective']} (version {v}). | 1 | passed | Owner veto possible until then. |\n"
        )


def main() -> int:
    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
    d = gov.load()
    window = f"{today:%Y-%m}"
    todo = gov.due(d, today)
    for p in d["proposals"]:
        if p.get("status", "pending") == "pending" and (errs := gov.validate(p.get("change") or {})):
            p.update(status="rejected", window=window, result={"why": errs})
    todo = [p for p in todo if p.get("status") == "pending"]
    if todo:
        cfg, _px, inp = pipeline.portfolio_inputs()
        cash = inp.r["BIL"]
        clean = pf.survivorship_free(cfg)
        cur_ret = pf.backtest(inp, clean)["returns"]
        cur = stats(cur_ret, cash, d["rules"])
        for p in todo:
            cand_ret = pf.backtest(inp, gov.apply_change(clean, p["change"]))["returns"]
            cand = stats(cand_ret, cash, d["rules"])
            p["tested"] = f"{today:%Y-%m-%d}"  # counted as a trial before its own verdict
            t = gov.diff_t(cur_ret, cand_ret)
            ok, why = gov.passes(cur, cand, d["rules"], t, gov.trials(d))
            p.update(
                status="passed" if ok else "failed",
                window=window,
                tested=f"{today:%Y-%m-%d}",
                result={
                    "gain": round(cand["Sharpe"] - cur["Sharpe"], 4),
                    "t": round(t, 2),
                    "trials": gov.trials(d),
                    "current": {k: round(v, 4) for k, v in cur.items()},
                    "candidate": {k: round(v, 4) for k, v in cand.items()},
                    "why": why,
                },
            )
    if gov.in_window(today, d["rules"]) and (best := gov.adopt(d, today)):
        record(best, today)
    gov.save(d)
    PAGE.parent.mkdir(parents=True, exist_ok=True)
    PAGE.write_text(page(d, today), encoding="utf-8")
    print(f"governance: {len(todo)} tested, version {gov.version(PORTFOLIO_BASE, today)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
