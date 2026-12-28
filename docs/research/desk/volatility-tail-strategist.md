# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 28/12/2026 16:56 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-2.0 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 14.8 (percentile 5 ans 21 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.32 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.79 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -0,9 %, 12 mois -4,1 %.
- Downturn protection (in-house crisis offset) : 1 mois -0,9 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois -2,3 %, 12 mois -4,9 %, -8 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.4, regime +0.2, carry +0.6, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois +0,3 %, 12 mois -21,2 %, -34 % du plus haut, vol 26 % ; familles trend -0.5, macro +0.0, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -0,4 % (-0,4 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -3,9 %, 12 mois -5,7 %, -8 % du plus haut, vol 26 % ; familles trend -0.2, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -5,3 %, 12 mois -11,0 %, -15 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -10,2 %, 12 mois -11,6 %, -24 % du plus haut, vol 35 % ; familles trend -0.3, macro -0.2, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 14.82 (-13.47 sur un mois, z -2.7 ; percentile 5 ans 20 %) ⚠.
- VIX 3 mois : 18.71 (-6.76 sur un mois, z -2.0 ; percentile 5 ans 33 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.8 pt/an, corrélation 1 an +0.28, ratio à z +1.0 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Mouvement anormal : VIX : 14.82 (-13.47 sur un mois, z -2.7 ; percentile 5 ans 20 %) ⚠.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.41 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -0.9% | -0.2% | -4.2% | -6.8% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -0.90 | +75% | -0.09 | -0.26 | -0.15 |
| TLT | US Treasuries 20y+ | -2.3% | +3.5% | -4.9% | -8.4% | +10.8% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -3% | -0.75 | +10% | +0.06 | +0.08 | -0.41 |
| GLD | Gold | +0.3% | -14.2% | -21.2% | -33.8% | +25.9% | -0.9 | negative | +60.0% | +0.5 | 3 | -0.4% | -0.4% | -21% | -0.26 | +74% | +0.32 | +0.23 | +0.26 |
| BTAL | Anti-beta market neutral (BTAL) | -3.9% | +11.0% | -5.7% | -8.5% | +26.4% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.68 | +12% | -0.88 | -0.67 | -0.07 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -5.3% | +2.4% | -11.0% | -15.4% | +22.4% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -1.46 | +3% | -0.75 | -0.82 | -0.13 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -10.2% | +3.9% | -11.6% | -24.2% | +35.4% | -2.0 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -1% | -1.56 | +4% | -1.41 | -0.72 | -0.13 |
