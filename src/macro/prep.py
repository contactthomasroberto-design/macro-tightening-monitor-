"""Evening preparation computed by GitHub without AI, for the desk meetings (19h) and the committee:

- unusual moves of the day (daily change against its own one-year distribution);
- comparable dates: past months whose macro state was closest to today's, and what followed;
- bets close to their horizon, prepared with their numbers for their author;
- the automatic part of each analyst's memory (open and scored bets), the rest kept as the analyst wrote it;
- one dossier per desk, gathering what concerns it.

Pure functions; scripts/evening_prep.py reads the data and writes the files.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

AUTO_START = "<!-- auto:start (GitHub, ne pas modifier) -->"
AUTO_END = "<!-- auto:end -->"


# ------------------------------------------------------------------------------------ unusual moves
def unusual_moves(
    series: dict[str, tuple[pd.Series, str, bool]],
    z_min: float = 2.0,
    window: int = 252,
    max_age_days: int = 4,
    today: pd.Timestamp | None = None,
) -> pd.DataFrame:
    """series: id -> (daily series, label, pct). The last daily change (percent for a price, difference
    for a rate or a spread) against the standard deviation of the previous `window` daily changes.
    Only changes at most `max_age_days` old count (a stale series raises nothing)."""
    rows = []
    for sid, (s, label, pct) in series.items():
        s = s.dropna()
        if len(s) < 60:
            continue
        if today is not None and (today - s.index[-1]).days > max_age_days:
            continue
        d = s.pct_change() if pct else s.diff()
        d = d.replace([np.inf, -np.inf], np.nan).dropna()
        hist = d.iloc[-window - 1 : -1]
        sd = hist.std()
        if not sd or not np.isfinite(sd):
            continue
        z = float((d.iloc[-1] - hist.mean()) / sd)
        if abs(z) >= z_min:
            rows.append(
                {
                    "id": sid,
                    "label": label,
                    "date": s.index[-1],
                    "last": float(s.iloc[-1]),
                    "change": float(d.iloc[-1]),
                    "pct": pct,
                    "z": z,
                }
            )
    df = pd.DataFrame(rows)
    return df.reindex(df["z"].abs().sort_values(ascending=False).index) if not df.empty else df


# ------------------------------------------------------------------------------------ comparable dates
def state_matrix(features: dict[str, pd.Series]) -> pd.DataFrame:
    """Monthly macro state: each feature at month end, standardised over its whole history."""
    m = pd.DataFrame({k: v.resample("MS").last() for k, v in features.items()})
    m = m.ffill(limit=2).dropna()
    return (m - m.mean()) / m.std()


def analogs(
    state: pd.DataFrame, n: int = 5, exclude_months: int = 24, min_gap_months: int = 6
) -> pd.DataFrame:
    """The `n` past months closest to the last one (Euclidean distance on the standardised state),
    excluding the last `exclude_months` and keeping analogs at least `min_gap_months` apart."""
    if len(state) <= exclude_months + 12:
        return pd.DataFrame()
    now = state.iloc[-1]
    past = state.iloc[:-exclude_months]
    dist = np.sqrt(((past - now) ** 2).sum(axis=1)).sort_values()
    picked: list[pd.Timestamp] = []
    for t in dist.index:
        if all(abs((t - p).days) >= 30 * min_gap_months for p in picked):
            picked.append(t)
        if len(picked) == n:
            break
    return pd.DataFrame({"date": picked, "distance": [float(dist[t]) for t in picked]})


def what_followed(
    dates: list[pd.Timestamp],
    outcomes: dict[str, tuple[pd.Series, bool]],
    horizons: tuple[int, ...] = (3, 6, 12),
) -> pd.DataFrame:
    """For each analog date, the change of each outcome over the next `horizons` months (percent for a
    price, difference for a rate or a spread). Missing when the future is not known yet."""
    rows = []
    for t in dates:
        row: dict = {"date": t}
        for name, (s, pct) in outcomes.items():
            m = s.dropna().resample("MS").last()
            if t not in m.index:
                continue
            for h in horizons:
                t2 = t + pd.DateOffset(months=h)
                if t2 in m.index:
                    a, b = float(m[t]), float(m[t2])
                    row[f"{name} {h}m"] = (b / a - 1) if pct else (b - a)
        rows.append(row)
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------------ bets near horizon
def bets_due(dec: pd.DataFrame, today: pd.Timestamp, days: int = 3) -> pd.DataFrame:
    if dec.empty:
        return dec
    h = pd.to_datetime(dec["horizon"])
    return dec[(dec["status"] == "open") & (h >= today) & (h <= today + pd.Timedelta(days=days))]


def bet_prep_markdown(d: pd.Series | dict, mark: dict | None) -> str:
    """Pre-filled sheet for a bet reaching its horizon within a few days: the claim, the numbers today,
    and the questions its author answers before the horizon."""
    now = "n.d."
    side = "n.d."
    if mark and mark.get("now") is not None and mark["now"] == mark["now"]:
        v = mark["now"]
        now = f"{100 * v:+.2f} %" if d["metric"] == "return" else f"{v:.2f}"
        side = "du bon côté" if mark.get("on_side") else "contre le pari"
    thr = (
        f"{100 * float(d['threshold']):+.2f} %" if d["metric"] == "return" else f"{float(d['threshold']):.2f}"
    )
    return "\n".join(
        [
            f"# Pari bientôt à échéance : {d['id']}",
            "",
            f"*Préparé par GitHub (scripts/evening_prep.py). À compléter par `{d['agent']}` en réunion de desk.*",
            "",
            f"- **Pari** : {d['claim']}",
            f"- **Cible** : `{d['target']}` ({'rendement depuis le ' + str(pd.Timestamp(d['date']).date()) if d['metric'] == 'return' else 'niveau'}), "
            f"{'au-dessus de' if d['direction'] == 'above' else 'en dessous de'} {thr}",
            f"- **Probabilité annoncée** : {100 * float(d['probability']):.0f} %",
            f"- **Échéance** : {pd.Timestamp(d['horizon']).date()}",
            f"- **Aujourd'hui** : {now} ({side})",
            "",
            "## À compléter par l'auteur",
            "",
            "1. La thèse tient-elle encore, pour les raisons annoncées ?",
            "2. L'invalidation a-t-elle été touchée ?",
            "3. Avec ce qu'on sait aujourd'hui, quelle probabilité donnerais-tu ? (le pari enregistré ne change pas)",
            "4. Leçon provisoire.",
            "",
        ]
    )


AUTHOR_HEADER = "## À compléter par l'auteur"
_TEMPLATE_QUESTIONS = {
    "1. La thèse tient-elle encore, pour les raisons annoncées ?",
    "2. L'invalidation a-t-elle été touchée ?",
    "3. Avec ce qu'on sait aujourd'hui, quelle probabilité donnerais-tu ? (le pari enregistré ne change pas)",
    "4. Leçon provisoire.",
}


def bet_prep_completed(text: str) -> bool:
    """True when the author wrote something in a bet sheet: its author section holds a line other than
    the template's four questions (or the section header itself is gone)."""
    if AUTHOR_HEADER not in text:
        return bool(text.strip())
    tail = text.split(AUTHOR_HEADER, 1)[1]
    return any(ln.strip() and ln.strip() not in _TEMPLATE_QUESTIONS for ln in tail.splitlines())


def refresh_bet_prep(old: str | None, new: str) -> str:
    """The sheet to write: `new` when there is no sheet or it is still blank; otherwise the refreshed
    GitHub header of `new` followed by the author's text from `old`, never overwritten."""
    if not old or not bet_prep_completed(old):
        return new
    if AUTHOR_HEADER not in old:
        return old
    return new.split(AUTHOR_HEADER, 1)[0] + AUTHOR_HEADER + old.split(AUTHOR_HEADER, 1)[1]


# ------------------------------------------------------------------------------------ analyst memory
def memory_auto_block(agent: str, dec: pd.DataFrame) -> str:
    mine = dec[dec["agent"] == agent] if not dec.empty else dec
    L = [AUTO_START, "", "## Mes paris (mis à jour par GitHub)", ""]
    if mine.empty:
        L.append("Aucun pari enregistré.")
    else:
        op = mine[mine["status"] == "open"]
        rs = mine[mine["status"] == "resolved"]
        L.append(
            f"{len(op)} en cours, {len(rs)} notés"
            + (
                f" ; score de Brier {((rs['probability'].astype(float) - rs['outcome'].astype(float)) ** 2).mean():.3f}"
                if len(rs)
                else ""
            )
            + "."
        )
        L.append("")
        for _, d in mine.sort_values("horizon").iterrows():
            res = (
                "en cours"
                if d["status"] == "open"
                else (
                    "gagné"
                    if str(d["outcome"]) in ("1", "1.0", "True")
                    else "perdu"
                    if d["status"] == "resolved"
                    else d["status"]
                )
            )
            L.append(
                f"- {pd.Timestamp(d['date']).date()} → {pd.Timestamp(d['horizon']).date()} · p={float(d['probability']):.2f} · **{res}** · {d['claim']}"
            )
    L += ["", AUTO_END]
    return "\n".join(L)


def merge_memory(existing: str | None, agent: str, title: str, auto: str) -> str:
    """Replace the automatic block, keep everything the analyst wrote."""
    if existing and AUTO_START in existing and AUTO_END in existing:
        a = existing.index(AUTO_START)
        b = existing.index(AUTO_END) + len(AUTO_END)
        return existing[:a] + auto + existing[b:]
    head = existing or "\n".join(
        [
            f"# Mémoire — {title} (`{agent}`)",
            "",
            "Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est "
            "réécrit par GitHub.",
            "",
            "## Thèses ouvertes",
            "",
            "_(thèse, date, ce qui la ferait abandonner)_",
            "",
            "## Erreurs passées et leçons",
            "",
            "_(date, erreur, leçon)_",
            "",
            "## Sources fiables et pièges",
            "",
            "",
            "",
        ]
    )
    return head.rstrip() + "\n\n" + auto + "\n"


# ------------------------------------------------------------------------------------ desk dossiers
def bulletin_sections(md: str) -> dict[str, str]:
    """'## 4 bis. Title' -> {'4 bis': section text}."""
    out: dict[str, str] = {}
    key, buf = None, []
    for line in md.splitlines():
        if line.startswith("## "):
            if key:
                out[key] = "\n".join(buf).strip()
            key = line[3:].split(".")[0].strip()
            buf = [line]
        elif key:
            buf.append(line)
    if key:
        out[key] = "\n".join(buf).strip()
    return out
