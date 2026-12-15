# Dossier de réunion — Quant et risque — 15/12/2026

*Préparé par GitHub sans IA. Membres : `quant-researcher`, `signals-researcher`, `portfolio-construction-quant`, `execution-trading-analyst`, `risk-manager`, `stress-testing-analyst`.*

## À lire aussi

- Note calculée du desk : docs/research/desk/quant-researcher.md ; mémoire : docs/research/memory/quant-researcher.md
- Note calculée du desk : docs/research/desk/signals-researcher.md ; mémoire : docs/research/memory/signals-researcher.md
- Note calculée du desk : docs/research/desk/portfolio-construction-quant.md ; mémoire : docs/research/memory/portfolio-construction-quant.md
- Note calculée du desk : docs/research/desk/execution-trading-analyst.md ; mémoire : docs/research/memory/execution-trading-analyst.md
- Note calculée du desk : docs/research/desk/risk-manager.md ; mémoire : docs/research/memory/risk-manager.md
- Note calculée du desk : docs/research/desk/stress-testing-analyst.md ; mémoire : docs/research/memory/stress-testing-analyst.md
- Mouvements inhabituels : docs/research/alerts/latest.md
- Dates comparables : docs/research/analogs/latest.md

## Paris en cours du desk

- `risk-manager` · échéance 2026-12-18 · p=0.45 · contre · AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines).
- `risk-manager` · échéance 2027-01-15 · p=0.37 · contre · SPY perd plus de 3 % d'ici le 15/01 (probabilité finale après débat). Invalidation : S&P 500 au-dessus de 7 300.
- `risk-manager` · échéance 2027-01-22 · p=0.30 · contre · HYG perd plus de 2 % d'ici le 22/01. Invalidation : OAS HY sous 3,20.
- `stress-testing-analyst` · échéance 2027-02-17 · p=0.30 · contre · SK Hynix perd encore plus de 15 % d'ici mi-février (retournement mémoire et règle d'export).
- `quant-researcher` · échéance 2027-02-17 · p=0.52 · contre · DBMF, le fonds de managed futures achetable qui bat notre version sans biais du survivant depuis 2019, finit positif d'ici mi-février.

Paris à échéance sous 3 jours (fiches dans docs/research/postmortems/upcoming/) : 2026-11-18-risk-manager-1.

## Extraits du bulletin macro

## 3. Crédit (points de base), volatilité et stress (points)

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Spread crédit IG (OAS) | 1,01 | 14/12 | +2 pb | +5 pb | +12 pb |
| Spread haut rendement (OAS) | 3,85 | 14/12 | +5 pb | +22 pb | +62 pb |
| VIX | 25,40 | 15/12 | +0,79 pt | +3,57 pt | +2,49 pt |
| VIX 3 mois | 25,06 | 14/12 | +0,84 pt | +1,26 pt | +5,00 pt |
| MOVE (volatilité des taux) | 92,60 | 15/12 | +0,24 pt | -0,91 pt | -6,19 pt |
| Conditions financières (Chicago Fed) | -0,42 | 04/12 | +0,00 pt | +0,03 pt | +0,10 pt |
| Stress financier (St. Louis Fed) | -0,45 | 04/12 | -0,31 pt | +0,07 pt | +0,43 pt |

## 4 bis. Conditions financières et spreads, replacés dans leur propre histoire

Percentile : part des observations de la fenêtre inférieures ou égales au dernier point (100 = plus haut de la fenêtre). Écart z : écart à la moyenne de la fenêtre en écarts-types. Fenêtre de 20 ans, ou toute l'histoire disponible si elle est plus courte (OAS ICE BofA : 3 ans sur FRED). Une position statistique, pas une prévision.

| Indicateur | Dernier | Date | Percentile | Écart z | Min. / max. | Depuis |
|---|---|---|---|---|---|---|
| Conditions financières (Chicago Fed, NFCI) | -0,42 | 04/12/2026 | 59 | -0,2 | -0,79 / 3,09 | 2006 |
| Stress financier (St. Louis Fed) | -0,45 | 04/12/2026 | 38 | -0,4 | -1,13 / 9,68 | 2006 |
| Impulsion des conditions financières sur la croissance (Fed, FCI-G 1 an) | -0,05 | 01/10/2026 | 72 | +0,3 | -1,61 / 2,08 | 2006 |
| Prime de risque obligataire excédentaire (Gilchrist-Zakrajšek) | -0,07 | 01/11/2026 | 53 | -0,2 | -0,95 / 3,42 | 2006 |
| Spread de crédit GZ | 1,08 | 01/11/2026 | 12 | -0,9 | 0,83 / 7,84 | 2006 |
| Probabilité de récession 12 mois (modèle EBP) | 17 % | 01/11/2026 | 53 | -0,3 | 2 % / 100 % | 2006 |
| Baa moins Treasury 10 ans | 1,60 | 11/12/2026 | 8 | -1,1 | 1,36 / 6,16 | 2006 |
| Spread IG (OAS ICE BofA) | 1,01 | 14/12/2026 | 92 | +1,5 | 0,73 / 1,21 | 2023 |
| Spread haut rendement (OAS ICE BofA) | 3,85 | 14/12/2026 | 98 | +2,5 | 2,59 / 4,61 | 2023 |
| Pente 10 ans - 3 mois | 0,47 | 14/12/2026 | 27 | -0,6 | -1,89 / 3,83 | 2006 |
| Pente 10 ans - 2 ans | 0,14 | 14/12/2026 | 16 | -0,9 | -1,08 / 2,91 | 2006 |
| Prime de terme 10 ans (ACM) | 0,54 | 14/12/2026 | 59 | +0,1 | -1,67 / 3,56 | 2006 |
| Inflation anticipée 5 ans dans 5 ans | 2,09 | 14/12/2026 | 28 | -0,4 | 0,43 / 3,05 | 2006 |
| Taux réel 10 ans | 2,78 | 14/12/2026 | 99 | +1,9 | -1,19 / 3,15 | 2006 |
| Taux hypothécaire 30 ans | 7,23 | 10/12/2026 | 99 | +1,9 | 2,65 / 7,79 | 2006 |
| VIX | 25,40 | 15/12/2026 | 83 | +0,7 | 9,14 / 82,69 | 2006 |
| MOVE | 92,60 | 15/12/2026 | 65 | +0,2 | 36,62 / 264,60 | 2006 |
| Italie - Allemagne 10 ans (BTP-Bund) | 1,20 | 01/11/2026 | 31 | -0,5 | 0,21 / 5,19 | 2006 |
| France - Allemagne 10 ans (OAT-Bund) | 1,52 | 01/11/2026 | 100 | +3,9 | 0,03 / 1,54 | 2006 |
| Espagne - Allemagne 10 ans | 0,59 | 01/11/2026 | 18 | -0,7 | 0,04 / 5,55 | 2006 |
| États-Unis - Allemagne 10 ans | 1,64 | 01/11/2026 | 61 | +0,5 | -0,80 / 2,75 | 2006 |
| États-Unis - Japon 10 ans | 2,27 | 01/12/2026 | 61 | +0,2 | 0,53 / 3,93 | 2006 |
| Haut rendement - IG (OAS) | 2,84 | 01/12/2026 | 97 | +2,5 | 1,83 / 2,85 | 2023 |

