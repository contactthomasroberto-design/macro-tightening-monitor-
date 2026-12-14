"""Tonight's agenda, computed by GitHub without AI tokens: which analysts the evening session runs.

The lean setup runs one Claude session a day. Instead of every analyst every day, the desk's own
evidence picks the few whose markets need judgement tonight:

- points to debate the desk raised in their coverage (abnormal moves, conflicts with published views),
  capped so one busy market cannot take every seat;
- their own open bets that fall due within a week (they must defend or update them);
- how long since they last sat on the committee, so no market goes unread for long.

The CIO and the risk manager always sit, and so does at least one strategy desk (trend, volatility
or hedge-fund strategies). On Fridays the full weekly committee meets: every analyst,
the quants and the strategy review. The selection is a rule on computed inputs, not an opinion."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .config import ROOT

AGENDA_MD = ROOT / "docs" / "research" / "agenda.md"
AGENDA_JSON = ROOT / "archive" / "agenda.json"
HISTORY = ROOT / "archive" / "agenda_log.csv"

ANALYSTS = (
    "macro-strategist",
    "us-economist",
    "central-bank-watcher",
    "us-equity-analyst",
    "europe-analyst",
    "japan-asia-analyst",
    "emerging-markets-analyst",
    "semis-tech-analyst",
    "energy-commodities-analyst",
    "oil-gas-analyst",
    "metals-analyst",
    "financials-analyst",
    "defense-industrials-analyst",
    "rates-credit-analyst",
    "high-yield-credit-analyst",
    "em-debt-analyst",
    "fx-strategist",
    "cta-trend-strategist",
    "volatility-tail-strategist",
    "multi-strategy-analyst",
)
ALWAYS = ("chief-investment-officer", "risk-manager")
STRATEGY = ("cta-trend-strategist", "volatility-tail-strategist", "multi-strategy-analyst")
WEEKLY = ("quant-researcher", "signals-researcher", "portfolio-construction-quant", "stress-testing-analyst")
FULL_DAY = 4  # Friday (Monday = 0)
SEATS = 5
WATCH_CAP = 4  # at most this many points count per analyst
DUE_DAYS = 7


def score(
    watch: dict[str, list[str]],
    bets: pd.DataFrame,
    history: pd.DataFrame,
    today: pd.Timestamp,
) -> pd.DataFrame:
    """One row per analyst: points, bets due, days since last seat, score and the reasons, best first."""
    today = pd.Timestamp(today).normalize()
    due = pd.DataFrame(columns=["agent", "target", "horizon"])
    if not bets.empty:
        b = bets.copy()
        b["horizon"] = pd.to_datetime(b["horizon"], errors="coerce")
        open_ = b["status"].astype(str).eq("open") if "status" in b else True
        due = b[open_ & b["horizon"].between(today, today + pd.Timedelta(days=DUE_DAYS))]
    last = {}
    if not history.empty:
        h = history.assign(date=pd.to_datetime(history["date"]))
        h = h[h["date"] < today]  # today's earlier refreshes must not count as a seat already taken
        last = h.groupby("agent")["date"].max().to_dict()
    rows = []
    for a in ANALYSTS:
        pts = watch.get(a, [])
        mine = due[due["agent"] == a]
        idle = (today - last[a]).days if a in last else 14
        s = min(len(pts), WATCH_CAP) + 2 * len(mine) + min(idle, 14) / 7
        reasons = [f"desk : {p}" for p in pts[:WATCH_CAP]]
        reasons += [f"pari sur {r.target} à échéance le {r.horizon:%d/%m}" for r in mine.itertuples()]
        if idle >= 7:
            reasons.append(f"pas au comité depuis {idle} jours" if a in last else "jamais au comité")
        rows.append(
            {
                "agent": a,
                "points": len(pts),
                "bets_due": len(mine),
                "idle_days": idle,
                "score": s,
                "reasons": reasons,
            }
        )
    return pd.DataFrame(rows).sort_values(["score", "points"], ascending=False).reset_index(drop=True)


def select(table: pd.DataFrame, today: pd.Timestamp, seats: int = SEATS) -> dict:
    """Who sits tonight. Fridays: the full weekly committee."""
    full = pd.Timestamp(today).weekday() == FULL_DAY
    picked = list(table["agent"]) if full else list(table[table["score"] > 0]["agent"].head(seats))
    if not full and picked and not set(picked) & set(STRATEGY):
        # a strategy desk sits every evening: the trend, volatility and hedge-fund strategies are part of the book
        picked[-1] = next(a for a in table["agent"] if a in STRATEGY)
    return {
        "date": pd.Timestamp(today).date().isoformat(),
        "mode": "comité complet (hebdomadaire)" if full else "séance courte",
        "analysts": picked,
        "always": list(ALWAYS),
        "quants": list(WEEKLY) if full else [],
        "debates": 4 if full else 2,
        "strategy_review": full,
    }


def markdown(plan: dict, table: pd.DataFrame) -> str:
    out = [
        f"# Ordre du jour du comité — {pd.Timestamp(plan['date']):%d/%m/%Y}",
        "",
        f"**Mode : {plan['mode']}.** Calculé par GitHub, sans IA, à partir du desk, des paris en cours et du "
        "temps écoulé depuis le dernier passage de chaque analyste (src/macro/agenda.py).",
        "",
        f"- Siègent : {', '.join(f'`{a}`' for a in plan['always'] + plan['analysts'] + plan['quants'])}",
        f"- Débats : {plan['debates']} sujets au plus ; revue de stratégie : {'oui' if plan['strategy_review'] else 'non (vendredi)'}",
        "",
        "## Dossier de chaque analyste retenu",
        "",
    ]
    t = table.set_index("agent")
    for a in plan["analysts"]:
        r = t.loc[a]
        out += [
            f"### `{a}` — score {r['score']:.1f}",
            "",
            f"Note du desk : [docs/research/desk/{a}.md](desk/{a}.md)",
            "",
        ]
        out += [f"- {x}" for x in r["reasons"]] or ["- (siège au comité complet)"]
        out.append("")
    out += [
        "## Classement complet",
        "",
        "| Analyste | Points du desk | Paris à échéance | Jours sans comité | Score |",
        "|---|---|---|---|---|",
    ]
    out += [
        f"| `{r.agent}` | {r.points} | {r.bets_due} | {r.idle_days} | {r.score:.1f} |"
        for r in table.itertuples()
    ]
    return "\n".join(out) + "\n"


def write(
    plan: dict, table: pd.DataFrame, md: Path = AGENDA_MD, js: Path = AGENDA_JSON, hist: Path = HISTORY
) -> None:
    md.parent.mkdir(parents=True, exist_ok=True)
    md.write_text(markdown(plan, table), encoding="utf-8")
    js.write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    old = read_history(hist)
    new = pd.DataFrame({"date": plan["date"], "agent": plan["analysts"]})
    if not old.empty:
        old = old[old["date"].astype(str) != plan["date"]]
    pd.concat([old, new]).to_csv(hist, index=False)


def read_history(path: Path = HISTORY) -> pd.DataFrame:
    return pd.read_csv(path) if path.exists() else pd.DataFrame(columns=["date", "agent"])
