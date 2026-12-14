"""Panels of the public dashboard site (site/, GitHub Pages): small CSV files plus a manifest.

Each panel is one file in docs/dashboard/ and one entry in docs/dashboard/panels.json that tells
the site how to draw it: `line` (first column a date, one line per other column), `table`, `bars`
(label, value) or `kpis` (label, value, fmt, note). The site reads them from the main branch, so a
refresh that commits new files updates the page without a redeploy.

Only computed results are read (the bundles of the last run_all); a panel whose bundle or key is
missing is skipped, so one failure never empties the page."""

from __future__ import annotations

import json
import logging
from collections.abc import Callable
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

log = logging.getLogger(__name__)


def _num(x) -> float | None:
    try:
        v = float(getattr(x, "value", x))
    except (TypeError, ValueError):
        return None
    return round(v, 6) if np.isfinite(v) else None


def _frame(x) -> pd.DataFrame:
    if isinstance(x, pd.Series):
        return x.to_frame()
    if isinstance(x, pd.DataFrame):
        return x
    if isinstance(x, dict):
        return pd.DataFrame({k: v for k, v in x.items() if isinstance(v, pd.Series)})
    raise TypeError(type(x).__name__)


def yoy(levels, cols: list[str]) -> pd.DataFrame:
    """Year-on-year change in % of monthly price indices (the inflation bundles keep index levels)."""
    df = _frame(levels).copy()
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()[[c for c in cols if c in df.columns]].apply(pd.to_numeric, errors="coerce")
    df = df.resample("ME").last()
    return 100 * df.pct_change(12, fill_method=None)


def series_frame(
    x, years: float | None = 20, freq: str | None = None, cols: list[str] | None = None
) -> pd.DataFrame:
    """A time-indexed frame cut to the last `years`, optionally resampled, date as first column."""
    df = _frame(x)
    df = df.copy()
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()
    if cols:
        df = df[[c for c in cols if c in df.columns]]
    df = df.apply(pd.to_numeric, errors="coerce").dropna(how="all")
    if years and len(df):
        df = df.loc[df.index[-1] - pd.DateOffset(years=int(years * 12) // 12, months=int(years * 12) % 12) :]
    if freq:
        df = df.resample(freq).last().dropna(how="all")
    elif len(df) > 1500:
        df = df.resample("W-FRI").last().dropna(how="all")
    df.index.name = "date"
    df.columns = [str(c) for c in df.columns]
    return df.round(5).reset_index()


def table_frame(x, index_name: str = "") -> pd.DataFrame:
    df = _frame(x).copy()
    df.index.name = index_name or df.index.name or "item"
    out = df.reset_index()
    for c in out.columns:
        if out[c].dtype == object:
            out[c] = out[c].map(lambda v: v if isinstance(v, (str, int, float, type(None))) else str(v))
    num = out.select_dtypes("number").columns
    out[num] = out[num].round(5)
    return out


def kpis(rows: list[tuple[str, Any, str, str]]) -> pd.DataFrame:
    """rows: (label, value, fmt, note); fmt is pct, pp (percent points), num or text."""
    return pd.DataFrame(
        [
            {"label": lab, "value": v if fmt == "text" else _num(v), "fmt": fmt, "note": note}
            for lab, v, fmt, note in rows
        ]
    )


class Site:
    """Collects panels; `add` swallows the failure of one panel and logs it."""

    def __init__(self, out: Path):
        self.out = out
        self.panels: list[dict] = []
        out.mkdir(parents=True, exist_ok=True)

    def add(
        self,
        section: str,
        pid: str,
        title: str,
        kind: str,
        make: Callable[[], pd.DataFrame],
        note: str = "",
        **opts,
    ):
        try:
            df = make()
        except Exception as exc:  # noqa: BLE001  (a missing result skips one panel only)
            log.warning("panel %s skipped: %s", pid, exc)
            return
        if df is None or len(df) == 0:
            return
        df.to_csv(self.out / f"{pid}.csv", index=False)
        self.panels.append({"section": section, "id": pid, "title": title, "kind": kind, "note": note} | opts)

    def write(self, as_of: str) -> None:
        manifest = {
            "as_of": as_of,
            "generated": pd.Timestamp.now(tz="UTC").isoformat(timespec="seconds"),
            "panels": self.panels,
        }
        (self.out / "panels.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
        )


def recent_feeds(
    out: Path, archive: Path, now: pd.Timestamp | None = None, hours: int = 72, cap: int = 400
) -> list[str]:
    """Slim copies of the scored news and the bank-research tracker for the site's live tape.

    The full archives are megabytes; the site polls these every few minutes, so only the last
    `hours` (at most `cap` rows, newest first) are kept. Needs no computed bundle."""
    now = pd.Timestamp.now(tz="UTC") if now is None else pd.Timestamp(now)
    if now.tzinfo is None:
        now = now.tz_localize("UTC")
    specs = {
        "news_recent.csv": ("news_scored.csv", ["first_seen", "published", "source", "title", "link", "tags", "sentiment", "novelty"]),
        "research_recent.csv": ("research_tracker.csv", ["first_seen", "published", "institution", "title", "link", "stances"]),
    }  # fmt: skip
    written = []
    for name, (src, cols) in specs.items():
        path = archive / src
        if not path.exists():
            continue
        df = pd.read_csv(path)
        seen = pd.to_datetime(df["first_seen"], utc=True, errors="coerce")
        keep = df[(seen > now - pd.Timedelta(hours=hours)) & (seen <= now)].assign(_t=seen)
        keep = keep.sort_values("_t", ascending=False).head(cap)
        keep[[c for c in cols if c in keep]].to_csv(out / name, index=False)
        written.append(name)
    return written


# ------------------------------------------------------------------ sections
def portfolio_panels(s: Site, b: dict) -> None:
    P = "Portefeuille"
    s.add(
        P,
        "pf_views",
        "Vues par famille de signaux (score de −1 à +1)",
        "table",
        lambda: table_frame(pd.DataFrame(b["views"]).round(4), "instrument"),
        "Black-Litterman : chaque famille (tendance, macro, régime, valeur, carry, news, comité…) donne une vue par instrument.",
    )
    s.add(
        P,
        "pf_risk_budget",
        "Budget de risque par classe d'actifs",
        "table",
        lambda: table_frame(b["risk_budget"], "classe"),
        "Part du risque ex ante et réalisée sur 3 ans.",
    )
    s.add(
        P,
        "pf_trades",
        "Ordres à passer au prochain rééquilibrage",
        "table",
        lambda: table_frame(b["trades"][b["trades"]["trade"].abs() > 5e-4], "instrument"),
    )
    s.add(
        P,
        "pf_performance",
        "Performance par période",
        "table",
        lambda: table_frame(b["performance"], "période"),
        "Modèle (backtest), 60/40 et livre papier.",
        fmt="pct",
    )
    s.add(
        P,
        "pf_calendar",
        "Rendements mensuels du modèle",
        "table",
        lambda: table_frame(b["calendar_returns"], "année"),
        fmt="pct",
    )
    s.add(
        P,
        "pf_episodes",
        "Le portefeuille actuel dans les crises passées",
        "table",
        lambda: table_frame(b["episodes"], "épisode"),
        fmt="pct",
    )
    s.add(
        P,
        "pf_forward_stress",
        "Stress prospectifs",
        "table",
        lambda: table_frame(b["forward_stress"], "scénario"),
    )
    s.add(
        P,
        "pf_fund_benchmarks",
        "Le modèle face aux fonds alternatifs",
        "table",
        lambda: table_frame(b["fund_benchmarks"], "mesure"),
        "CTA, parité de risque, multi-stratégie, hedge funds.",
    )
    s.add(
        P,
        "pf_style",
        "Expositions de style (régression)",
        "table",
        lambda: table_frame(b["style_exposures"]["loadings"], "facteur"),
    )
    s.add(
        P,
        "pf_liquidity",
        "Liquidité des positions",
        "table",
        lambda: table_frame(b["liquidity"], "instrument"),
    )
    s.add(
        P,
        "pf_tests",
        "Hypothèses pré-enregistrées du modèle",
        "table",
        lambda: table_frame(
            pd.DataFrame({k: pd.Series(v) for k, v in b["tests"].items() if isinstance(v, dict)}).T,
            "hypothèse",
        ),
    )
    s.add(
        P,
        "pf_hedge",
        "Couverture optionnelle",
        "kpis",
        lambda: kpis(
            [
                (
                    "Part couverte de l'actif",
                    b["hedge_now"].get("hedged share of NAV"),
                    "pct",
                    "puts sur actions",
                ),
                ("Prime (% de l'actif)", b["hedge_now"].get("premium (% of NAV)"), "pct", ""),
                ("VIX", b["hedge_now"].get("VIX"), "num", ""),
            ]
        ),
    )


def macro_panels(s: Site, get: Callable[[str], dict]) -> None:
    M = "Macro"
    g = get("growth")
    s.add(
        M,
        "mac_kpis",
        "Croissance, inflation, récession",
        "kpis",
        lambda: kpis(
            [
                (
                    "Nowcast PIB US (trimestre en cours, % ann.)",
                    g["nowcast"]["point"],
                    "num",
                    f"{g['nowcast']['target']}",
                ),
                (
                    "GDPNow (Atlanta Fed)",
                    g["external_nowcasts"].get("Atlanta Fed GDPNow"),
                    "num",
                    "publication de la Fed d'Atlanta",
                ),
                ("Probabilité de récession à 12 mois", g["recession"], "pct", "modèle maison, bande à 90 %"),
                ("P(inflation US > 2,5 % dans 12 mois)", get("inflation")["prob_exceed"]["p"], "pct", ""),
                (
                    "Taux Fed (moyenne du mois)",
                    get("policy")["current"]["i"],
                    "num",
                    str(get("policy")["current"]["date"])[:7],
                ),
                ("Inflation US (règle de la Fed)", get("policy")["current"]["pi"], "num", ""),
            ]
        ),
    )
    s.add(
        M,
        "mac_infl",
        "Inflation US, glissement annuel (%)",
        "line",
        lambda: series_frame(
            yoy(get("inflation")["panel"], ["headline", "core", "core_pce", "services", "goods"]), 15
        ),
    )
    s.add(
        M,
        "mac_infl_mom",
        "Dynamique de l'inflation US (taux annualisés, %)",
        "line",
        lambda: series_frame(get("inflation")["momentum"], 5),
    )
    s.add(
        M,
        "mac_ea_infl",
        "Inflation zone euro (%)",
        "line",
        lambda: series_frame(
            yoy(get("inflation_ea")["panel"], ["headline", "core", "services", "goods"]), 15
        ),
    )
    s.add(
        M,
        "mac_nowcast",
        "Nowcast du PIB US et ses nouvelles",
        "table",
        lambda: table_frame(g["weekly"], "semaine"),
    )
    s.add(
        M,
        "mac_recession",
        "Probabilité de récession à 12 mois (hors échantillon)",
        "line",
        lambda: series_frame(_recession_history(get), 28),
    )
    s.add(
        M,
        "mac_leading",
        "Indicateurs avancés de récession",
        "table",
        lambda: table_frame(get("leading")["table"], "indicateur"),
    )
    s.add(
        M,
        "mac_policy",
        "Fed : taux directeur, inflation et chômage (%)",
        "line",
        lambda: series_frame(get("policy")["panel"]["monthly"], 25, cols=["i", "pi", "u", "ustar"]),
    )
    s.add(
        M,
        "mac_regimes",
        "Régime macro US (croissance et inflation, %)",
        "line",
        lambda: series_frame(get("regimes")["history"], 30, cols=["growth", "trend", "inflation"]),
    )
    s.add(
        M,
        "mac_scenarios",
        "Scénarios macro et leurs poids",
        "table",
        lambda: pd.DataFrame(
            [
                {"scénario": v.get("label", k), "poids": get("scenarios")["base_weights"].get(k)}
                for k, v in get("scenarios")["scenarios"].items()
            ]
        ),
    )


def _recession_history(get) -> pd.DataFrame:
    """The out-of-sample recession probabilities of the leading indicators, monthly."""
    oos = get("leading")["oos"]
    cols = {}
    for name, df in oos.items():
        if isinstance(df, pd.DataFrame) and "p" in df.columns:
            d = df.set_index("date") if "date" in df.columns else df
            cols[name] = d["p"]
    return pd.DataFrame(cols)


def market_panels(s: Site, get: Callable[[str], dict]) -> None:
    K = "Marchés"
    m = get("markets")
    s.add(
        K,
        "mkt_kpis",
        "État des marchés",
        "kpis",
        lambda: kpis(
            [
                (
                    "Régime de marché",
                    m["regime_spells"]["current"],
                    "text",
                    f"depuis le {str(m['regime_spells']['since'])[:10]}",
                ),
                (
                    "Indice de stress financier",
                    m["stress"].value.dropna().iloc[-1],
                    "num",
                    "0 = calme, 1 = crise",
                ),
                ("Probabilité de récession par la courbe", m["curve_recession"], "pct", ""),
            ]
        ),
    )
    s.add(
        K,
        "mkt_dashboard",
        "Tableau des marchés",
        "table",
        lambda: table_frame(
            m["dashboard"].drop(
                columns=[c for c in ("id", "risk", "history (y)") if c in m["dashboard"].columns]
            ),
            "marché",
        ),
        "Variations en points de base pour les taux, en % pour le reste ; percentiles sur 10 ans.",
    )
    s.add(
        K,
        "mkt_stress",
        "Indice de stress financier",
        "line",
        lambda: series_frame(m["stress"].value.rename("stress"), 10),
    )
    s.add(
        K,
        "mkt_corr",
        "Corrélations entre classes d'actifs",
        "table",
        lambda: table_frame(m["correlation_table"], "paire"),
    )
    s.add(
        K,
        "mkt_yields",
        "Courbe des taux US (%)",
        "line",
        lambda: series_frame(get("curves")["yields"], 10, "W-FRI"),
    )
    s.add(
        K,
        "mkt_spreads",
        "Pentes de la courbe US (points de %)",
        "line",
        lambda: series_frame(get("curves")["spreads"], 10, "W-FRI"),
    )
    s.add(
        K,
        "mkt_positioning",
        "Positionnement des spéculateurs (CFTC)",
        "table",
        lambda: table_frame(get("positioning")["table"], "série"),
    )
    s.add(
        K,
        "mkt_forecast_book",
        "Carnet de prévisions à 13 semaines",
        "table",
        lambda: table_frame(
            get("forecast_book")["table"].drop(
                columns=[
                    c for c in ("coefficients", "signals today") if c in get("forecast_book")["table"].columns
                ]
            ),
            "variable",
        ),
    )
    s.add(
        K,
        "mkt_stress_episodes",
        "Épisodes de stress historiques",
        "table",
        lambda: table_frame(get("stress")["episodes"], "épisode"),
    )
