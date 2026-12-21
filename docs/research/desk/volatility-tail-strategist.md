# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 21/12/2026 20:16 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.3 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.9 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 17.4 (percentile 5 ans 48 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.52 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.86 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -1,1 %, 12 mois -3,5 %.
- Downturn protection (in-house crisis offset) : 1 mois -1,1 %, 12 mois -3,5 %, -7 % du plus haut, vol 9 % ; familles trend -0.4, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +0,4 %, 12 mois -4,2 %, -8 % du plus haut, vol 12 % ; familles trend -0.4, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,8 %, 12 mois -9,2 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -1,2 %, 12 mois -17,0 %, -33 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.1, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -1,0 % (-1,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -3,2 %, 12 mois -10,5 %, -15 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -9,1 %, 12 mois -10,0 %, -23 % du plus haut, vol 35 % ; familles trend -0.2, macro -0.3, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 17.39 (-11.05 sur un mois, z -2.3 ; percentile 5 ans 47 %) ⚠.
- VIX 3 mois : 20.29 (-4.00 sur un mois, z -1.2 ; percentile 5 ans 52 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.7 pt/an, corrélation 1 an +0.28, ratio à z +0.8 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Mouvement anormal : VIX : 17.39 (-11.05 sur un mois, z -2.3 ; percentile 5 ans 47 %) ⚠.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.35 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -1.1% | -0.4% | -3.5% | -6.5% | +9.4% | -0.3 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -1.02 | +76% | -0.09 | -0.26 | -0.13 |
| TLT | US Treasuries 20y+ | +0.4% | +1.1% | -4.2% | -8.0% | +11.7% | -0.3 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -5% | +0.11 | +13% | +0.06 | +0.08 | -0.35 |
| BTAL | Anti-beta market neutral (BTAL) | -4.8% | +7.4% | -9.2% | -11.1% | +26.2% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -0.84 | +11% | -0.88 | -0.67 | -0.08 |
| GLD | Gold | -1.2% | -15.7% | -17.0% | -33.2% | +27.1% | -1.0 | negative | +60.0% | +0.5 | 3 | -1.0% | -1.0% | -16% | -0.52 | +75% | +0.32 | +0.23 | +0.26 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -3.2% | +2.5% | -10.5% | -14.7% | +22.5% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -8% | -0.86 | +4% | -0.75 | -0.82 | -0.12 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -9.1% | +5.1% | -10.0% | -22.8% | +35.3% | -1.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -1.38 | +4% | -1.41 | -0.72 | -0.13 |
