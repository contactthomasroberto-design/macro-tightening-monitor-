# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 21/12/2026 17:13 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.3 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.9 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 17.4 (percentile 5 ans 48 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.52 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.86 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -0,9 %, 12 mois -3,4 %.
- Downturn protection (in-house crisis offset) : 1 mois -0,9 %, 12 mois -3,4 %, -6 % du plus haut, vol 9 % ; familles trend -0.4, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +0,3 %, 12 mois -4,3 %, -8 % du plus haut, vol 12 % ; familles trend -0.4, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,9 %, 12 mois -9,2 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.3, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -0,9 %, 12 mois -16,7 %, -33 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.1, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -1,0 % (-1,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -2,9 %, 12 mois -10,3 %, -15 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -8,2 %, 12 mois -9,1 %, -22 % du plus haut, vol 35 % ; familles trend -0.2, macro -0.3, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 17.39 (-11.05 sur un mois, z -2.3 ; percentile 5 ans 47 %) ⚠.
- VIX 3 mois : 20.29 (-4.00 sur un mois, z -1.2 ; percentile 5 ans 52 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.7 pt/an, corrélation 1 an +0.27, ratio à z +0.7 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Mouvement anormal : VIX : 17.39 (-11.05 sur un mois, z -2.3 ; percentile 5 ans 47 %) ⚠.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.35 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -0.9% | -0.3% | -3.4% | -6.4% | +9.2% | -0.3 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.93 | +77% | -0.09 | -0.26 | -0.12 |
| TLT | US Treasuries 20y+ | +0.3% | +1.0% | -4.3% | -8.1% | +11.8% | -0.3 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -5% | +0.09 | +12% | +0.06 | +0.08 | -0.35 |
| BTAL | Anti-beta market neutral (BTAL) | -4.9% | +7.4% | -9.2% | -11.1% | +26.2% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -0.85 | +11% | -0.88 | -0.67 | -0.08 |
| GLD | Gold | -0.9% | -15.4% | -16.7% | -33.0% | +27.0% | -1.0 | negative | +60.0% | +0.5 | 3 | -1.0% | -1.0% | -16% | -0.47 | +75% | +0.32 | +0.23 | +0.26 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -2.9% | +2.7% | -10.3% | -14.5% | +22.5% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -8% | -0.79 | +4% | -0.75 | -0.82 | -0.12 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -8.2% | +6.1% | -9.1% | -22.1% | +35.2% | -1.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -1.25 | +5% | -1.41 | -0.71 | -0.13 |
