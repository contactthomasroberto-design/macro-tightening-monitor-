# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 15/12/2026 17:05 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Global trend (in-house CTA) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.6 pt/an).

- Global trend (in-house CTA) : 1 mois +5,0 %, 12 mois +10,7 %, +0 % du plus haut, vol 14 % ; familles trend +0.7, macro -0.2, regime -0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Hedge-fund multi-strategy replication (QAI) : 1 mois -2,4 %, 12 mois +4,2 %, -5 % du plus haut, vol 9 % ; familles trend +0.3, macro -0.2, regime +0.0 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -2,0 %, 12 mois -1,8 %, -11 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,1 %, 12 mois +2,3 %, -1 % du plus haut, vol 4 % ; familles trend +0.5, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois +5,2 %, 12 mois +0,5 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +1,5 %, 12 mois -5,4 %, -8 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Global trend (in-house CTA) / short Anti-beta market neutral (BTAL) — écart de vues +1.1 pt/an, corrélation 1 an -0.01, ratio à z +0.3 sur un an .

**À surveiller / à débattre**

- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +3.7.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TREND | Global trend (in-house CTA) | +5.0% | +9.5% | +10.7% | +0.0% | +13.7% | +0.5 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +6% | +1.61 | +85% | -0.02 | -0.03 | -0.28 |
| QAI | Hedge-fund multi-strategy replication (QAI) | -2.4% | -4.0% | +4.2% | -5.4% | +8.7% | +0.4 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +7% | -1.92 | +86% | +0.36 | +0.86 | +0.07 |
| RPAR | Risk parity (RPAR) | -2.0% | -6.3% | -1.8% | -11.4% | +10.9% | +0.1 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +0% | -0.91 | +71% | +0.39 | +0.57 | +0.00 |
| MNA | Merger arbitrage (MNA) | -0.1% | +0.2% | +2.3% | -0.7% | +4.0% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -0.72 | +96% | +0.10 | +0.35 | -0.06 |
| CRISIS | Downturn protection (in-house crisis offset) | +5.2% | +3.4% | +0.5% | -2.4% | +6.8% | -0.1 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.70 | +96% | -0.08 | -0.25 | -0.09 |
| BTAL | Anti-beta market neutral (BTAL) | +1.5% | +9.2% | -5.4% | -7.6% | +25.9% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | +0.43 | +13% | -0.89 | -0.66 | -0.08 |
