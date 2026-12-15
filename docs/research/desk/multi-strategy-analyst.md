# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 15/12/2026 18:48 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Global trend (in-house CTA) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.6 pt/an).

- Global trend (in-house CTA) : 1 mois +4,7 %, 12 mois +10,3 %, -0 % du plus haut, vol 14 % ; familles trend +0.7, macro -0.2, regime -0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Hedge-fund multi-strategy replication (QAI) : 1 mois -2,4 %, 12 mois +4,2 %, -5 % du plus haut, vol 9 % ; familles trend +0.3, macro -0.2, regime +0.0 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -2,0 %, 12 mois -1,8 %, -11 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,3 %, 12 mois +2,1 %, -1 % du plus haut, vol 4 % ; familles trend +0.5, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois +5,5 %, 12 mois +0,7 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +1,8 %, 12 mois -5,1 %, -7 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Global trend (in-house CTA) / short Anti-beta market neutral (BTAL) — écart de vues +1.1 pt/an, corrélation 1 an -0.00, ratio à z +0.2 sur un an .

**À surveiller / à débattre**

- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +3.9.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TREND | Global trend (in-house CTA) | +4.7% | +9.2% | +10.3% | -0.2% | +13.7% | +0.5 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +6% | +1.51 | +84% | -0.02 | -0.02 | -0.27 |
| QAI | Hedge-fund multi-strategy replication (QAI) | -2.4% | -4.0% | +4.2% | -5.4% | +8.7% | +0.4 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +7% | -1.91 | +86% | +0.36 | +0.86 | +0.07 |
| RPAR | Risk parity (RPAR) | -2.0% | -6.3% | -1.8% | -11.4% | +10.9% | +0.1 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +0% | -0.91 | +71% | +0.39 | +0.57 | +0.00 |
| MNA | Merger arbitrage (MNA) | -0.3% | +0.1% | +2.1% | -0.9% | +4.0% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -0.91 | +94% | +0.10 | +0.35 | -0.06 |
| CRISIS | Downturn protection (in-house crisis offset) | +5.5% | +3.7% | +0.7% | -2.2% | +6.8% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.87 | +96% | -0.08 | -0.25 | -0.09 |
| BTAL | Anti-beta market neutral (BTAL) | +1.8% | +9.6% | -5.1% | -7.3% | +25.8% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | +0.49 | +13% | -0.89 | -0.66 | -0.07 |
