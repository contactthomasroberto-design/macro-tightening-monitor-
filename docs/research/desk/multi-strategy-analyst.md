# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 21/12/2026 23:35 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.9 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois +1,4 %, 12 mois +5,5 %, -4 % du plus haut, vol 9 % ; familles trend +0.5, macro -0.3, regime +0.1 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +1,6 %, 12 mois +5,7 %, -1 % du plus haut, vol 10 % ; familles trend +0.4, macro -0.3, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois +0,6 %, 12 mois -1,7 %, -11 % du plus haut, vol 11 % ; familles trend -0.2, macro -0.3, regime +0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois +0,2 %, 12 mois +2,1 %, -1 % du plus haut, vol 4 % ; familles trend +0.7, macro -0.3, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois -1,1 %, 12 mois -3,5 %, -7 % du plus haut, vol 9 % ; familles trend -0.4, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -5,0 %, 12 mois -9,4 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.4 pt/an, corrélation 1 an -0.82, ratio à z -0.1 sur un an (pas encore dans les prix).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | +1.4% | -2.6% | +5.5% | -3.8% | +8.9% | +0.5 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +5% | +0.50 | +88% | +0.36 | +0.86 | +0.07 |
| TREND | Global trend (in-house CTA) | +1.6% | +3.1% | +5.7% | -1.1% | +9.6% | +0.2 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +4% | +0.61 | +91% | -0.01 | -0.01 | -0.28 |
| RPAR | Risk parity (RPAR) | +0.6% | -4.8% | -1.7% | -11.1% | +10.6% | +0.2 | negative | +66.7% |  | 0 | +0.0% | +0.0% | -2% | +0.00 | +72% | +0.39 | +0.57 | -0.01 |
| MNA | Merger arbitrage (MNA) | +0.2% | -0.4% | +2.1% | -0.8% | +4.1% | +0.2 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | -0.39 | +95% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | -1.1% | -0.4% | -3.5% | -6.5% | +9.4% | -0.3 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -1.02 | +76% | -0.09 | -0.26 | -0.13 |
| BTAL | Anti-beta market neutral (BTAL) | -5.0% | +7.2% | -9.4% | -11.3% | +26.2% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -0.88 | +11% | -0.88 | -0.67 | -0.08 |
