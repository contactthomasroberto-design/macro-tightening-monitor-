"""Evening preparation, computed by GitHub without AI (macro.prep), for the 19h desk meetings and the
committee. Run by the refresh workflow after the bulletin, the scanner and process_controls.

Writes:
- docs/research/alerts/latest.md            unusual moves of the day (|z| >= 2 on the daily change)
- docs/research/analogs/latest.md           past months closest to today's macro state, and what followed
- docs/research/postmortems/upcoming/*.md   bets reaching their horizon within 3 days, prepared
- docs/research/memory/<agent>.md           automatic block of each analyst's memory (the rest is kept)
- docs/research/meetings/<date>/dossier-<desk>.md  one dossier per desk, self-contained: the meeting
  agent reads this one file (model, houses, bets, consensus, members' memory, data quality) instead of
  a dozen (token budget, owner decision 2026-12-15)
- docs/dashboard/evening_prep.json          the same, for the site
"""

from __future__ import annotations

import json

import numpy as np
import pandas as pd
import yaml

import _bootstrap  # noqa: F401
from macro import fund_process as fp
from macro import prep
from macro.config import ROOT, catalogue
from macro.data import store

R = ROOT / "docs" / "research"
DASH = ROOT / "docs" / "dashboard"

# Desk -> bulletin sections (macro/latest.md) and scanner classes (scan_universe.csv) in its dossier.
DESKS = {
    "Macro et stratégie": (["1", "2", "4 bis", "5", "5 bis", "5 ter", "5 quater", "7", "8"], []),
    "Actions par zone": (["5 bis", "5 quater", "6"], ["Actions US", "Actions monde", "Actions émergentes"]),
    "Secteurs": (["4", "5 quinquies", "5 sexies"], ["Secteurs US", "Thématiques", "Matières premières"]),
    "Taux, crédit et changes": (
        ["2", "3", "4", "4 bis", "5 septies"],
        ["Obligations d'État", "Crédit", "Devises"],
    ),
    "Stratégies alternatives": (["3", "4 bis"], ["Stratégies alternatives", "Crypto", "Immobilier"]),
    "Quant et risque": (["3", "4 bis"], []),
}
# News classes (config/news.yaml, classes) read by each desk; the quant desk reads the whole feed.
DESK_NEWS = {
    "Macro et stratégie": ["Banques centrales", "Macro", "Taux"],
    "Actions par zone": ["Actions US", "Actions monde"],
    "Secteurs": ["Semis", "Matières premières"],
    "Taux, crédit et changes": ["Taux", "Crédit", "Changes", "Banques centrales"],
    "Stratégies alternatives": ["Actions US", "Crédit", "Matières premières"],
    "Quant et risque": [],
}
# Book sleeves followed by a desk on top of its scanner classes.
DESK_SLEEVES = {"Secteurs": ("semis", "sector"), "Stratégies alternatives": ("alt",)}
STALE_DAYS = 4  # calendar days without a close before an instrument is flagged (a weekend is 3)
ALERT_CATS = {
    "rates": False,
    "credit": False,
    "fincond": False,
    "policy": False,
    "sovereign": False,
    "markets": True,
    "fx": True,
    "energy": True,
}


def get(sid: str) -> pd.Series | None:
    try:
        s = store().read(sid)
    except Exception:  # noqa: BLE001
        return None
    return None if s is None or s.dropna().empty else s.dropna()


def _n(v: float, d: int = 2) -> str:
    return f"{v:+.{d}f}".replace(".", ",") if v == v else "n.d."


def alerts(today: pd.Timestamp) -> tuple[list[str], list[dict]]:
    cat = catalogue()
    ser = {}
    for sp in cat.series:
        if sp.freq == "D" and sp.category in ALERT_CATS:
            s = get(sp.id)
            if s is not None:
                ser[sp.id] = (s, sp.description, ALERT_CATS[sp.category])
    mv = prep.unusual_moves(ser, today=today)
    L = [
        "# Mouvements inhabituels du jour",
        "",
        f"*Calculé par GitHub le {today:%d/%m/%Y} : variation du dernier jour contre l'écart-type des variations "
        "quotidiennes de l'année précédente ; |z| ≥ 2 (environ 1 jour sur 20 par hasard). À traiter en priorité "
        "par le desk concerné.*",
        "",
        "## Séries macro et marchés",
        "",
    ]
    rows: list[dict] = []
    if mv.empty:
        L.append("Aucun mouvement inhabituel.")
    else:
        L += ["| Série | Date | Dernier | Variation | z |", "|---|---|---|---|---|"]
        for _, r in mv.iterrows():
            ch = f"{_n(100 * r['change'], 2)} %" if r["pct"] else f"{_n(100 * r['change'], 0)} pb"
            L.append(
                f"| {r['label']} (`{r['id']}`) | {r['date']:%d/%m} | {r['last']:.2f} | {ch} | **{_n(r['z'], 1)}** |"
            )
            rows.append(
                {
                    "id": r["id"],
                    "label": r["label"],
                    "date": r["date"].date().isoformat(),
                    "change": r["change"],
                    "pct": bool(r["pct"]),
                    "z": r["z"],
                }
            )
    scan = DASH / "scan_universe.csv"
    if scan.exists():
        m = pd.read_csv(scan)
        m["z1"] = m["d1"] / (m["vol"] / np.sqrt(252))
        m = m[m["z1"].abs() >= 2.5].sort_values("z1", key=abs, ascending=False)
        L += ["", "## Instruments du scanner (|z| ≥ 2,5 sur le jour, volatilité 3 mois)", ""]
        if m.empty:
            L.append("Aucun.")
        else:
            L += ["| Instrument | Classe | Statut | Jour | z |", "|---|---|---|---|---|"]
            for _, r in m.head(20).iterrows():
                L.append(
                    f"| {r['ticker']} | {r['classe']} | {r['statut']} | {_n(100 * r['d1'], 1)} % | **{_n(r['z1'], 1)}** |"
                )
                rows.append(
                    {
                        "id": r["ticker"],
                        "label": f"{r['ticker']} ({r['classe']})",
                        "date": r["date"],
                        "change": r["d1"],
                        "pct": True,
                        "z": r["z1"],
                    }
                )
    return L, rows


def comparable_dates() -> tuple[list[str], list[dict]]:
    raw = {
        k: get(k) for k in ("DGS10", "T10Y3M", "BAA10Y", "NFCI", "CPILFESL", "UNRATE", "DFF", "SPX", "USREC")
    }
    if any(raw[k] is None for k in raw):
        return ["# Dates comparables", "", "Séries manquantes : rien calculé aujourd'hui."], []
    core = 100 * raw["CPILFESL"].resample("MS").last().pct_change(12)
    un = raw["UNRATE"].resample("MS").last()
    feats = {
        "Taux 10 ans": raw["DGS10"],
        "Pente 10 ans - 3 mois": raw["T10Y3M"],
        "Baa - Treasury": raw["BAA10Y"],
        "NFCI": raw["NFCI"],
        "Inflation sous-jacente": core,
        "Chômage vs plus bas 12 mois": un - un.rolling(12).min(),
        "Fed funds": raw["DFF"],
    }
    st = prep.state_matrix(feats)
    an = prep.analogs(st)
    L = [
        "# Dates comparables : quand la situation macro ressemblait à aujourd'hui",
        "",
        "*Calculé par GitHub : état mensuel standardisé sur toute l'histoire (taux 10 ans, pente 10 ans - 3 mois, "
        "spread Baa, NFCI, inflation sous-jacente, chômage contre son plus bas sur 12 mois, Fed funds), 5 mois "
        "passés les plus proches (distance euclidienne, au moins 6 mois d'écart, hors 24 derniers mois), puis ce "
        "qui a suivi. Un matériau pour le débat : 5 cas ne font pas une loi.*",
        "",
    ]
    if an.empty:
        return L + ["Pas assez d'historique."], []
    now = st.iloc[-1]
    L += [
        f"État au {st.index[-1]:%m/%Y} (écarts-types) : "
        + " ; ".join(f"{k} {_n(v, 1)}" for k, v in now.items())
        + ".",
        "",
    ]
    fol = prep.what_followed(
        list(an["date"]),
        {
            "S&P 500": (raw["SPX"], True),
            "Taux 10 ans": (raw["DGS10"], False),
            "Baa - Treasury": (raw["BAA10Y"], False),
        },
    )
    rec = raw["USREC"].resample("MS").last()
    L += [
        "| Date | Distance | S&P 3 m | S&P 6 m | S&P 12 m | 10 ans 12 m (pb) | Baa 12 m (pb) | Récession dans les 12 mois |",
        "|---|---|---|---|---|---|---|---|",
    ]
    rows = []
    for (_, a), (_, f) in zip(an.iterrows(), fol.iterrows(), strict=True):
        t = a["date"]
        r12 = rec.loc[t : t + pd.DateOffset(months=12)]
        recess = "oui" if (r12 > 0).any() else "non"

        def g(k: str, f=f) -> float:
            return float(f.get(k, np.nan))

        L.append(
            f"| {t:%m/%Y} | {str(round(a['distance'], 2)).replace('.', ',')} | {_n(100 * g('S&P 500 3m'), 1)} % | {_n(100 * g('S&P 500 6m'), 1)} % | "
            f"{_n(100 * g('S&P 500 12m'), 1)} % | {_n(100 * g('Taux 10 ans 12m'), 0)} | {_n(100 * g('Baa - Treasury 12m'), 0)} | {recess} |"
        )
        rows.append(
            {
                "date": t.date().isoformat(),
                "distance": a["distance"],
                "spx_3m": g("S&P 500 3m"),
                "spx_6m": g("S&P 500 6m"),
                "spx_12m": g("S&P 500 12m"),
                "ust10_12m_bp": 100 * g("Taux 10 ans 12m"),
                "baa_12m_bp": 100 * g("Baa - Treasury 12m"),
                "recession_12m": recess,
            }
        )
    return L, rows


def desk_assets(desk: str, classes: list[str], scan: pd.DataFrame, assets: dict) -> list[str]:
    """Book instruments a desk follows: its scanner classes plus its sleeves. Desks without classes
    (macro, quant) follow the whole book."""
    if not classes:
        return list(assets)
    mine = set(scan.loc[scan["classe"].isin(classes), "ticker"]) if not scan.empty else set()
    sl = DESK_SLEEVES.get(desk, ())
    return [a for a, m in assets.items() if a in mine or m.get("sleeve") in sl]


def _p(x: float) -> str:
    return f"{100 * x:.1f} %".replace(".", ",")


def model_lines(why: pd.DataFrame, tickers: list[str], n: int = 8) -> list[str]:
    """What the model thinks of the desk's lines (why.csv), largest active weights first."""
    if why.empty:
        return ["why.csv absent."]
    w = why[why["asset"].isin(tickers)] if tickers else why
    w = w.reindex(w["active"].abs().sort_values(ascending=False).index).head(n)
    if w.empty:
        return ["Aucune ligne du desk dans le livre."]
    fam = [c for c in w.columns if c.startswith("pour_")]
    L = ["| Ligne | Poids | 60/40 | Actif | Porté par | Contre |", "|---|---|---|---|---|---|"]
    for _, r in w.iterrows():
        top = sorted(((float(r[c]), c[5:]) for c in fam if float(r[c]) > 0.1), reverse=True)[:2]
        L.append(
            f"| {r['asset']} | {_p(r['target'])} | {_p(r['benchmark'])} | {_n(100 * r['active'], 1)} pts | "
            + (", ".join(f"{f} {100 * v:.0f} %" for v, f in top) or "contraintes")
            + f" | {r['against'] if isinstance(r['against'], str) else '—'} |"
        )
    return L


def house_lines(views: list[dict], tickers: list[str], today: pd.Timestamp, months: int = 6) -> list[str]:
    """Published stances of the last six months on the desk's lines (config/house_views.yaml)."""
    cut = today - pd.DateOffset(months=months)
    L = []
    for v in sorted(views, key=lambda v: str(v.get("date")), reverse=True):
        d = pd.Timestamp(v.get("date"))
        st = {k: x for k, x in (v.get("stances") or {}).items() if not tickers or k in tickers}
        if d >= cut and st:
            L.append(
                f"- {v.get('institution')} ({d:%d/%m/%Y}) : "
                + ", ".join(f"{k} {x:+g}".replace(".", ",") for k, x in st.items())
                + f" — {v.get('url', '')}"
            )
    return L or ["Aucune vue publiée de moins de six mois sur ces lignes."]


def data_quality(tickers: list[str], scan: pd.DataFrame, today: pd.Timestamp) -> list[str]:
    """Say what is missing instead of letting the meeting look for it: stale closes in the store and
    scanner moves too large to trust without a cross-check."""
    L = []
    for t in tickers:
        s = get(t)
        if s is None:
            L.append(f"- {t} : **aucune donnée** dans le dépôt.")
        elif (today - s.index[-1]).days >= STALE_DAYS:
            L.append(
                f"- {t} : dernière clôture au {s.index[-1]:%d/%m} : **séance(s) absente(s)**, ne pas chercher plus loin."
            )
    if not scan.empty:
        z = scan["d1"] / (scan["vol"] / np.sqrt(252))
        big = scan[(z.abs() >= 3) & scan["ticker"].isin(tickers or scan["ticker"])]
        for _, r in big.iterrows():
            L.append(
                f"- {r['ticker']} : {_n(100 * r['d1'], 1)} % le {r['date']} (plus de 3 écarts-types) : "
                "**cote à recouper** (titres, devise, ETF voisins) avant d'en tirer quoi que ce soit."
            )
    return L or ["Rien à signaler : toutes les clôtures du desk sont à jour."]


def news_lines(
    arch: pd.DataFrame, cfg: dict, desk_classes: list[str], now: pd.Timestamp, n: int = 8
) -> list[str]:
    """The desk's most important headlines of the last 24 hours (impact = relevance x |sentiment| x
    novelty x credibility x freshness, src/macro/news_scoring.py), with the class coverage of the feed."""
    from macro import news_scoring as ns

    if arch.empty:
        return ["Archive des news vide."]
    last = arch[arch["first_seen"] >= now - pd.Timedelta(hours=24)]
    if desk_classes:
        tags = {t for c in desk_classes for t in cfg.get("classes", {}).get(c, [])}
        last = last[last["tags"].map(lambda ts: bool(tags & set(ts)))]
    if last.empty:
        return [
            "Aucune news du desk sur 24 h : **classe peu couverte**, le signaler plutôt que d'en chercher."
        ]
    last = last.assign(
        impact=ns.impact(last, cfg, now=now),
        key=last["title"].str.replace(r"\s+-\s+[^-]+$", "", regex=True).str.lower().str.strip(),
    )
    last = last.sort_values("impact", ascending=False).drop_duplicates("key").head(n)
    return [
        f"- {_n(r['sentiment'], 2)} · {r['source']} · {r['title']} ({', '.join(r['tags'])}) — {r['link']}"
        for _, r in last.iterrows()
    ]


def memory_text(agent: str) -> str:
    """The analyst-written part of a member's memory (the automatic block is in the bets section)."""
    f = R / "memory" / f"{agent}.md"
    if not f.exists():
        return "_(pas de mémoire)_"
    t = f.read_text(encoding="utf-8")
    if prep.AUTO_START in t:
        t = t[: t.index(prep.AUTO_START)]
    body = [ln.replace("## ", "#### ") for ln in t.splitlines()[3:]]
    out = "\n".join(body).strip()
    while "\n\n\n" in out:
        out = out.replace("\n\n\n", "\n\n")
    return out or "_(vide)_"


def consensus_line() -> str:
    f = DASH / "consensus_check.csv"
    if not f.exists():
        return "Contrôle de consensus absent."
    c = pd.read_csv(f)
    if c.empty:
        return "Contrôle de consensus vide."
    r = c.iloc[-1]
    flag = str(r["flag"]) == "True"
    return (
        f"Dernière séance ({r['date']}) : {int(r['bets'])} paris, {int(r['risk_off'])} défensifs, "
        f"{int(r['risk_on'])} offensifs. "
        + (
            "**Alerte : 80 % ou plus du même côté.** La synthèse dit en une ligne si le desk penche pareil et pourquoi ce n'est pas un biais commun."
            if flag
            else "Pas d'alerte."
        )
    )


def main() -> int:
    today = pd.Timestamp.now(tz="UTC").tz_localize(None).normalize()
    out: dict = {"date": today.date().isoformat()}

    la, out["alerts"] = alerts(today)
    (R / "alerts").mkdir(parents=True, exist_ok=True)
    (R / "alerts" / "latest.md").write_text("\n".join(la) + "\n", encoding="utf-8")

    lc, out["analogs"] = comparable_dates()
    (R / "analogs").mkdir(parents=True, exist_ok=True)
    (R / "analogs" / "latest.md").write_text("\n".join(lc) + "\n", encoding="utf-8")

    dec = fp.read_decisions()
    up = R / "postmortems" / "upcoming"
    up.mkdir(parents=True, exist_ok=True)
    due = prep.bets_due(dec, today)
    due_ids = set(due["id"]) if not due.empty else set()
    for f in up.glob("*.md"):  # a blank sheet whose bet is no longer due goes away; an author's text stays
        if f.stem not in due_ids and not prep.bet_prep_completed(f.read_text(encoding="utf-8")):
            f.unlink()
    marks = (
        pd.read_csv(DASH / "bets_live.csv").set_index("id").to_dict("index")
        if (DASH / "bets_live.csv").exists()
        else {}
    )
    out["bets_due"] = []
    for _, d in due.iterrows():
        sheet = up / f"{d['id']}.md"
        old = sheet.read_text(encoding="utf-8") if sheet.exists() else None
        sheet.write_text(
            prep.refresh_bet_prep(old, prep.bet_prep_markdown(d, marks.get(d["id"]))), encoding="utf-8"
        )
        out["bets_due"].append(
            {"id": d["id"], "agent": d["agent"], "horizon": str(pd.Timestamp(d["horizon"]).date())}
        )

    team = yaml.safe_load((ROOT / "config" / "team.yaml").read_text(encoding="utf-8"))["teams"]
    mem = R / "memory"
    mem.mkdir(parents=True, exist_ok=True)
    for _g, members in team.items():
        for agent, meta in members.items():
            f = mem / f"{agent}.md"
            old = f.read_text(encoding="utf-8") if f.exists() else None
            f.write_text(
                prep.merge_memory(old, agent, meta.get("title", agent), prep.memory_auto_block(agent, dec)),
                encoding="utf-8",
            )

    bulletin = (
        (R / "macro" / "latest.md").read_text(encoding="utf-8")
        if (R / "macro" / "latest.md").exists()
        else ""
    )
    secs = prep.bulletin_sections(bulletin)
    scan = (
        pd.read_csv(DASH / "scan_universe.csv") if (DASH / "scan_universe.csv").exists() else pd.DataFrame()
    )
    why = pd.read_csv(DASH / "why.csv") if (DASH / "why.csv").exists() else pd.DataFrame()
    from macro import news as nw
    from macro import news_scoring as ns

    ncfg = nw.load()
    arch = ns.read_archive()
    now = pd.Timestamp.now(tz="UTC")
    hv = ROOT / "config" / "house_views.yaml"
    views = (yaml.safe_load(hv.read_text(encoding="utf-8")) or {}).get("views", []) if hv.exists() else []
    uni = yaml.safe_load((ROOT / "config" / "portfolio.yaml").read_text(encoding="utf-8"))["universe"]
    assets = {a: m for a, m in uni.items() if not m.get("synthetic")}
    day = R / "meetings" / today.date().isoformat()
    day.mkdir(parents=True, exist_ok=True)
    out["dossiers"] = []
    for desk, (keys, classes) in DESKS.items():
        members = list(team.get(desk, {}))
        slug = desk.lower().replace(",", "").replace(" ", "-").replace("é", "e").replace("è", "e")
        L = [
            f"# Dossier de réunion — {desk} — {today:%d/%m/%Y}",
            "",
            "*Préparé par GitHub sans IA. Membres : " + ", ".join(f"`{m}`" for m in members) + ". ",
            "Ce dossier suffit pour tenir la réunion : modèle, maisons, paris, consensus, mémoire des membres, "
            "qualité des données et extraits du bulletin y sont. N'ouvrir un autre fichier que pour trancher un "
            "point précis (notes calculées : docs/research/desk/<agent>.md ; alertes : docs/research/alerts/latest.md ; "
            "dates comparables : docs/research/analogs/latest.md). Ne pas recopier les tableaux dans le PV ni la "
            "synthèse : y renvoyer.*",
            "",
        ]
        tick = desk_assets(desk, classes, scan, assets)
        L += ["## Qualité des données (à lire d'abord)", "", *data_quality(tick, scan, today), ""]
        L += ["## Ce que pense le modèle (why.csv)", "", *model_lines(why, tick if classes else []), ""]
        L += [
            "## Maisons publiées (6 derniers mois)",
            "",
            *house_lines(views, tick if classes else [], today),
            "",
        ]
        L += ["## Contrôle de consensus", "", consensus_line(), ""]
        L += [
            "## News du desk (24 h, classées par impact)",
            "",
            *news_lines(arch, ncfg, DESK_NEWS.get(desk, []), now),
            "",
        ]
        mine = dec[(dec["agent"].isin(members)) & (dec["status"] == "open")] if not dec.empty else dec
        L += ["## Paris en cours du desk", ""]
        if mine.empty:
            L.append("Aucun.")
        else:
            for _, d in mine.sort_values("horizon").iterrows():
                mk = marks.get(d["id"], {})
                on = mk.get("on_side")
                L.append(
                    f"- `{d['agent']}` · échéance {pd.Timestamp(d['horizon']).date()} · p={float(d['probability']):.2f} · "
                    f"{'du bon côté' if on is True or on == 'True' else 'contre' if on is False or on == 'False' else 'n.d.'} · "
                    + (f"naïve {float(mk['naive']):.2f} · " if pd.notna(mk.get("naive")) else "")
                    + f"{d['claim']}"
                )
        due_desk = [b for b in out["bets_due"] if b["agent"] in members]
        if due_desk:
            L += [
                "",
                "Paris à échéance sous 3 jours (fiches dans docs/research/postmortems/upcoming/) : "
                + ", ".join(b["id"] for b in due_desk)
                + ".",
            ]
        if classes and not scan.empty:
            s = scan[scan["classe"].isin(classes)].sort_values("m1")
            L += [
                "",
                "## Scanner : instruments du desk (classés par 1 mois)",
                "",
                "| Code | Classe | Statut | Jour | 1 mois | Depuis le 1er janv. | Tendance |",
                "|---|---|---|---|---|---|---|",
            ]
            for _, r in pd.concat([s.head(6), s.tail(6)]).drop_duplicates("ticker").iterrows():
                L.append(
                    f"| {r['ticker']} | {r['classe']} | {r['statut']} | {_n(100 * r['d1'], 1)} % | {_n(100 * r['m1'], 1)} % | "
                    f"{_n(100 * r['ytd'], 1)} % | {_n(r['trend'], 2)} |"
                )
        L += ["", "## Mémoire des membres (partie rédigée)", ""]
        for m in members:
            L += [f"### `{m}`", "", memory_text(m), ""]
        L += ["", "## Extraits du bulletin macro", ""]
        L += [secs[k] + "\n" for k in keys if k in secs]
        (day / f"dossier-{slug}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        out["dossiers"].append(
            {
                "desk": desk,
                "members": members,
                "path": f"docs/research/meetings/{today.date()}/dossier-{slug}.md",
                "synthese": f"docs/research/meetings/{today.date()}/synthese-{slug}.md",
            }
        )

    DASH.mkdir(parents=True, exist_ok=True)
    (DASH / "evening_prep.json").write_text(
        json.dumps(_clean(out), ensure_ascii=False, indent=1, default=str, allow_nan=False), encoding="utf-8"
    )
    print(
        f"evening prep: {len(out['alerts'])} alerts, {len(out['analogs'])} analogs, {len(out['bets_due'])} bets due, "
        f"{len(out['dossiers'])} desk dossiers -> {day.relative_to(ROOT)}"
    )
    return 0


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_clean(v) for v in o]
    if isinstance(o, float) and not np.isfinite(o):
        return None
    if hasattr(o, "item") and not isinstance(o, str):
        return _clean(o.item())
    return o


if __name__ == "__main__":
    raise SystemExit(main())
