# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 15/12/2026 23:17 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Global trend (in-house CTA) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.6 pt/an).

- Global trend (in-house CTA) : 1 mois +5,1 %, 12 mois +10,8 %, +0 % du plus haut, vol 14 % ; familles trend +0.7, macro -0.2, regime -0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Hedge-fund multi-strategy replication (QAI) : 1 mois -2,7 %, 12 mois +3,9 %, -6 % du plus haut, vol 9 % ; familles trend +0.3, macro -0.2, regime +0.0 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -2,3 %, 12 mois -2,1 %, -12 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,7 %, 12 mois +1,7 %, -1 % du plus haut, vol 4 % ; familles trend +0.5, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois +5,6 %, 12 mois +0,8 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +2,0 %, 12 mois -5,0 %, -7 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Global trend (in-house CTA) / short Anti-beta market neutral (BTAL) — écart de vues +1.1 pt/an, corrélation 1 an -0.01, ratio à z +0.2 sur un an .

**À surveiller / à débattre**

- Hedge-fund multi-strategy replication (QAI) : mouvement d'un mois à z -2.1.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +4.0.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TREND | Global trend (in-house CTA) | +5.1% | +9.7% | +10.8% | +0.0% | +13.7% | +0.5 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +6% | +1.65 | +85% | -0.02 | -0.03 | -0.27 |
| QAI | Hedge-fund multi-strategy replication (QAI) | -2.7% | -4.3% | +3.9% | -5.7% | +8.7% | +0.4 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +7% | -2.11 | +85% | +0.36 | +0.86 | +0.07 |
| RPAR | Risk parity (RPAR) | -2.3% | -6.6% | -2.1% | -11.7% | +11.0% | +0.1 | positive | +33.3% |  | 0 | +0.0% | +0.0% | +0% | -1.03 | +70% | +0.39 | +0.57 | +0.01 |
| MNA | Merger arbitrage (MNA) | -0.7% | -0.4% | +1.7% | -1.3% | +4.1% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -1.39 | +92% | +0.10 | +0.35 | -0.05 |
| CRISIS | Downturn protection (in-house crisis offset) | +5.6% | +3.8% | +0.8% | -2.1% | +6.8% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.95 | +96% | -0.08 | -0.25 | -0.09 |
| BTAL | Anti-beta market neutral (BTAL) | +2.0% | +9.7% | -5.0% | -7.2% | +25.8% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | +0.51 | +13% | -0.89 | -0.66 | -0.07 |
