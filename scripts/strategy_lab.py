"""Strategy lab: the in-house strategies and the alternative vehicles on real data (GitHub Actions, no AI tokens).

MACRO_MODE=live python scripts/strategy_lab.py      # docs/research/quant/strategies.md and archive/quant_lab/strategies.json

1. Each strategy and vehicle on its own: return, volatility, Sharpe, drawdown, correlation with the 60/40,
   and what it did in the worst tenth of the 60/40's weeks.
2. The S&P 500 sell-offs since 2007, peak to trough: what each one returned.
3. The book with the new instruments (portfolio 0.4.0) against the same model without them (0.3.2 universe).
Verdicts follow the thresholds pre-registered in docs/research_log.md (H57-H59) before the first run."""

from __future__ import annotations

import copy
import json

import numpy as np
import pandas as pd

import _bootstrap  # noqa: F401
from macro import pipeline
from macro import portfolio as pf
from macro.config import ROOT

OUT = ROOT / "docs" / "research" / "quant" / "strategies.md"
JSON = ROOT / "archive" / "quant_lab" / "strategies.json"
NEW = ("TREND", "CRISIS", "CTA", "WTMF", "QAI", "MNA", "RPAR", "BTAL", "VIXM")
SHOW = (
    "TREND",
    "CRISIS",
    "DBMF",
    "KMLM",
    "CTA",
    "WTMF",
    "TAIL",
    "VIXM",
    "BTAL",
    "QAI",
    "MNA",
    "RPAR",
    "SPY",
    "TLT",
    "GLD",
)
# S&P 500 closing peaks and troughs of the main sell-offs (public index history)
EPISODES = {
    "Crise financière 2007-09": ("2007-10-09", "2009-03-09"),
    "Dette US et zone euro 2011": ("2011-04-29", "2011-10-03"),
    "Chine et pétrole 2015-16": ("2015-05-21", "2016-02-11"),
    "Fed et taux, fin 2018": ("2018-09-20", "2018-12-24"),
    "Covid 2020": ("2020-02-19", "2020-03-23"),
    "Inflation et hausses de taux 2022": ("2022-01-03", "2022-10-12"),
    "Droits de douane 2025": ("2025-02-19", "2025-04-08"),
}


def md(df: pd.DataFrame) -> str:
    d = df.reset_index()
    rows = [[f"{v:.3f}" if isinstance(v, float) else str(v) for v in r] for r in d.itertuples(index=False)]
    return "\n".join(
        ["| " + " | ".join(map(str, d.columns)) + " |", "|" + "---|" * len(d.columns)]
        + ["| " + " | ".join(r) + " |" for r in rows]
    )


def standalone(r: pd.DataFrame, bench: pd.Series, cash: pd.Series) -> pd.DataFrame:
    worst = bench[bench <= bench.quantile(0.10)].index
    rows = {}
    for a in SHOW:
        if a not in r or r[a].dropna().empty:
            continue
        x = r[a].dropna()
        m = pf.metrics(x, cash)
        bad = x.reindex(worst).dropna()
        rows[a] = {
            "from": f"{x.index[0]:%Y-%m}",
            "annual return": m["annual return"],
            "volatility": m["volatility"],
            "Sharpe": m["Sharpe"],
            "max drawdown": m["max drawdown"],
            "corr 60/40": float(x.corr(bench.reindex(x.index))),
            "mean in worst 60/40 weeks": float(bad.mean()) if len(bad) else np.nan,
        }
    return pd.DataFrame(rows).T


def episodes(px: pd.DataFrame) -> pd.DataFrame:
    rows = {}
    for name, (a, b) in EPISODES.items():
        row = {}
        for s in SHOW:
            if s not in px:
                continue
            p = px[s].dropna()
            p0, p1 = p.loc[:a], p.loc[:b]
            if p0.empty or p.index[0] > pd.Timestamp(a):
                continue
            row[s] = float(p1.iloc[-1] / p0.iloc[-1] - 1)
        rows[name] = row
    return pd.DataFrame(rows).T


def main() -> int:
    day = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d")
    cfg, px, inp = pipeline.portfolio_inputs()
    r = inp.r
    bench = pf.benchmark_returns(r, cfg)
    cash = r["BIL"]
    alone = standalone(r, bench, cash)
    epi = episodes(px)
    base = pf.backtest(inp, cfg)
    old = copy.deepcopy(cfg)
    for a in NEW:
        old["universe"].pop(a, None)
    old["sleeves"]["alt_max"] = 0.15
    before = pf.backtest(inp, old)
    met = pd.DataFrame(
        {
            "0.4.0 (avec stratégies)": pf.metrics(base["returns"], cash, bench),
            "0.3.2 (sans)": pf.metrics(before["returns"], cash, bench),
            "60/40": pf.metrics(bench.reindex(base["returns"].index).dropna(), cash),
        }
    )
    y22 = {
        k: float((1 + v["returns"].loc["2022"]).prod() - 1) for k, v in (("0.4.0", base), ("0.3.2", before))
    }
    alt_w = base["weights"].reindex(columns=[a for a in NEW if a in base["weights"]]).fillna(0.0)
    held = alt_w.mean().sort_values(ascending=False)

    def get(df, a, k):
        return float(df.loc[a, k]) if a in df.index and k in df else np.nan

    trend_ok = (
        get(alone, "TREND", "mean in worst 60/40 weeks") > 0
        and get(alone, "TREND", "Sharpe") >= 0.2
        and get(alone, "TREND", "corr 60/40") < 0.3
    )
    crisis_pos = int((epi.get("CRISIS", pd.Series(dtype=float)).dropna() > 0).sum()) if "CRISIS" in epi else 0
    crisis_n = int(epi["CRISIS"].notna().sum()) if "CRISIS" in epi else 0
    cash_ann = pf.metrics(cash.dropna(), cash)["annual return"]
    crisis_ok = (
        crisis_n >= 5
        and crisis_pos >= crisis_n - 2
        and get(alone, "CRISIS", "annual return") >= cash_ann - 0.02
    )
    dd_gain = met.loc["max drawdown", "0.4.0 (avec stratégies)"] - met.loc["max drawdown", "0.3.2 (sans)"]
    sh_gap = met.loc["Sharpe", "0.4.0 (avec stratégies)"] - met.loc["Sharpe", "0.3.2 (sans)"]
    book_ok = dd_gain >= 0.01 and sh_gap >= -0.03

    def v(ok: bool) -> str:
        return "**confirmée**" if ok else "**rejetée**"

    L = [
        f"# Laboratoire des stratégies — {day}",
        "",
        "*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/strategy_lab.py). Hypothèses H57 à H59 "
        "pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record.*",
        "",
        "## Verdicts",
        "",
        f"- **H57** (TREND protège et rapporte) : {v(trend_ok)} — Sharpe {get(alone, 'TREND', 'Sharpe'):.2f}, "
        f"corrélation au 60/40 {get(alone, 'TREND', 'corr 60/40'):+.2f}, rendement moyen dans les 10 % pires semaines du 60/40 "
        f"{100 * get(alone, 'TREND', 'mean in worst 60/40 weeks'):+.2f} %.",
        f"- **H58** (CRISIS paie dans les baisses) : {v(crisis_ok)} — positif dans {crisis_pos} baisses sur {crisis_n}, "
        f"rendement annuel {100 * get(alone, 'CRISIS', 'annual return'):.1f} % contre {100 * cash_ann:.1f} % pour le cash.",
        f"- **H59** (le livre avec les stratégies) : {v(book_ok)} — drawdown maximal {100 * dd_gain:+.1f} pt, Sharpe {sh_gap:+.3f} ; "
        f"2022 : {100 * y22['0.4.0']:+.1f} % contre {100 * y22['0.3.2']:+.1f} %.",
        "",
        "## 1. Chaque stratégie et véhicule seul (hebdomadaire)",
        "",
        md(alone),
        "",
        "## 2. Les grandes baisses du S&P 500, du plus haut au plus bas",
        "",
        md(epi),
        "",
        "Case vide : le véhicule n'existait pas encore.",
        "",
        "## 3. Le livre avec et sans les nouveaux instruments (walk-forward, même modèle)",
        "",
        md(met),
        "",
        "Poids moyens tenus par le modèle : "
        + ", ".join(f"{a} {100 * w:.1f} %" for a, w in held.items())
        + ".",
        "",
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(L), encoding="utf-8")
    JSON.parent.mkdir(parents=True, exist_ok=True)
    JSON.write_text(
        json.dumps(
            {
                "date": day,
                "H57": trend_ok,
                "H58": crisis_ok,
                "H59": book_ok,
                "standalone": alone.round(4).reset_index().to_dict("records"),
                "episodes": epi.round(4).reset_index().to_dict("records"),
                "book": met.round(4).reset_index().to_dict("records"),
            },
            default=str,
            indent=1,
        ),
        encoding="utf-8",
    )
    print("\n".join(L[:12]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
