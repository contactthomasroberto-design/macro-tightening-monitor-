"""Morning macro bulletin (GitHub, no AI): docs/research/macro/<date>.md, latest.md and docs/dashboard/macro_brief.json.

MACRO_MODE=live python scripts/macro_briefing.py

Sections: new releases since the previous bulletin (archive/macro_brief_state.json), rates and central
banks, credit and stress, currencies and commodities, growth and inflation at a glance, the whole market
by asset class (from the scanner), estimated next releases. Facts with their source; no forecast, no opinion.
"""

from __future__ import annotations

import json
import sys

import pandas as pd

import _bootstrap  # noqa: F401
from macro import briefing as br
from macro.config import ROOT, catalogue
from macro.data import store

STATE = ROOT / "archive" / "macro_brief_state.json"
OUT = ROOT / "docs" / "research" / "macro"
DASH = ROOT / "docs" / "dashboard"
SKIP = {"portfolio", "news", "research", "fundamentals", "positioning", "equities"}

RATES = [
    ("DFEDTARU", "Fed, borne haute"),
    ("SOFR", "SOFR"),
    ("DGS2", "Treasury 2 ans"),
    ("DGS10", "Treasury 10 ans"),
    ("DGS30", "Treasury 30 ans"),
    ("T10Y2Y", "Pente 10 ans - 2 ans"),
    ("DFII10", "Taux réel 10 ans (TIPS)"),
    ("T10YIE", "Point mort d'inflation 10 ans"),
    ("ACMTP10", "Prime de terme 10 ans (ACM)"),
    ("EA_DFR", "BCE, taux de dépôt"),
    ("EA_YC_2Y", "Zone euro AAA 2 ans"),
    ("EA_YC_10Y", "Zone euro AAA 10 ans"),
    ("JP_CALL_D", "BoJ, taux au jour le jour"),
    ("JP_2Y", "JGB 2 ans"),
    ("JP_10Y", "JGB 10 ans"),
]
CREDIT = [
    ("BAMLC0A0CM", "Spread crédit IG (OAS)"),
    ("BAMLH0A0HYM2", "Spread haut rendement (OAS)"),
    ("VIX", "VIX", "pt"),
    ("VIX3M", "VIX 3 mois", "pt"),
    ("MOVE", "MOVE (volatilité des taux)", "pt"),
    ("NFCI", "Conditions financières (Chicago Fed)", "pt"),
    ("STLFSI4", "Stress financier (St. Louis Fed)", "pt"),
]
FXCOM = [
    ("DXY", "Dollar (DXY)"),
    ("EURUSD", "EUR/USD"),
    ("USDJPY", "USD/JPY"),
    ("BRENT_FUT", "Brent"),
    ("GOLD_FUT", "Or"),
]
# Financial conditions and spreads, each placed in its own history. (series, label, unit); derived spreads
# are built in build(). ICE BofA OAS are only 3 years long on FRED: their window says so.
CONDITIONS = [
    ("NFCI", "Conditions financières (Chicago Fed, NFCI)", "pt"),
    ("STLFSI4", "Stress financier (St. Louis Fed)", "pt"),
    ("FCIG_1Y", "Impulsion des conditions financières sur la croissance (Fed, FCI-G 1 an)", "pt"),
    ("EBP", "Prime de risque obligataire excédentaire (Gilchrist-Zakrajšek)", "%"),
    ("GZ_SPREAD", "Spread de crédit GZ", "%"),
    ("EBP_PROB", "Probabilité de récession 12 mois (modèle EBP)", "prob"),
    ("BAA10Y", "Baa moins Treasury 10 ans", "%"),
    ("BAMLC0A0CM", "Spread IG (OAS ICE BofA)", "%"),
    ("BAMLH0A0HYM2", "Spread haut rendement (OAS ICE BofA)", "%"),
    ("T10Y3M", "Pente 10 ans - 3 mois", "%"),
    ("T10Y2Y", "Pente 10 ans - 2 ans", "%"),
    ("ACMTP10", "Prime de terme 10 ans (ACM)", "%"),
    ("T5YIFR", "Inflation anticipée 5 ans dans 5 ans", "%"),
    ("DFII10", "Taux réel 10 ans", "%"),
    ("MORTGAGE30US", "Taux hypothécaire 30 ans", "%"),
    ("VIX", "VIX", "pt"),
    ("MOVE", "MOVE", "pt"),
]
DERIVED = [
    ("IT_10Y", "DE_10Y", "Italie - Allemagne 10 ans (BTP-Bund)"),
    ("FR_10Y", "DE_10Y", "France - Allemagne 10 ans (OAT-Bund)"),
    ("ES_10Y", "DE_10Y", "Espagne - Allemagne 10 ans"),
    ("DGS10", "DE_10Y", "États-Unis - Allemagne 10 ans"),
    ("DGS10", "JP_10Y", "États-Unis - Japon 10 ans"),
    ("BAMLH0A0HYM2", "BAMLC0A0CM", "Haut rendement - IG (OAS)"),
]
GLANCE = [
    "GDPNOW",
    "WEI",
    "CPIAUCSL",
    "CPILFESL",
    "PCEPILFE",
    "UNRATE",
    "PAYEMS",
    "ICSA",
    "UMCSENT",
    "EA_HICP",
    "EA_HICP_CORE",
    "EA_UNRATE",
    "JP_CPI",
    "GSCPI",
]


def try_series(sid: str) -> pd.Series | None:
    """Read the local store only (update_data.py ran just before): the bulletin never calls a source."""
    try:
        s = store().read(sid)
    except Exception:  # noqa: BLE001
        return None
    return None if s is None or s.dropna().empty else s


def _n(v: float, d: int = 2) -> str:
    return f"{v:.{d}f}".replace(".", ",")


def _s(v: float, d: int = 1, unit: str = "") -> str:
    return (f"{v:+.{d}f}".replace(".", ",") + unit) if br.finite(v) else "n.d."


def build(today: pd.Timestamp) -> tuple[str, dict]:
    cat = catalogue()
    specs = [s for s in cat.series if s.category not in SKIP and s.freq in ("M", "Q", "W")]
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    new, state = br.new_releases(specs, try_series, state)
    by_id = {s.id: s for s in cat.series}
    js: dict = {
        "date": today.date().isoformat(),
        "releases": [],
        "markets": [],
        "glance": [],
        "next": [],
        "classes": [],
    }
    L = [
        f"# Bulletin macro — {today:%d/%m/%Y}",
        "",
        "Calculé par GitHub sans IA à partir des séries publiques du dépôt (config/series.yaml : FRED, BCE, BoJ, "
        "NY Fed, Yahoo…). Des faits et leurs sources : aucune prévision, aucune opinion. Portefeuille modèle sur papier.",
        "",
    ]

    L += ["## 1. Nouvelles publications depuis le bulletin précédent", ""]
    if new:
        L += ["| Série | Période | Lecture | Dernier | Précédent | Région |", "|---|---|---|---|---|---|"]
        for r in sorted(new, key=lambda r: (r["region"], r["id"])):
            v, p = br.fmt_reading(r)
            per = r["date"].strftime("%m/%Y") if r["freq"] != "W" else r["date"].strftime("%d/%m/%Y")
            L.append(
                f"| {r['description']} (`{r['id']}`) | {per} | {r['kind']} | **{v}** | {p} | {r['region']} |"
            )
            js["releases"].append(
                {
                    "id": r["id"],
                    "description": r["description"],
                    "period": per,
                    "kind": r["kind"],
                    "value": v,
                    "prev": p,
                    "region": r["region"],
                }
            )
    else:
        L.append(
            "Aucune nouvelle publication mensuelle, trimestrielle ou hebdomadaire depuis le bulletin précédent"
            + (" (premier bulletin : l'état des séries est enregistré)." if not STATE.exists() else ".")
        )

    def block(title: str, items: list[tuple], pct: bool) -> None:
        L.extend(
            [
                "",
                f"## {title}",
                "",
                "| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |",
                "|---|---|---|---|---|---|",
            ]
        )
        for sid, label, *kind in items:
            m = br.moves(try_series(sid), pct)
            if not m:
                continue
            u = "pct" if pct else (kind[0] if kind else "bp")
            # moves(): percent change when pct, else level change x100 (basis points for a rate in %).
            k, d, unit = {"pct": (100, 1, " %"), "bp": (1, 0, " pb"), "pt": (0.01, 2, " pt")}[u]
            L.append(
                f"| {label} | {_n(m['value'])} | {m['date']:%d/%m} | {_s(k * m['d1'], d, unit)} | "
                f"{_s(k * m['w1'], d, unit)} | {_s(k * m['m1'], d, unit)} |"
            )
            js["markets"].append(
                {
                    "group": title,
                    "label": label,
                    "value": m["value"],
                    "date": m["date"].date().isoformat(),
                    "d1": m["d1"],
                    "w1": m["w1"],
                    "m1": m["m1"],
                    "unit": u,
                }
            )

    block("2. Taux et banques centrales (variations en points de base)", RATES, pct=False)
    block("3. Crédit (points de base), volatilité et stress (points)", CREDIT, pct=False)
    block("4. Devises et matières premières", FXCOM, pct=True)

    L += [
        "",
        "## 4 bis. Conditions financières et spreads, replacés dans leur propre histoire",
        "",
        "Percentile : part des observations de la fenêtre inférieures ou égales au dernier point (100 = plus haut "
        "de la fenêtre). Écart z : écart à la moyenne de la fenêtre en écarts-types. Fenêtre de 20 ans, ou toute "
        "l'histoire disponible si elle est plus courte (OAS ICE BofA : 3 ans sur FRED). Une position statistique, "
        "pas une prévision.",
        "",
        "| Indicateur | Dernier | Date | Percentile | Écart z | Min. / max. | Depuis |",
        "|---|---|---|---|---|---|---|",
    ]
    js["conditions"] = []

    def pos_row(label: str, s: pd.Series | None, unit: str) -> None:
        h = br.history_position(s)
        if not h:
            return
        f = (lambda v: _n(100 * v, 0) + " %") if unit == "prob" else (lambda v: _n(v))
        L.append(
            f"| {label} | {f(h['value'])} | {h['date']:%d/%m/%Y} | {100 * h['pct']:.0f} | {_s(h['z'], 1)} | "
            f"{f(h['min'])} / {f(h['max'])} | {h['start']:%Y} |"
        )
        js["conditions"].append(
            {
                "label": label,
                "value": h["value"],
                "date": h["date"].date().isoformat(),
                "pct": h["pct"],
                "z": h["z"],
                "min": h["min"],
                "max": h["max"],
                "start": h["start"].date().isoformat(),
                "unit": unit,
            }
        )

    for sid, label, unit in CONDITIONS:
        pos_row(label, try_series(sid), unit)
    for a, b, label in DERIVED:
        pos_row(label, br.spread(try_series(a), try_series(b)), "%")

    L += [
        "",
        "## 5. Croissance et inflation en un coup d'œil",
        "",
        "| Série | Période | Lecture | Dernier | Précédent |",
        "|---|---|---|---|---|",
    ]
    for sid in GLANCE:
        sp = by_id.get(sid)
        s = try_series(sid) if sp else None
        r = br.reading(s, sp.freq, sp.units) if s is not None and sp else None
        if not r:
            continue
        v, p = br.fmt_reading(r)
        per = r["date"].strftime("%m/%Y") if sp.freq in ("M", "Q") else r["date"].strftime("%d/%m/%Y")
        L.append(f"| {sp.description} | {per} | {r['kind']} | **{v}** | {p} |")
        js["glance"].append(
            {
                "id": sid,
                "description": sp.description,
                "period": per,
                "kind": r["kind"],
                "value": v,
                "prev": p,
            }
        )

    scan = DASH / "scan_universe.csv"
    if scan.exists():
        m = pd.read_csv(scan)
        g = (
            m.groupby("classe")
            .agg(n=("ticker", "size"), w1=("w1", "median"), m1=("m1", "median"), ytd=("ytd", "median"))
            .sort_values("m1", ascending=False)
        )
        L += [
            "",
            "## 6. Tout le marché, détenu ou non (scanner, médiane par classe)",
            "",
            "| Classe | Instruments | 1 semaine | 1 mois | Depuis le 1er janv. |",
            "|---|---|---|---|---|",
        ]
        for cls, r in g.iterrows():
            L.append(
                f"| {cls} | {int(r['n'])} | {_s(100 * r['w1'], 1, ' %')} | {_s(100 * r['m1'], 1, ' %')} | {_s(100 * r['ytd'], 1, ' %')} |"
            )
            js["classes"].append(
                {"classe": cls, "n": int(r["n"]), "w1": r["w1"], "m1": r["m1"], "ytd": r["ytd"]}
            )
        L += ["", "Détail et diversification : [docs/research/scanner/latest.md](../scanner/latest.md)."]

    nxt = br.next_releases(specs, try_series, today)
    L += [
        "",
        "## 7. Prochaines publications estimées (10 jours)",
        "",
        "Estimation à partir de la dernière période publiée et du délai habituel de chaque série : ce n'est pas un calendrier officiel.",
        "",
    ]
    if nxt:
        L += ["| Série | Période attendue | Vers le |", "|---|---|---|"]
        for r in nxt[:25]:
            L.append(f"| {r['description']} (`{r['id']}`) | {r['period']:%m/%Y} | {r['eta']:%d/%m} |")
            js["next"].append(
                {
                    "id": r["id"],
                    "description": r["description"],
                    "period": f"{r['period']:%m/%Y}",
                    "eta": r["eta"].date().isoformat(),
                }
            )
    else:
        L.append("Aucune publication estimée dans les 10 prochains jours.")
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(state, indent=1, sort_keys=True))
    return "\n".join(L) + "\n", js


def main() -> int:
    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
    md, js = build(today)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{today.date()}.md").write_text(md, encoding="utf-8")
    (OUT / "latest.md").write_text(md, encoding="utf-8")
    DASH.mkdir(parents=True, exist_ok=True)
    (DASH / "macro_brief.json").write_text(
        json.dumps(js, ensure_ascii=False, default=str, indent=1), encoding="utf-8"
    )
    print(
        f"macro bulletin: {len(js['releases'])} new releases, {len(js['next'])} upcoming -> docs/research/macro/{today.date()}.md"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
