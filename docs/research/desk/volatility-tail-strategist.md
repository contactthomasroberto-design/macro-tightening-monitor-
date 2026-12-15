# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 15/12/2026 23:17 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.2 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 24.6 (percentile 5 ans 84 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 1.20 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.98 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +5,6 %, 12 mois +1,0 %.
- Downturn protection (in-house crisis offset) : 1 mois +5,6 %, 12 mois +0,8 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +4,1 %, 12 mois -1,3 %, -6 % du plus haut, vol 12 % ; familles trend -0.3, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +2,0 %, 12 mois -5,0 %, -7 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois +8,6 %, 12 mois -4,8 %, -9 % du plus haut, vol 21 % ; familles trend -0.2, macro -0.3, regime +0.0 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -4,6 %, 12 mois -14,3 %, -32 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois +11,6 %, 12 mois -4,0 %, -15 % du plus haut, vol 34 % ; familles trend +0.1, macro -0.2, regime -0.0, committee -0.2 → **negative** (accord 75 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 24.61 (+5.31 sur un mois, z +1.0 ; percentile 5 ans 84 %).
- VIX 3 mois : 25.06 (+5.00 sur un mois, z +1.4 ; percentile 5 ans 80 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.0 pt/an, corrélation 1 an +0.25, ratio à z +0.2 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +4.0.
- Tail-risk ETF (Treasuries + puts) : mouvement d'un mois à z +2.6.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +5.6% | +3.8% | +0.8% | -2.1% | +6.8% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.95 | +96% | -0.08 | -0.25 | -0.09 |
| TLT | US Treasuries 20y+ | +4.1% | +1.9% | -1.3% | -5.8% | +11.6% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -5% | +1.25 | +31% | +0.07 | +0.10 | -0.25 |
| BTAL | Anti-beta market neutral (BTAL) | +2.0% | +9.7% | -5.0% | -7.2% | +25.8% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | +0.51 | +13% | -0.89 | -0.66 | -0.07 |
| TAIL | Tail-risk ETF (Treasuries + puts) | +8.6% | +7.9% | -4.8% | -8.9% | +21.0% | -0.8 | negative | +66.7% |  | 0 | +0.0% | +0.0% | -12% | +2.62 | +18% | -0.75 | -0.81 | -0.10 |
| GLD | Gold | -4.6% | -14.9% | -14.3% | -31.6% | +27.1% | -0.9 | negative | +60.0% | +0.5 | 3 | +0.0% | +0.0% | -10% | -1.12 | +76% | +0.33 | +0.23 | +0.29 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | +11.6% | +13.9% | -4.0% | -15.3% | +33.8% | -1.2 | negative | +75.0% |  | 0 | +0.0% | +0.0% | -14% | +1.88 | +22% | -1.41 | -0.71 | -0.11 |
