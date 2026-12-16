# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 16/12/2026 09:53 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.2 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 24.6 (percentile 5 ans 84 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 1.20 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.98 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +4,8 %, 12 mois +0,4 %.
- Downturn protection (in-house crisis offset) : 1 mois +4,8 %, 12 mois +0,4 %, -2 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +3,7 %, 12 mois -1,3 %, -6 % du plus haut, vol 12 % ; familles trend -0.3, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois +3,1 %, 12 mois -3,9 %, -7 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois +7,2 %, 12 mois -5,8 %, -10 % du plus haut, vol 21 % ; familles trend -0.2, macro -0.3, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -5,5 %, 12 mois -15,2 %, -32 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois +11,8 %, 12 mois -5,1 %, -17 % du plus haut, vol 34 % ; familles trend +0.1, macro -0.2, regime -0.0, committee -0.1 → **negative** (accord 75 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 24.61 (+5.31 sur un mois, z +1.0 ; percentile 5 ans 84 %).
- VIX 3 mois : 25.06 (+5.00 sur un mois, z +1.4 ; percentile 5 ans 80 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.0 pt/an, corrélation 1 an +0.25, ratio à z +0.3 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +3.4.
- Tail-risk ETF (Treasuries + puts) : mouvement d'un mois à z +2.2.
- Gold : corrélation au S&P 500 en rupture (+0.30 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +4.8% | +3.4% | +0.4% | -2.4% | +6.8% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +3.36 | +95% | -0.08 | -0.25 | -0.08 |
| TLT | US Treasuries 20y+ | +3.7% | +3.1% | -1.3% | -5.8% | +11.6% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -6% | +1.11 | +31% | +0.07 | +0.09 | -0.25 |
| BTAL | Anti-beta market neutral (BTAL) | +3.1% | +9.4% | -3.9% | -6.6% | +25.8% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +0.74 | +13% | -0.89 | -0.66 | -0.08 |
| TAIL | Tail-risk ETF (Treasuries + puts) | +7.2% | +6.3% | -5.8% | -10.0% | +20.9% | -0.8 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -12% | +2.24 | +14% | -0.75 | -0.81 | -0.10 |
| GLD | Gold | -5.5% | -14.4% | -15.2% | -32.4% | +26.9% | -0.9 | negative | +60.0% | +0.5 | 3 | +0.0% | +0.0% | -10% | -1.28 | +76% | +0.33 | +0.23 | +0.30 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | +11.8% | +10.9% | -5.1% | -16.6% | +33.7% | -1.2 | negative | +75.0% |  | 0 | +0.0% | +0.0% | -15% | +1.91 | +20% | -1.41 | -0.71 | -0.11 |
