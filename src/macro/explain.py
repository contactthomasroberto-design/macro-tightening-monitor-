"""Why the book is positioned the way it is, in a few sentences, computed without AI.

Black-Litterman's posterior is linear in the views: with Ω block-diagonal by family (the model's two
settings, diagonal or correlated within a family),

    μ − π = A⁻¹ Σ_f P_fᵀ Ω_f⁻¹ (Q_f − P_f π),   A = (τΣ)⁻¹ + Pᵀ Ω⁻¹ P,

so each family's share of the expected-return tilt is exact and the shares add up to μ − π. The
unconstrained mean-variance tilt each family asks for is (δΣ)⁻¹ μ_f. The book's actual tilt against
the 60/40 (target − equilibrium) also reflects the constraints, the volatility and tracking-error caps,
the tail hedge and trading costs: what the views do not explain is reported as such, never attributed
to a family."""

from __future__ import annotations

import numpy as np
import pandas as pd

LABELS = {
    "trend": "tendance",
    "macro": "macro",
    "regime": "régime",
    "value": "valeur",
    "carry": "portage",
    "micro": "micro",
    "house": "vues publiées",
    "committee": "comité",
    "news": "news",
    "valuation": "valorisation",
    "positioning": "positionnement",
    "earnings": "bénéfices",
}


def bl_parts(cov: pd.DataFrame, w_eq: pd.Series, views: dict[str, pd.Series], cfg: dict) -> pd.DataFrame:
    """Each view family's exact contribution to μ − π (assets × families), built like
    portfolio.black_litterman. The columns add up to the posterior minus the equilibrium."""
    m = cfg["model"]
    delta, tau, kappa = m["risk_aversion"], m["tau"], m["view_scale"]
    S = cov.to_numpy()
    pi = delta * S @ w_eq.reindex(cov.index).fillna(0.0).to_numpy()
    sig = np.sqrt(np.diag(S))
    correlated = m.get("omega") == "correlated"
    fams: list[tuple[str, np.ndarray, np.ndarray, np.ndarray]] = []  # family, P_f, Q_f, Ω_f
    for fam, sc in views.items():
        c = float(m["confidence"].get(fam, 0.0))
        if c <= 0:
            continue
        idx = [cov.index.get_loc(a) for a, s in sc.items() if a in cov.index and s == s]
        vals = [float(s) for a, s in sc.items() if a in cov.index and s == s]
        if not idx:
            continue
        P = np.zeros((len(idx), len(cov)))
        P[np.arange(len(idx)), idx] = 1.0
        Q = pi[idx] + kappa * sig[idx] * np.array(vals)
        if correlated:
            Om = tau * S[np.ix_(idx, idx)] * (1 - c) / c + np.eye(len(idx)) * 1e-10
        else:
            Om = np.diag(tau * sig[idx] ** 2 * (1 - c) / c)
        fams.append((fam, P, Q, Om))
    if not fams:
        return pd.DataFrame(index=cov.index)
    ts_inv = np.linalg.inv(tau * S)
    A = ts_inv + sum(P.T @ np.linalg.inv(Om) @ P for _, P, _, Om in fams)
    out = {fam: np.linalg.solve(A, P.T @ np.linalg.inv(Om) @ (Q - P @ pi)) for fam, P, Q, Om in fams}
    return pd.DataFrame(out, index=cov.index)


def family_tilts(parts: pd.DataFrame, cov: pd.DataFrame, delta: float) -> pd.DataFrame:
    """Unconstrained mean-variance tilt each family asks for: (δΣ)⁻¹ μ_f (weights, assets × families)."""
    if parts.empty:
        return parts
    x = np.linalg.solve(delta * cov.to_numpy(), parts.reindex(cov.index).fillna(0.0).to_numpy())
    return pd.DataFrame(x, index=cov.index, columns=parts.columns)


def drivers(
    target: pd.Series, w_eq: pd.Series, tilts: pd.DataFrame, names: dict[str, str] | None = None
) -> pd.DataFrame:
    """One row per instrument: actual tilt against the 60/40, and the share of each family among those
    pushing in the tilt's direction ('pour_*', adding to 1) or against it ('contre')."""
    names = names or {}
    idx = target.index.union(w_eq.index)
    t, e = target.reindex(idx).fillna(0.0), w_eq.reindex(idx).fillna(0.0)
    rows = []
    for a in idx:
        act = float(t[a] - e[a])
        u = tilts.loc[a] if a in tilts.index else pd.Series(dtype=float)
        sgn = 1.0 if act >= 0 else -1.0
        push = (u * sgn).clip(lower=0)
        pull = (-u * sgn).clip(lower=0)
        tot = float(push.sum())
        row = {
            "asset": a,
            "name": names.get(a, a),
            "target": float(t[a]),
            "benchmark": float(e[a]),
            "active": act,
            "views_tilt": float(u.sum()) if len(u) else 0.0,
            "against": ", ".join(LABELS.get(f, f) for f in pull[pull > 0.25 * max(tot, 1e-12)].index),
        }
        for f in tilts.columns:
            row[f"pour_{f}"] = float(push[f] / tot) if tot > 1e-9 else 0.0
        rows.append(row)
    df = pd.DataFrame(rows)
    return df.reindex(df["active"].abs().sort_values(ascending=False).index).reset_index(drop=True)


def book_shares(drv: pd.DataFrame) -> pd.Series:
    """Share of each family in the book's tilts, weighting each instrument by the size of its tilt."""
    cols = [c for c in drv.columns if c.startswith("pour_")]
    if drv.empty or not cols:
        return pd.Series(dtype=float)
    w = drv["active"].abs()
    s = drv[cols].mul(w, axis=0).sum()
    s.index = [c[5:] for c in cols]
    return (s / s.sum()).sort_values(ascending=False) if s.sum() > 0 else s


def _pt(x: float) -> str:
    return f"{100 * abs(x):.1f}".replace(".", ",")


def sentence(row: pd.Series | dict, min_share: float = 0.10) -> str:
    """'Actions américaines (SPY) : sous-pondérées de 16,4 pts contre le 60/40 (20,4 % contre 36,8 %). ...'"""
    r = dict(row)
    side = "surpondéré" if r["active"] > 0 else "sous-pondéré"
    if r["benchmark"] == 0 and r["active"] > 0:
        side = "acheté hors indice"
    elif r["benchmark"] == 0:
        side = "vendu à découvert hors indice"
    head = (
        f"{r['name']} ({r['asset']}) : {side} de {_pt(r['active'])} pts contre le 60/40 "
        f"({_pt(r['target'])} % contre {_pt(r['benchmark'])} %)."
    )
    sh = {k[5:]: v for k, v in r.items() if k.startswith("pour_") and v >= min_share}
    if not sh or abs(r["views_tilt"]) < 0.1 * abs(r["active"]) or r["views_tilt"] * r["active"] < 0:
        return (
            head + " Aucune famille de signaux ne le porte directement : l'écart vient des contraintes, "
            "du budget de risque, de la couverture ou de la diversification entre lignes corrélées."
        )
    pushed = ", ".join(
        f"{LABELS.get(k, k)} {100 * v:.0f} %" for k, v in sorted(sh.items(), key=lambda x: -x[1])
    )
    tail = f" Freiné par : {r['against']}." if r.get("against") else ""
    if abs(r["views_tilt"]) < 0.5 * abs(r["active"]):
        tail += (
            " Les signaux n'expliquent qu'une partie de l'écart ; le reste vient des contraintes et du "
            "budget de risque."
        )
    return f"{head} Porté par : {pushed}.{tail}"


def summary(drv: pd.DataFrame, shares: pd.Series, n: int = 3) -> list[str]:
    """The headline sentences: what drives the book overall, then the n largest tilts."""
    out = []
    if not shares.empty and shares.sum() > 0:
        top = [f"{LABELS.get(k, k)} {100 * v:.0f} %" for k, v in shares.items() if v >= 0.05]
        out.append(
            "Les écarts du livre contre le 60/40 sont portés par les familles de signaux suivantes : "
            + ", ".join(top)
            + "."
        )
    for _, r in drv.head(n).iterrows():
        out.append(sentence(r))
    return out
