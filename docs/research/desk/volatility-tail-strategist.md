# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 21/12/2026 07:37 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.3 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.8 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 20.4 (percentile 5 ans 69 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.78 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.93 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +1,7 %, 12 mois -0,8 %.
- Downturn protection (in-house crisis offset) : 1 mois +1,7 %, 12 mois -0,7 %, -4 % du plus haut, vol 8 % ; familles trend -0.5, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +1,0 %, 12 mois -4,2 %, -8 % du plus haut, vol 12 % ; familles trend -0.4, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,6 %, 12 mois -10,3 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -2,1 %, 12 mois -16,2 %, -33 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -0,4 % (-0,4 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -0,6 %, 12 mois -10,9 %, -14 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -2,9 %, 12 mois -10,7 %, -22 % du plus haut, vol 35 % ; familles trend -0.2, macro -0.2, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 20.38 (-4.18 sur un mois, z -0.9 ; percentile 5 ans 68 %).
- VIX 3 mois : 22.01 (-2.97 sur un mois, z -0.9 ; percentile 5 ans 68 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.5 pt/an, corrélation 1 an +0.29, ratio à z +1.1 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.35 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +1.7% | +2.4% | -0.7% | -3.9% | +7.5% | -0.3 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | +1.04 | +91% | -0.09 | -0.27 | -0.18 |
| TLT | US Treasuries 20y+ | +1.0% | -0.1% | -4.2% | -7.7% | +11.7% | -0.3 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -5% | +0.28 | +15% | +0.06 | +0.08 | -0.35 |
| BTAL | Anti-beta market neutral (BTAL) | -4.6% | +8.3% | -10.3% | -11.1% | +26.3% | -0.8 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -7% | -0.80 | +11% | -0.89 | -0.66 | -0.08 |
| GLD | Gold | -2.1% | -16.5% | -16.2% | -32.6% | +27.1% | -1.0 | negative | +60.0% | +0.5 | 3 | -0.4% | -0.4% | -15% | -0.68 | +75% | +0.32 | +0.23 | +0.26 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -0.6% | +2.0% | -10.9% | -14.3% | +22.5% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -11% | -0.12 | +4% | -0.75 | -0.82 | -0.12 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -2.9% | +6.6% | -10.7% | -22.1% | +35.3% | -1.8 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -9% | -0.40 | +5% | -1.41 | -0.72 | -0.13 |
