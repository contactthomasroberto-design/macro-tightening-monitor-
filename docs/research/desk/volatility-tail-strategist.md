# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 16/12/2026 17:04 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.1 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 25.4 (percentile 5 ans 86 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 1.28 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.98 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +5,0 %, 12 mois +0,6 %.
- Downturn protection (in-house crisis offset) : 1 mois +5,0 %, 12 mois +0,5 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +3,1 %, 12 mois -2,9 %, -7 % du plus haut, vol 12 % ; familles trend -0.3, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -0,8 %, 12 mois -5,6 %, -8 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois +6,2 %, 12 mois -5,6 %, -10 % du plus haut, vol 21 % ; familles trend -0.2, macro -0.3, regime +0.0 → **negative** (accord 67 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -5,9 %, 12 mois -16,1 %, -33 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois +8,3 %, 12 mois -4,3 %, -16 % du plus haut, vol 34 % ; familles trend +0.1, macro -0.2, regime -0.0, committee -0.1 → **negative** (accord 75 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 25.40 (+2.49 sur un mois, z +0.4 ; percentile 5 ans 86 %).
- VIX 3 mois : 25.83 (+5.21 sur un mois, z +1.4 ; percentile 5 ans 84 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.0 pt/an, corrélation 1 an +0.25, ratio à z +0.2 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +3.5.

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +5.0% | +3.5% | +0.5% | -2.3% | +6.8% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.46 | +96% | -0.08 | -0.25 | -0.11 |
| TLT | US Treasuries 20y+ | +3.1% | +1.5% | -2.9% | -6.7% | +11.6% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -5% | +0.93 | +23% | +0.07 | +0.09 | -0.29 |
| BTAL | Anti-beta market neutral (BTAL) | -0.8% | +9.7% | -5.6% | -8.0% | +25.8% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | -0.04 | +13% | -0.89 | -0.66 | -0.07 |
| TAIL | Tail-risk ETF (Treasuries + puts) | +6.2% | +7.6% | -5.6% | -9.6% | +21.1% | -0.8 | negative | +66.7% |  | 0 | +0.0% | +0.0% | -11% | +1.92 | +16% | -0.75 | -0.81 | -0.10 |
| GLD | Gold | -5.9% | -17.2% | -16.1% | -33.0% | +27.0% | -0.9 | negative | +60.0% | +0.5 | 3 | +0.0% | +0.0% | -11% | -1.34 | +75% | +0.32 | +0.23 | +0.26 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | +8.3% | +13.1% | -4.3% | -15.7% | +33.7% | -1.1 | negative | +75.0% |  | 0 | +0.0% | +0.0% | -12% | +1.36 | +21% | -1.41 | -0.71 | -0.11 |
