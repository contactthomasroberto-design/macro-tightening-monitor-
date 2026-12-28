# Stratégies de hedge funds (multi-stratégie, arbitrage, risk parity) (calcul GitHub)

*`multi-strategy-analyst` — 28/12/2026 18:09 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Hedge-fund multi-strategy replication (QAI) (+0.5 pt/an) ; le moins attractif : Anti-beta market neutral (BTAL) (-0.9 pt/an).

- Hedge-fund multi-strategy replication (QAI) : 1 mois +1,2 %, 12 mois +5,0 %, -4 % du plus haut, vol 9 % ; familles trend +0.6, macro -0.2, regime +0.1 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Global trend (in-house CTA) : 1 mois +2,2 %, 12 mois +4,5 %, -1 % du plus haut, vol 10 % ; familles trend +0.6, macro -0.2, regime -0.5 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Risk parity (RPAR) : 1 mois -0,9 %, 12 mois -3,4 %, -11 % du plus haut, vol 10 % ; familles trend -0.1, macro -0.2, regime +0.5 → **positive** (accord 33 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Merger arbitrage (MNA) : 1 mois -0,1 %, 12 mois +2,6 %, -0 % du plus haut, vol 4 % ; familles trend +0.7, macro -0.2, regime +0.4 → **positive** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Downturn protection (in-house crisis offset) : 1 mois -0,9 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -3,9 %, 12 mois -5,7 %, -8 % du plus haut, vol 26 % ; familles trend -0.2, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Valeur relative candidate : long Hedge-fund multi-strategy replication (QAI) / short Anti-beta market neutral (BTAL) — écart de vues +1.4 pt/an, corrélation 1 an -0.82, ratio à z -0.4 sur un an (pas encore dans les prix).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QAI | Hedge-fund multi-strategy replication (QAI) | +1.2% | -2.0% | +5.0% | -3.9% | +8.9% | +0.5 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +4% | +0.40 | +88% | +0.36 | +0.86 | +0.07 |
| TREND | Global trend (in-house CTA) | +2.2% | +2.7% | +4.5% | -0.6% | +9.5% | +0.3 | negative | +66.7% |  | 0 | +0.0% | +0.0% | +3% | +0.85 | +91% | -0.01 | -0.01 | -0.27 |
| RPAR | Risk parity (RPAR) | -0.9% | -3.0% | -3.4% | -11.4% | +10.0% | +0.2 | positive | +33.3% |  | 0 | +0.0% | +0.0% | -2% | -0.53 | +71% | +0.39 | +0.58 | +0.00 |
| MNA | Merger arbitrage (MNA) | -0.1% | +0.3% | +2.6% | -0.4% | +4.0% | +0.1 | positive | +66.7% |  | 0 | +0.0% | +0.0% | +3% | -0.71 | +99% | +0.10 | +0.35 | -0.03 |
| CRISIS | Downturn protection (in-house crisis offset) | -0.9% | -0.2% | -4.2% | -6.8% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -0.92 | +74% | -0.09 | -0.26 | -0.15 |
| BTAL | Anti-beta market neutral (BTAL) | -3.9% | +11.0% | -5.7% | -8.5% | +26.4% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.68 | +12% | -0.88 | -0.67 | -0.07 |
