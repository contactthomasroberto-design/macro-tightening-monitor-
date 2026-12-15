"""Model lab: candidate changes to the model itself, on real data (GitHub Actions, no AI tokens).

MACRO_MODE=live python scripts/model_lab.py   # docs/research/quant/models.md, archive/quant_lab/models.json,
                                              # archive/quant_lab/family_scorecard.csv

1. Family scorecard: the weekly information coefficient (rank correlation between a family's scores
   and the next week's returns) of each backtestable family, over 13 weeks, 52 weeks and the whole
   history, with its t-statistic. It says which analysts' signals have earned their weight.
2. H60: confidence of each family calibrated on its own trailing IC, against the hand-set confidences.
3. H61: floors for the in-house strategy sleeves (TREND 10 %, CRISIS 5 %), held outside Black-Litterman.
4. H62: reduced models (trend only, trend + macro, equal risk contribution) against the full model.

Verdicts follow the thresholds pre-registered in docs/research_log.md (H60-H62) before the first run.
A confirmed hypothesis changes nothing by itself: the owner decides, and the change ships as a new
model version."""

from __future__ import annotations

import copy
import json

import numpy as np
import pandas as pd

import _bootstrap  # noqa: F401
from macro import pipeline
from macro import portfolio as pf
from macro import regime_stress as rs
from macro.config import ROOT

OUT = ROOT / "docs" / "research" / "quant" / "models.md"
JSON = ROOT / "archive" / "quant_lab" / "models.json"
SCORECARD = ROOT / "archive" / "quant_lab" / "family_scorecard.csv"
BY_CLASS = ROOT / "archive" / "quant_lab" / "family_by_class.csv"
ABLATION = ROOT / "archive" / "quant_lab" / "family_ablation.csv"
STRATEGIES = ROOT / "archive" / "quant_lab" / "strategies.json"
FLOORS = {"TREND": 0.10, "CRISIS": 0.05}
RECENT = "2019-01-01"


def md(df: pd.DataFrame) -> str:
    d = df.reset_index()
    rows = [[f"{v:.3f}" if isinstance(v, float) else str(v) for v in r] for r in d.itertuples(index=False)]
    return "\n".join(
        ["| " + " | ".join(map(str, d.columns)) + " |", "|" + "---|" * len(d.columns)]
        + ["| " + " | ".join(r) + " |" for r in rows]
    )


def _t(x: pd.Series) -> float:
    x = x.dropna()
    if len(x) < 8 or x.std() == 0:
        return np.nan
    return float(x.mean() / (x.std() / np.sqrt(len(x))))


def scorecard(ic: pd.DataFrame) -> pd.DataFrame:
    """One row per family: mean IC over 13 weeks, 52 weeks and the whole history, t-statistics,
    the share of weeks with a positive IC and the number of weeks measured."""
    rows = {}
    for fam in ic:
        x = ic[fam].dropna()
        if x.empty:
            continue
        rows[fam] = {
            "IC 13w": float(x.iloc[-13:].mean()),
            "IC 52w": float(x.iloc[-52:].mean()),
            "t 52w": _t(x.iloc[-52:]),
            "IC full": float(x.mean()),
            "t full": _t(x),
            "hit rate": float((x > 0).mean()),
            "weeks": int(len(x)),
            "from": f"{x.index[0]:%Y-%m}",
        }
    return pd.DataFrame(rows).T


def summary(ret: pd.Series, cash: pd.Series, bench: pd.Series) -> dict:
    m = pf.metrics(ret, cash, bench)
    rec = ret.loc[RECENT:]
    return {
        "annual return": m["annual return"],
        "volatility": m["volatility"],
        "Sharpe": m["Sharpe"],
        f"Sharpe since {RECENT[:4]}": pf.metrics(rec, cash)["Sharpe"] if len(rec) > 52 else np.nan,
        "max drawdown": m["max drawdown"],
        "2022": float((1 + ret.loc["2022"]).prod() - 1) if len(ret.loc["2022"]) else np.nan,
    }


def main() -> int:
    day = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    cfg, _px, inp = pipeline.portfolio_inputs()
    r = inp.r
    bench = pf.benchmark_returns(r, cfg)
    cash = r["BIL"]
    assets = [a for a in cfg["universe"] if a in r.columns]
    start = pd.Timestamp(cfg["backtest"]["start"])

    # 1. family scorecard, from the backtest's start to the last week
    t_last = r.index[-1]
    n_weeks = int((r.index > start).sum())
    ic = pf.family_ic_history(inp, t_last, assets, cfg, weeks=n_weeks)
    card = scorecard(ic)
    base_conf = cfg["model"]["confidence"]
    ic_conf = pf.ic_confidence(ic, base_conf, cfg["model"].get("ic_confidence"))
    card["confidence (set)"] = [float(base_conf.get(f, np.nan)) for f in card.index]
    card["confidence (IC rule)"] = [float(ic_conf.get(f, np.nan)) for f in card.index]

    # 1b. the same IC inside each asset class (sleeve): a family can work on one class and not another
    weeks_idx = r.index[r.index <= t_last]
    pairs = list(zip(weeks_idx[-n_weeks - 1 : -1], weeks_idx[-n_weeks:], strict=False))
    scores = {s_: pf._views_cached(inp, s_, assets, cfg) for s_, _ in pairs}
    fwd = {s_: r.loc[n_, assets] for s_, n_ in pairs}
    sleeves = {a: cfg["universe"][a].get("sleeve", "") for a in assets}
    by_class = rs.ic_group_table(
        rs.ic_by_group(
            {k: {f: v[f] for f in pf.IC_FAMILIES if f in v} for k, v in scores.items()}, fwd, sleeves
        )
    )
    BY_CLASS.parent.mkdir(parents=True, exist_ok=True)
    by_class.round(4).to_csv(BY_CLASS, index=False)

    # 2-4. the full model and the candidates, walk-forward, same costs
    runs: dict[str, pd.Series] = {"Modèle actuel": pf.backtest(inp, cfg)["returns"]}
    c60 = copy.deepcopy(cfg)
    c60["model"]["confidence_mode"] = "ic"
    runs["H60 confiance par IC"] = pf.backtest(inp, c60)["returns"]
    c61 = copy.deepcopy(cfg)
    c61.setdefault("strategies", {})["floors"] = dict(FLOORS)
    runs["H61 planchers TREND/CRISIS"] = pf.backtest(inp, c61)["returns"]
    runs["H62 tendance seule"] = pf.backtest(inp, cfg, families=("trend",))["returns"]
    runs["H62 tendance + macro"] = pf.backtest(inp, cfg, families=("trend", "macro"))["returns"]
    runs["H62 parité de risque (ERC)"] = pf.backtest_rule(inp, cfg, pf.equal_risk_contribution)
    # the same models without the owner's 2026 picks (H39): the honest comparison, shown first on the site
    clean = pf.survivorship_free(cfg)
    runs["Sans sélection : modèle complet"] = pf.backtest(inp, clean)["returns"]
    runs["Sans sélection : tendance seule"] = pf.backtest(inp, clean, families=("trend",))["returns"]
    runs["Sans sélection : tendance + macro"] = pf.backtest(inp, clean, families=("trend", "macro"))[
        "returns"
    ]
    # H63: leave one family out, on the universe without the owner's picks
    conf = cfg["model"]["confidence"]
    used = [f for f in pf.FAMILIES if float(conf.get(f, 0.0)) > 0]
    for fam in [f for f in pf.IC_FAMILIES if f in used]:
        runs[f"H63 sans {fam}"] = pf.backtest(inp, clean, families=tuple(f for f in pf.FAMILIES if f != fam))[
            "returns"
        ]
    common = runs["Modèle actuel"].index
    for k in runs:
        common = common.intersection(runs[k].index)
    table = pd.DataFrame({k: summary(v.reindex(common), cash, bench) for k, v in runs.items()})
    table["60/40"] = summary(bench.reindex(common).dropna(), cash, bench)

    def g(col: str, row: str) -> float:
        return float(table.loc[row, col])

    full, rec = "Sharpe", f"Sharpe since {RECENT[:4]}"
    base = "Modèle actuel"
    h60 = (
        g("H60 confiance par IC", full) >= g(base, full) - 0.02
        and g("H60 confiance par IC", rec) > g(base, rec)
        and g("H60 confiance par IC", "max drawdown") >= g(base, "max drawdown") - 0.01
    )
    prior = json.loads(STRATEGIES.read_text()) if STRATEGIES.exists() else {}
    h61_cond = bool(prior.get("H57")) or bool(prior.get("H58"))
    k61 = "H61 planchers TREND/CRISIS"
    h61_num = (
        g(k61, "max drawdown") - g(base, "max drawdown") >= 0.01
        and g(k61, "2022") > g(base, "2022")
        and g(k61, full) >= g(base, full) - 0.03
    )
    h61 = h61_cond and h61_num
    reduced = [c for c in table.columns if c.startswith("H62")]
    winners = [c for c in reduced if g(c, full) >= g(base, full) - 0.03 and g(c, rec) >= g(base, rec)]
    h62 = bool(winners)
    loo = [c for c in table.columns if c.startswith("H63 sans ")]
    b63 = "Sans sélection : modèle complet"
    cut = [c[len("H63 sans ") :] for c in loo if g(c, full) >= g(b63, full) and g(c, rec) >= g(b63, rec)]
    ablation = pd.DataFrame(
        {
            "family": [c[len("H63 sans ") :] for c in loo],
            "d_sharpe": [g(c, full) - g(b63, full) for c in loo],
            "d_sharpe_recent": [g(c, rec) - g(b63, rec) for c in loo],
            "d_max_drawdown": [g(c, "max drawdown") - g(b63, "max drawdown") for c in loo],
            "d_2022": [g(c, "2022") - g(b63, "2022") for c in loo],
        }
    )
    ablation["verdict"] = ["à couper" if f in cut else "garde sa place" for f in ablation["family"]]
    ablation.insert(0, "date", day)
    ablation.round(4).to_csv(ABLATION, index=False)
    budget = int(cfg["model"].get("max_families", 0) or 0)

    def v(ok: bool) -> str:
        return "**confirmée**" if ok else "**rejetée**"

    sc = card.copy()
    sc.index.name = "famille"
    L = [
        f"# Laboratoire du modèle — {day}",
        "",
        "*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 "
        "pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track "
        "record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle "
        "version du modèle est publiée.*",
        "",
        "## Verdicts",
        "",
        f"- **H60** (confiance calibrée sur l'IC de chaque famille) : {v(h60)} — Sharpe {g('H60 confiance par IC', full):.2f} "
        f"contre {g(base, full):.2f} ; depuis {RECENT[:4]} {g('H60 confiance par IC', rec):.2f} contre {g(base, rec):.2f} ; "
        f"drawdown maximal {100 * g('H60 confiance par IC', 'max drawdown'):.1f} % contre {100 * g(base, 'max drawdown'):.1f} %.",
        f"- **H61** (planchers TREND {100 * FLOORS['TREND']:.0f} % et CRISIS {100 * FLOORS['CRISIS']:.0f} %) : {v(h61)} — "
        f"drawdown maximal {100 * (g(k61, 'max drawdown') - g(base, 'max drawdown')):+.1f} pt, 2022 "
        f"{100 * g(k61, '2022'):+.1f} % contre {100 * g(base, '2022'):+.1f} %, Sharpe {g(k61, full) - g(base, full):+.3f}"
        + (
            ""
            if h61_cond
            else " ; condition non remplie : ni H57 ni H58 confirmée au dernier laboratoire des stratégies"
        )
        + ".",
        f"- **H62** (un modèle plus simple fait aussi bien) : {v(h62)}"
        + (f" — {', '.join(winners)}" if winners else " — aucun modèle réduit n'atteint les deux seuils")
        + ".",
        f"- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis {RECENT[:4]} "
        "n'a pas sa place) : "
        + (f"à couper : {', '.join(cut)}" if cut else "toutes les familles testées gardent leur place")
        + f". Budget de complexité : {len(used)} familles actives pour un maximum de {budget or 'n.d.'}. "
        "Mesuré sans la sélection 2026 du propriétaire.",
        f"- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe {g(b63, full):.2f} "
        f"contre {g(base, full):.2f} avec la sélection et {g('60/40', full):.2f} pour le 60/40 ; depuis {RECENT[:4]} "
        f"{g(b63, rec):.2f} contre {g(base, rec):.2f} et {g('60/40', rec):.2f}. C'est la comparaison honnête : "
        "un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.",
        "",
        "## 1. Bulletin des familles de signaux",
        "",
        "IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, "
        "sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. "
        "« confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.",
        "",
        md(sc),
        "",
        "### Par classe d'actifs",
        "",
        "Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut "
        "fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les "
        "confiances du modèle ne changent pas.",
        "",
        md(by_class.set_index(["family", "group"]))
        if not by_class.empty
        else "Pas assez d'instruments par poche.",
        "",
        "## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)",
        "",
        md(table),
        "",
        "## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)",
        "",
        "Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille "
        "« à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.",
        "",
        md(ablation.drop(columns=["date"]).set_index("family"))
        if not ablation.empty
        else "Aucune famille testée.",
        "",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(L), encoding="utf-8")
    SCORECARD.parent.mkdir(parents=True, exist_ok=True)
    out_card = card.copy()
    out_card.insert(0, "date", day)
    out_card.index.name = "family"
    out_card.round(4).to_csv(SCORECARD)
    JSON.write_text(
        json.dumps(
            {
                "date": day,
                "H60": h60,
                "H61": h61,
                "H61_condition": h61_cond,
                "H62": h62,
                "H62_winners": winners,
                "H63_cut": cut,
                "clean_model": "Sans sélection : modèle complet",
                "families_active": used,
                "families_budget": budget,
                "scorecard": card.round(4).reset_index().to_dict("records"),
                "models": table.round(4).reset_index().to_dict("records"),
                "ic_confidence_today": {k: round(float(x), 4) for k, x in ic_conf.items()},
            },
            default=str,
            indent=1,
        ),
        encoding="utf-8",
    )
    print("\n".join(L[:14]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
