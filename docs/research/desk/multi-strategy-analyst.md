# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 31/12/2026 17:06 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.9 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois -3,0 %, 12 mois +2,7 %, -6 % du plus haut, vol 10 % ; familles trend +0.6, macro -0.2, regime +0.0 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +1,9 %, 12 mois +5,3 %, -0 % du plus haut, vol 9 % ; familles trend +0.6, macro -0.2, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -3,3 %, 12 mois -4,4 %, -13 % du plus haut, vol 10 % ; familles trend -0.1, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,3 %, 12 mois +2,6 %, -1 % du plus haut, vol 4 % ; familles trend +0.7, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois -0,3 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -2,2 %, 12 mois -10,8 %, -12 % du plus haut, vol 28 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.4 pt/an, corrélation 1 an -0.71, ratio à z -0.4 sur un an (pas encore dans les prix).

**À surveiller / à débattre**

- Hedge-fund multi-strategy replication (QAI) : mouvement d'un mois à z -2.3.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | -3.0% | -5.1% | +2.7% | -6.5% | +10.1% | +0.5 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +6% | -2.29 | +83% | +0.36 | +0.85 | +0.00 |
| TREND | Global trend (in-house CTA) | +1.9% | +1.9% | +5.3% | -0.2% | +9.5% | +0.3 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +4% | +0.72 | +92% | -0.01 | -0.02 | -0.27 |
| RPAR | Risk parity (RPAR) | -3.3% | -4.8% | -4.4% | -13.5% | +10.5% | +0.2 | positive | +33.3% |  | 0 | +0.0% | +0.0% | -2% | -1.36 | +68% | +0.39 | +0.58 | +0.00 |
| MNA | Merger arbitrage (MNA) | -0.3% | -0.5% | +2.6% | -0.8% | +4.1% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +3% | -0.91 | +94% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | -0.3% | +0.0% | -4.2% | -6.7% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | -0.41 | +75% | -0.09 | -0.26 | -0.16 |
| BTAL | Anti-beta market neutral (BTAL) | -2.2% | +6.9% | -10.8% | -11.7% | +28.5% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -9% | -0.33 | +10% | -0.88 | -0.66 | -0.00 |
