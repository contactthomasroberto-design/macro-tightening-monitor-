# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 17/12/2026 19:17 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.2 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 23.8 (percentile 5 ans 82 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 1.11 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.97 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +3,6 %, 12 mois -0,7 %.
- Downturn protection (in-house crisis offset) : 1 mois +3,6 %, 12 mois -0,8 %, -3 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +1,8 %, 12 mois -3,7 %, -8 % du plus haut, vol 12 % ; familles trend -0.3, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -4,2 %, 12 mois -11,2 %, -11 % du plus haut, vol 27 % ; familles trend -0.1, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois +1,1 %, 12 mois -9,6 %, -13 % du plus haut, vol 22 % ; familles trend -0.2, macro -0.3, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -3,7 %, 12 mois -15,0 %, -32 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -0,2 %, 12 mois -8,0 %, -18 % du plus haut, vol 34 % ; familles trend +0.1, macro -0.2, regime -0.0, committee -0.1 → **negative** (accord 75 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 23.77 (-1.69 sur un mois, z -0.4 ; percentile 5 ans 82 %).
- VIX 3 mois : 24.51 (+1.49 sur un mois, z +0.4 ; percentile 5 ans 78 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.0 pt/an, corrélation 1 an +0.27, ratio à z +0.5 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +2.5.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.33 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +3.6% | +2.2% | -0.8% | -3.5% | +7.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +2.46 | +93% | -0.09 | -0.26 | -0.16 |
| TLT | US Treasuries 20y+ | +1.8% | -0.2% | -3.7% | -7.7% | +11.7% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -6% | +0.55 | +15% | +0.07 | +0.09 | -0.33 |
| BTAL | Anti-beta market neutral (BTAL) | -4.2% | +7.9% | -11.2% | -11.2% | +26.5% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | -0.71 | +11% | -0.89 | -0.66 | -0.08 |
| TAIL | Tail-risk ETF (Treasuries + puts) | +1.1% | +3.7% | -9.6% | -12.8% | +22.0% | -0.8 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -10% | +0.39 | +7% | -0.75 | -0.81 | -0.11 |
| GLD | Gold | -3.7% | -14.8% | -15.0% | -31.6% | +27.0% | -0.9 | negative | +60.0% | +0.5 | 3 | +0.0% | +0.0% | -11% | -0.96 | +76% | +0.33 | +0.23 | +0.27 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -0.2% | +10.1% | -8.0% | -18.5% | +34.2% | -1.2 | negative | +75.0% |  | 0 | +0.0% | +0.0% | -7% | +0.01 | +14% | -1.41 | -0.71 | -0.11 |
