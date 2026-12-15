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
from macro import extra_sources as xs
from macro.config import ROOT, catalogue
from macro.data import store

STATE = ROOT / "archive" / "macro_brief_state.json"
EXTRA = ROOT / "archive" / "extra"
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


# Surprise baskets: (title, region, categories). Inflation is kept apart from activity.
SURPRISE_BASKETS = [
    ("Activité, États-Unis", "US", ("labor", "activity", "consumption", "surveys", "trade")),
    ("Inflation, États-Unis", "US", ("prices",)),
    ("Activité, zone euro", "EA", ("labor", "activity", "consumption", "surveys", "trade")),
    ("Inflation, zone euro", "EA", ("prices",)),
]


def _extra(name: str, **kw) -> pd.DataFrame | None:
    f = EXTRA / f"{name}.csv"
    if not f.exists():
        return None
    try:
        return pd.read_csv(f, **kw)
    except Exception:  # noqa: BLE001
        return None


def _extra_series(name: str) -> pd.Series | None:
    df = _extra(name, index_col=0, parse_dates=True)
    return None if df is None or df.empty else df.iloc[:, 0].dropna()


def surprise_section(cat, today: pd.Timestamp, js: dict) -> list[str]:
    L = [
        "",
        "## 5 bis. Indice de surprises économiques (par rapport à la tendance)",
        "",
        "Chaque publication mensuelle est comparée à la moyenne de ses 6 variations précédentes, en écarts-types robustes "
        "(médiane des écarts absolus) sur 10 ans (chômage et inscriptions inversés : une hausse est une mauvaise surprise). L'indice "
        "est la moyenne des 90 derniers jours, pondérée par l'ancienneté (demi-vie 30 jours). La référence est la "
        "tendance de la série, pas le consensus des économistes (payant) : positif = données plus fortes que leur "
        "tendance. Dates de publication estimées par le délai habituel ; données révisées.",
        "",
        "| Panier | Aujourd'hui | Il y a 1 mois | Il y a 3 mois | Publications |",
        "|---|---|---|---|---|",
    ]
    js["surprises"] = []
    detail = []
    for title, region, cats in SURPRISE_BASKETS:
        parts = {}
        for sp in cat.series:
            if sp.region != region or sp.category not in cats or sp.freq != "M":
                continue
            s = try_series(sp.id)
            if s is None or len(s.dropna()) < 60:
                continue
            parts[sp.id] = (br.surprises(s, sp.units), sp.release_lag_days)
        if not parts:
            continue
        now, d = br.surprise_index(parts, today)
        m1, _ = br.surprise_index(parts, today - pd.Timedelta(days=30))
        m3, _ = br.surprise_index(parts, today - pd.Timedelta(days=91))
        L.append(f"| {title} | **{_s(now, 2)}** | {_s(m1, 2)} | {_s(m3, 2)} | {len(d)} |")
        js["surprises"].append({"basket": title, "now": now, "m1": m1, "m3": m3, "n": len(d)})
        desc = {sp.id: sp.description for sp in cat.series}
        for _, r in d.head(6).iterrows():
            detail.append(
                f"| {title} | {desc.get(r['id'], r['id'])} | {r['period']:%m/%Y} | {_s(r['change'], 2)} | "
                f"{_s(r['expected'], 2)} | {_s(r['z'], 1)} |"
            )
    if detail:
        L += [
            "",
            "Dernières publications qui font l'indice (variation publiée, tendance, surprise en écarts-types) :",
            "",
            "| Panier | Série | Période | Publié | Tendance | Surprise |",
            "|---|---|---|---|---|---|",
            *detail,
        ]
    return L


def extra_sections(today: pd.Timestamp, js: dict) -> list[str]:
    L: list[str] = []
    js["cb_other"], js["cli"], js["energy"], js["cftc"], js["auctions"], js["auctions_next"] = (
        [],
        [],
        [],
        [],
        [],
        [],
    )
    # Other central banks
    rows = []
    for name, label in (
        ("snb_policy", "BNS, taux directeur"),
        ("boe_bank_rate", "Banque d'Angleterre, taux directeur"),
    ):
        s = _extra_series(name)
        if s is None or len(s) < 2:
            continue
        prev = s[s != s.iloc[-1]]
        since = f"{prev.index[-1]:%d/%m/%Y}" if len(prev) else "—"
        rows.append(
            f"| {label} | {_n(s.iloc[-1])} | {s.index[-1]:%d/%m/%Y} | {_n(prev.iloc[-1]) if len(prev) else '—'} | {since} |"
        )
        js["cb_other"].append(
            {
                "label": label,
                "value": float(s.iloc[-1]),
                "date": s.index[-1].date().isoformat(),
                "prev": float(prev.iloc[-1]) if len(prev) else None,
            }
        )
    if rows:
        L += [
            "",
            "## 5 ter. Autres banques centrales",
            "",
            "Sources : BNS (data.snb.ch), Banque d'Angleterre (base IADB).",
            "",
            "| Banque | Taux | Au | Taux précédent | Dernier jour à ce taux précédent |",
            "|---|---|---|---|---|",
            *rows,
        ]
    # OECD leading indicators
    cli = _extra("oecd_cli", index_col=0, parse_dates=True)
    if cli is not None and not cli.empty:
        L += [
            "",
            "## 5 quater. Indicateurs avancés de l'OCDE (CLI, amplitude ajustée)",
            "",
            "100 = tendance de long terme ; au-dessus et en hausse : croissance au-dessus de sa tendance qui accélère. "
            "Source : OCDE (sdmx.oecd.org).",
            "",
            "| Pays | Dernier | Mois | Variation 1 mois | Variation 3 mois |",
            "|---|---|---|---|---|",
        ]
        for code, name in xs.OECD_AREAS.items():
            if code not in cli:
                continue
            c = cli[code].dropna()
            if len(c) < 4:
                continue
            L.append(
                f"| {name} | {_n(c.iloc[-1])} | {c.index[-1]:%m/%Y} | {_s(c.iloc[-1] - c.iloc[-2], 2)} | {_s(c.iloc[-1] - c.iloc[-4], 2)} |"
            )
            js["cli"].append(
                {
                    "country": name,
                    "value": float(c.iloc[-1]),
                    "month": f"{c.index[-1]:%m/%Y}",
                    "d1": float(c.iloc[-1] - c.iloc[-2]),
                    "d3": float(c.iloc[-1] - c.iloc[-4]),
                }
            )
    # Energy inventories
    rows = []
    for key, (_, label) in xs.EIA.items():
        es = _extra_series(f"eia_{key}")
        g = xs.seasonal_gap(es) if es is not None else None
        if not g:
            continue
        rows.append(
            f"| {label} | {_k(g['value'])} | {g['date']:%d/%m/%Y} | {_k(g['d1w'], True)} | {_s(100 * g['gap'], 1, ' %')} |"
        )
        js["energy"].append(
            {
                "label": label,
                **{k: (v.date().isoformat() if isinstance(v, pd.Timestamp) else v) for k, v in g.items()},
            }
        )
    if rows:
        L += [
            "",
            "## 5 quinquies. Stocks d'énergie aux États-Unis (EIA, hebdomadaire)",
            "",
            "Écart à la moyenne de la même semaine des 5 années précédentes. Source : U.S. Energy Information Administration.",
            "",
            "| Stock | Niveau | Semaine du | Variation sur la semaine | Écart à la moyenne 5 ans |",
            "|---|---|---|---|---|",
            *rows,
        ]
    # CFTC managed money on commodities
    c = _extra("cftc_commodities", dtype={"code": str}, parse_dates=["date"])
    if c is not None and not c.empty:
        t = xs.positioning_table(c, xs.CFTC_COMMODITIES)
        if not t.empty:
            L += [
                "",
                "## 5 sexies. Positionnement des gérants spéculatifs sur les matières premières (CFTC)",
                "",
                "Position nette des « managed money » (contrats à terme seuls, rapport désagrégé du mardi), en part de "
                "l'intérêt ouvert, et son percentile sur 3 ans (0 = la plus vendeuse de la fenêtre). Source : CFTC.",
                "",
                "| Marché | Au | Net (contrats) | Variation semaine | Part de l'intérêt ouvert | Percentile 3 ans |",
                "|---|---|---|---|---|---|",
            ]
            for _, r in t.iterrows():
                L.append(
                    f"| {r['commodity']} | {pd.Timestamp(r['date']):%d/%m} | {_k(r['net'], True)} | {_k(r['d1w'], True)} | "
                    f"{_s(100 * r['share_oi'], 1, ' %')} | {100 * r['pct']:.0f} |"
                )
            js["cftc"] = t.to_dict("records")
    # Treasury auctions
    a = _extra("auctions")
    if a is not None and not a.empty:
        a = xs.parse_auctions(a.to_dict("records"))
        t = (
            xs.auction_table(a[a["security_type"] != "Bill"].copy(), n=6)
            if (a["security_type"] != "Bill").any()
            else pd.DataFrame()
        )
        up = xs.upcoming_auctions(a, today)
        L += [
            "",
            "## 5 septies. Adjudications du Trésor américain",
            "",
            f"Source : Treasury, Fiscal Data (dernière adjudication publiée le {a['auction_date'].max():%d/%m/%Y}). "
            "Taux de couverture (offres / montant) et parts des enchérisseurs indirects (souvent étrangers) et des "
            "primary dealers (ce qu'ils doivent absorber), comparés aux 6 adjudications précédentes du même titre.",
            "",
        ]
        if not t.empty:
            L += [
                "| Date | Titre | Montant (Md$) | Taux | Couverture (moy. 6) | Indirects (moy. 6) | Dealers (moy. 6) |",
                "|---|---|---|---|---|---|---|",
            ]
            for _, r in t.head(12).iterrows():
                L.append(
                    f"| {pd.Timestamp(r['date']):%d/%m} | {r['type']} {r['term']} | {_n(r['amount_bn'], 0)} | {_n(r['rate'], 3) if br.finite(r['rate']) else '—'} | "
                    f"{_n(r['btc'])} ({_n(r['btc_prev'])}) | {_n(100 * r['indirect'], 0)} % ({_n(100 * r['indirect_prev'], 0)} %) | "
                    f"{_n(100 * r['dealer'], 0)} % ({_n(100 * r['dealer_prev'], 0)} %) |"
                )
            js["auctions"] = t.head(12).to_dict("records")
        if not up.empty:
            L += [
                "",
                "Annoncées : "
                + " ; ".join(
                    f"{pd.Timestamp(r['date']):%d/%m} {r['type']} {r['term']} ({_n(r['amount_bn'], 0)} Md$)"
                    for _, r in up.head(12).iterrows()
                )
                + ".",
            ]
            js["auctions_next"] = up.head(12).to_dict("records")
    return L


def calendar_section(js: dict) -> list[str]:
    cal = _extra("release_calendar")
    js["calendar"] = []
    if cal is None or cal.empty:
        return []
    L = [
        "",
        "## 7. Calendrier officiel des publications (FRED, 14 jours)",
        "",
        "| Date | Publication |",
        "|---|---|",
    ]
    for _, r in cal.iterrows():
        L.append(f"| {pd.Timestamp(r['date']):%a %d/%m} | {r['name']} |")
        js["calendar"].append({"date": str(r["date"]), "name": r["name"]})
    return L


def _n(v: float, d: int = 2) -> str:
    return f"{v:.{d}f}".replace(".", ",")


def _k(v: float, sign: bool = False) -> str:
    """Thousands separated by a space, no decimals."""
    return (f"{v:+,.0f}" if sign else f"{v:,.0f}").replace(",", "\u202f")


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

    L += surprise_section(cat, today, js)
    L += extra_sections(today, js)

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

    cal = calendar_section(js)
    L += cal
    nxt = br.next_releases(specs, try_series, today)
    L += [
        "",
        f"## {'8' if cal else '7'}. Prochaines publications estimées (10 jours)",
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


def _clean(o):
    """NaN and infinities -> null: browsers reject them in JSON."""
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, list | tuple):
        return [_clean(v) for v in o]
    if isinstance(o, float) and not br.finite(o):
        return None
    if hasattr(o, "item") and not isinstance(o, str):  # numpy scalars
        return _clean(o.item())
    return o


def main() -> int:
    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
    md, js = build(today)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{today.date()}.md").write_text(md, encoding="utf-8")
    (OUT / "latest.md").write_text(md, encoding="utf-8")
    DASH.mkdir(parents=True, exist_ok=True)
    (DASH / "macro_brief.json").write_text(
        json.dumps(_clean(js), ensure_ascii=False, default=str, indent=1, allow_nan=False), encoding="utf-8"
    )
    print(
        f"macro bulletin: {len(js['releases'])} new releases, {len(js['next'])} upcoming -> docs/research/macro/{today.date()}.md"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
