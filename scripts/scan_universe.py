"""Scan the whole market (config/scanner.yaml), held or not, and publish it for the site and the committee.

python scripts/scan_universe.py

Writes docs/dashboard/scan_universe.csv (one row per instrument), docs/dashboard/scan_diversification.csv
(what a 5 % slice would have done to the book) and docs/research/scanner/latest.md (the readable summary).
Runs after the model in refresh.yml; when Yahoo refuses (rate limit) the previous files are kept.
"""

from __future__ import annotations

import sys

import pandas as pd

import _bootstrap  # noqa: F401
from macro import portfolio as pf
from macro import scanner as sc
from macro.config import ROOT

DASH = ROOT / "docs" / "dashboard"
OUT_MD = ROOT / "docs" / "research" / "scanner" / "latest.md"


def _pct(x: float, d: int = 1) -> str:
    return "n.d." if pd.isna(x) else f"{100 * x:+.{d}f} %".replace(".", ",")


def _table(df: pd.DataFrame, cols: dict[str, str], fmt: dict) -> list[str]:
    out = ["| " + " | ".join(cols.values()) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(fmt.get(c, str)(r[c]) for c in cols) + " |")
    return out


def summary(m: pd.DataFrame, div: pd.DataFrame, missed: list[str]) -> str:
    d = m["date"].max()
    L = [
        f"# Scanner du marché entier — données au {d}",
        "",
        f"{len(m)} instruments de {m['classe'].nunique()} classes d'actifs, détenus ou non (config/scanner.yaml). "
        "Calcul GitHub, sans IA : rendements, tendance, mouvements inhabituels et apport de diversification. "
        "C'est un dépistage, pas une preuve : un instrument n'entre dans l'univers qu'après un test du labo et la "
        "décision du propriétaire.",
        "",
        "## Par classe d'actifs (médiane)",
        "",
    ]
    g = m.groupby("classe").agg(
        n=("ticker", "size"),
        w1=("w1", "median"),
        m1=("m1", "median"),
        ytd=("ytd", "median"),
        trend=("trend", "median"),
        held=("statut", lambda s: int((s == "détenu").sum())),
    )
    g = g.sort_values("m1", ascending=False).reset_index()
    L += _table(
        g,
        {
            "classe": "Classe",
            "n": "Instruments",
            "held": "Détenus",
            "w1": "1 semaine",
            "m1": "1 mois",
            "ytd": "Depuis le 1er janv.",
            "trend": "Tendance",
        },
        {
            "n": str,
            "held": str,
            "w1": _pct,
            "m1": _pct,
            "ytd": _pct,
            "trend": lambda v: f"{v:+.2f}".replace(".", ","),
        },
    )
    cols = {
        "ticker": "Code",
        "classe": "Classe",
        "statut": "Statut",
        "w1": "1 semaine",
        "m1": "1 mois",
        "ytd": "Depuis le 1er janv.",
        "trend": "Tendance",
    }
    fmt = {
        "w1": _pct,
        "m1": _pct,
        "ytd": _pct,
        "trend": lambda v: "n.d." if pd.isna(v) else f"{v:+.2f}".replace(".", ","),
    }
    L += ["", "## Plus forts mouvements de la semaine", ""] + _table(
        m.reindex(m["w1"].abs().sort_values(ascending=False).index).head(12), cols, fmt
    )
    unusual = m[m["z_m1"].abs() >= 2].sort_values("z_m1")
    L += ["", f"## Mouvements inhabituels sur un mois (|z| ≥ 2) : {len(unusual)}", ""]
    if len(unusual):
        L += _table(unusual, {**cols, "z_m1": "z 1 mois"}, {**fmt, "z_m1": lambda v: f"{v:+.1f}"})
    out_u = m[m["statut"] != "détenu"]
    L += ["", "## Hors portefeuille : tendance la plus forte et la plus faible", ""]
    L += _table(pd.concat([out_u.nlargest(8, "trend"), out_u.nsmallest(5, "trend")]), cols, fmt)
    if len(div):
        top = div.head(10).merge(m[["ticker", "classe", "statut"]], on="ticker", how="left")
        L += [
            "",
            "## Diversification : une tranche de 5 % sur 3 ans (non détenus)",
            "",
            f"Sharpe du livre seul sur la période : {top['sharpe_book'].iloc[0]:.2f}. Sans coûts, période choisie après coup : "
            "à tester dans le labo avant toute décision.",
            "",
        ]
        L += _table(
            top,
            {
                "ticker": "Code",
                "classe": "Classe",
                "statut": "Statut",
                "d_sharpe": "Δ Sharpe",
                "d_dd": "Δ perte max",
                "corr_book": "Corrélation au livre",
            },
            {
                "d_sharpe": lambda v: f"{v:+.3f}",
                "d_dd": lambda v: _pct(v, 2),
                "corr_book": lambda v: f"{v:+.2f}".replace(".", ","),
            },
        )
    if missed:
        L += ["", f"Non récupérés ce jour ({len(missed)}) : {', '.join(missed)}."]
    L += [
        "",
        "Source des prix : Yahoo Finance (API chart, usage personnel), clôtures ajustées, 3 ans. Portefeuille modèle sur papier, aucune recommandation.",
    ]
    return "\n".join(L) + "\n"


def main() -> int:
    classes = sc.load()
    cfg = pf.load_config()
    held: dict[str, float] = {}
    pos_file = DASH / "positions.csv"
    if pos_file.exists():
        pos = pd.read_csv(pos_file)
        held = dict(zip(pos["asset"], pos["current"], strict=False))
    book = None
    bt = DASH / "backtest.csv"
    if bt.exists():
        book = pd.read_csv(bt, parse_dates=["date"]).set_index("date")["model"]
    px, missed = sc.fetch_prices(list(classes))
    if px.shape[1] < len(classes) * 0.6:
        print(f"scanner: only {px.shape[1]} of {len(classes)} prices fetched, previous files kept")
        return 0
    m = sc.metrics(px, classes, held, set(cfg["universe"]), book)
    div = sc.diversification(px, book, held) if book is not None else pd.DataFrame()
    DASH.mkdir(parents=True, exist_ok=True)
    m.round(5).to_csv(DASH / "scan_universe.csv", index=False)
    div.round(5).to_csv(DASH / "scan_diversification.csv", index=False)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text(summary(m, div, missed), encoding="utf-8")
    print(f"scanner: {len(m)} instruments, {len(missed)} missed -> {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
