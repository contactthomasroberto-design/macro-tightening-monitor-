"""Evening preparation, computed by GitHub without AI (macro.prep), for the 19h desk meetings and the
committee. Run by the refresh workflow after the bulletin, the scanner and process_controls.

Writes:
- docs/research/alerts/latest.md            unusual moves of the day (|z| >= 2 on the daily change)
- docs/research/analogs/latest.md           past months closest to today's macro state, and what followed
- docs/research/postmortems/upcoming/*.md   bets reaching their horizon within 3 days, prepared
- docs/research/memory/<agent>.md           automatic block of each analyst's memory (the rest is kept)
- docs/research/meetings/<date>/dossier-<desk>.md  one dossier per desk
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
    for f in up.glob("*.md"):  # a sheet whose bet is no longer due goes away
        f.unlink()
    due = prep.bets_due(dec, today)
    marks = (
        pd.read_csv(DASH / "bets_live.csv").set_index("id").to_dict("index")
        if (DASH / "bets_live.csv").exists()
        else {}
    )
    out["bets_due"] = []
    for _, d in due.iterrows():
        (up / f"{d['id']}.md").write_text(prep.bet_prep_markdown(d, marks.get(d["id"])), encoding="utf-8")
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
    day = R / "meetings" / today.date().isoformat()
    day.mkdir(parents=True, exist_ok=True)
    out["dossiers"] = []
    for desk, (keys, classes) in DESKS.items():
        members = list(team.get(desk, {}))
        slug = desk.lower().replace(",", "").replace(" ", "-").replace("é", "e").replace("è", "e")
        L = [
            f"# Dossier de réunion — {desk} — {today:%d/%m/%Y}",
            "",
            "*Préparé par GitHub sans IA. Membres : " + ", ".join(f"`{m}`" for m in members) + ".*",
            "",
            "## À lire aussi",
            "",
            *[
                f"- Note calculée du desk : docs/research/desk/{m}.md ; mémoire : docs/research/memory/{m}.md"
                for m in members
            ],
            "- Mouvements inhabituels : docs/research/alerts/latest.md",
            "- Dates comparables : docs/research/analogs/latest.md",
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
                    f"{'du bon côté' if on is True or on == 'True' else 'contre' if on is False or on == 'False' else 'n.d.'} · {d['claim']}"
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
