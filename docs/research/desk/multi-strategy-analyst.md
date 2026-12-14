# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 14/12/2026 15:33 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Global trend (in-house CTA) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.7 pt/an).

- Global trend (in-house CTA) : 1 mois +5,0 %, 12 mois +10,7 %, +0 % du plus haut, vol 14 % ; familles trend +0.7, macro -0.2, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Hedge-fund multi-strategy replication (QAI) : 1 mois -1,6 %, 12 mois +4,9 %, -5 % du plus haut, vol 9 % ; familles trend +0.3, macro -0.2, regime +0.1 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -1,7 %, 12 mois -1,2 %, -11 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,3 %, 12 mois +2,1 %, -1 % du plus haut, vol 4 % ; familles trend +0.5, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois +5,2 %, 12 mois -0,1 %, -3 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +1,6 %, 12 mois -5,3 %, -8 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Global trend (in-house CTA) / short Anti-beta market neutral (BTAL) — écart de vues +1.2 pt/an, corrélation 1 an -0.01, ratio à z +0.2 sur un an .

**À surveiller / à débattre**

- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +3.7.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TREND | Global trend (in-house CTA) | +5.0% | +9.4% | +10.7% | +0.0% | +13.6% | +0.5 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +6% | +1.61 | +82% | -0.02 | -0.02 | -0.25 |
| QAI | Hedge-fund multi-strategy replication (QAI) | -1.6% | -2.9% | +4.9% | -4.6% | +8.6% | +0.4 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +6% | -1.42 | +87% | +0.36 | +0.86 | +0.07 |
| RPAR | Risk parity (RPAR) | -1.7% | -4.5% | -1.2% | -10.7% | +10.9% | +0.2 | positive | +33.3% |  | 0 | +0.0% | +0.0% | -0% | -0.82 | +73% | +0.39 | +0.57 | -0.00 |
| MNA | Merger arbitrage (MNA) | -0.3% | -0.2% | +2.1% | -0.9% | +4.0% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -0.95 | +94% | +0.10 | +0.35 | -0.07 |
| CRISIS | Downturn protection (in-house crisis offset) | +5.2% | +2.7% | -0.1% | -3.1% | +6.7% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | +3.71 | +94% | -0.08 | -0.25 | -0.08 |
| BTAL | Anti-beta market neutral (BTAL) | +1.6% | +7.9% | -5.3% | -8.0% | +25.8% | -0.7 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +0.45 | +13% | -0.89 | -0.66 | -0.08 |
