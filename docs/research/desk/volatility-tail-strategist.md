# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 30/12/2026 02:27 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-2.0 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 15.4 (percentile 5 ans 28 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.37 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.85 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -1,2 %, 12 mois -4,2 %.
- Downturn protection (in-house crisis offset) : 1 mois -1,2 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois -2,3 %, 12 mois -4,9 %, -8 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.4, regime +0.2, carry +0.6, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois +0,5 %, 12 mois -21,0 %, -34 % du plus haut, vol 26 % ; familles trend -0.5, macro +0.0, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -0,4 % (-0,4 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,8 %, 12 mois -6,6 %, -9 % du plus haut, vol 26 % ; familles trend -0.2, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -5,5 %, 12 mois -11,2 %, -16 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -11,8 %, 12 mois -13,1 %, -26 % du plus haut, vol 36 % ; familles trend -0.3, macro -0.2, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 15.43 (-11.37 sur un mois, z -2.3 ; percentile 5 ans 27 %) ⚠.
- VIX 3 mois : 18.25 (-8.04 sur un mois, z -2.3 ; percentile 5 ans 28 %) ⚠.
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.8 pt/an, corrélation 1 an +0.28, ratio à z +1.3 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Mouvement anormal : VIX : 15.43 (-11.37 sur un mois, z -2.3 ; percentile 5 ans 27 %) ⚠.
- Mouvement anormal : VIX 3 mois : 18.25 (-8.04 sur un mois, z -2.3 ; percentile 5 ans 28 %) ⚠.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.41 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -1.2% | -0.3% | -4.2% | -6.9% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -1.09 | +74% | -0.09 | -0.26 | -0.15 |
| TLT | US Treasuries 20y+ | -2.3% | +3.5% | -4.9% | -8.4% | +10.8% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -3% | -0.75 | +10% | +0.06 | +0.08 | -0.41 |
| GLD | Gold | +0.5% | -14.1% | -21.0% | -33.7% | +25.9% | -0.9 | negative | +60.0% | +0.5 | 3 | -0.4% | -0.4% | -21% | -0.23 | +74% | +0.32 | +0.23 | +0.26 |
| BTAL | Anti-beta market neutral (BTAL) | -4.8% | +10.0% | -6.6% | -9.3% | +26.3% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -2% | -0.84 | +12% | -0.88 | -0.67 | -0.07 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -5.5% | +2.1% | -11.2% | -15.6% | +22.4% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -1.53 | +3% | -0.75 | -0.82 | -0.13 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -11.8% | +2.1% | -13.1% | -25.5% | +35.7% | -2.0 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -1% | -1.80 | +2% | -1.41 | -0.72 | -0.12 |
