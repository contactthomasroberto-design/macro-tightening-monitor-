# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 31/12/2026 18:33 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.9 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois -3,2 %, 12 mois +2,5 %, -7 % du plus haut, vol 10 % ; familles trend +0.6, macro -0.2, regime +0.0 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +1,9 %, 12 mois +5,3 %, -0 % du plus haut, vol 9 % ; familles trend +0.6, macro -0.2, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -3,4 %, 12 mois -4,6 %, -14 % du plus haut, vol 10 % ; familles trend -0.1, macro -0.2, regime +0.4 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,3 %, 12 mois +2,5 %, -1 % du plus haut, vol 4 % ; familles trend +0.7, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois -0,3 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -1,9 %, 12 mois -10,6 %, -11 % du plus haut, vol 29 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.4 pt/an, corrélation 1 an -0.71, ratio à z -0.4 sur un an (pas encore dans les prix).

**À surveiller / à débattre**

- Hedge-fund multi-strategy replication (QAI) : mouvement d'un mois à z -2.4.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | -3.2% | -5.2% | +2.5% | -6.6% | +10.1% | +0.5 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +6% | -2.37 | +83% | +0.36 | +0.85 | +0.00 |
| TREND | Global trend (in-house CTA) | +1.9% | +1.9% | +5.3% | -0.2% | +9.5% | +0.3 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +4% | +0.74 | +92% | -0.01 | -0.02 | -0.27 |
| RPAR | Risk parity (RPAR) | -3.4% | -5.0% | -4.6% | -13.6% | +10.5% | +0.2 | positive | +33.3% |  | 0 | +0.0% | +0.0% | -2% | -1.41 | +68% | +0.39 | +0.58 | +0.00 |
| MNA | Merger arbitrage (MNA) | -0.3% | -0.5% | +2.5% | -0.9% | +4.1% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +3% | -0.96 | +94% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | -0.3% | -0.0% | -4.2% | -6.7% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | -0.43 | +75% | -0.09 | -0.26 | -0.15 |
| BTAL | Anti-beta market neutral (BTAL) | -1.9% | +7.1% | -10.6% | -11.5% | +28.5% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -9% | -0.29 | +11% | -0.88 | -0.66 | -0.00 |
