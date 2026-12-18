# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 18/12/2026 21:59 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.4 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.6 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois +0,7 %, 12 mois +5,8 %, -4 % du plus haut, vol 9 % ; familles trend +0.3, macro -0.2, regime +0.1 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +2,1 %, 12 mois +6,7 %, -1 % du plus haut, vol 10 % ; familles trend +0.6, macro -0.2, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -0,3 %, 12 mois -2,0 %, -11 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,2 %, 12 mois +1,9 %, -1 % du plus haut, vol 4 % ; familles trend +0.5, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois +2,7 %, 12 mois -0,9 %, -4 % du plus haut, vol 8 % ; familles trend -0.3, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,6 %, 12 mois -10,3 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.0 pt/an, corrélation 1 an -0.82, ratio à z -0.1 sur un an (pas encore dans les prix).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | +0.7% | -3.0% | +5.8% | -4.0% | +8.9% | +0.4 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +5% | +0.06 | +88% | +0.36 | +0.86 | +0.07 |
| TREND | Global trend (in-house CTA) | +2.1% | +4.7% | +6.7% | -0.5% | +9.9% | +0.3 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +3% | +0.84 | +92% | -0.01 | -0.01 | -0.28 |
| RPAR | Risk parity (RPAR) | -0.3% | -6.5% | -2.0% | -11.3% | +10.6% | +0.1 | positive | +33.3% |  | 0 | +0.0% | +0.0% | -1% | -0.32 | +71% | +0.39 | +0.57 | -0.01 |
| MNA | Merger arbitrage (MNA) | -0.2% | -0.6% | +1.9% | -0.9% | +4.0% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -0.81 | +94% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | +2.7% | +2.1% | -0.9% | -4.0% | +7.6% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +1.74 | +91% | -0.09 | -0.27 | -0.18 |
| BTAL | Anti-beta market neutral (BTAL) | -4.6% | +8.3% | -10.3% | -11.1% | +26.3% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -7% | -0.80 | +11% | -0.89 | -0.66 | -0.08 |
