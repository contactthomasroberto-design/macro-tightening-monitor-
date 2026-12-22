# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 22/12/2026 15:26 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.9 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois +2,3 %, 12 mois +4,9 %, -4 % du plus haut, vol 9 % ; familles trend +0.5, macro -0.3, regime +0.1 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +1,1 %, 12 mois +5,6 %, -2 % du plus haut, vol 10 % ; familles trend +0.4, macro -0.3, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois +1,2 %, 12 mois -2,0 %, -11 % du plus haut, vol 10 % ; familles trend -0.2, macro -0.3, regime +0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois +0,5 %, 12 mois +2,3 %, -1 % du plus haut, vol 4 % ; familles trend +0.7, macro -0.3, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois -1,0 %, 12 mois -3,3 %, -6 % du plus haut, vol 9 % ; familles trend -0.4, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -5,4 %, 12 mois -6,8 %, -9 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.3, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.4 pt/an, corrélation 1 an -0.82, ratio à z -0.3 sur un an (pas encore dans les prix).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | +2.3% | -2.7% | +4.9% | -4.2% | +8.9% | +0.5 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +3% | +1.10 | +88% | +0.36 | +0.86 | +0.07 |
| TREND | Global trend (in-house CTA) | +1.1% | +2.8% | +5.6% | -1.7% | +9.6% | +0.2 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +4% | +0.36 | +90% | -0.01 | -0.01 | -0.26 |
| RPAR | Risk parity (RPAR) | +1.2% | -3.9% | -2.0% | -11.1% | +10.1% | +0.2 | negative | +66.7% |  | 0 | +0.0% | +0.0% | -3% | +0.22 | +72% | +0.38 | +0.57 | -0.01 |
| MNA | Merger arbitrage (MNA) | +0.5% | -0.4% | +2.3% | -0.8% | +4.1% | +0.2 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +2% | +0.00 | +95% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | -1.0% | -0.4% | -3.3% | -6.5% | +9.4% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.96 | +77% | -0.09 | -0.26 | -0.14 |
| BTAL | Anti-beta market neutral (BTAL) | -5.4% | +9.5% | -6.8% | -9.4% | +26.5% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.96 | +12% | -0.89 | -0.67 | -0.08 |
