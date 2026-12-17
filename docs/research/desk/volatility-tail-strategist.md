# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 17/12/2026 15:01 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-1.2 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 23.8 (percentile 5 ans 82 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 1.11 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.97 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois +3,9 %, 12 mois -0,4 %.
- Downturn protection (in-house crisis offset) : 1 mois +3,9 %, 12 mois -0,6 %, -3 % du plus haut, vol 7 % ; familles trend -0.3, macro -0.2, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois +1,9 %, 12 mois -3,7 %, -8 % du plus haut, vol 12 % ; familles trend -0.3, macro -0.6, regime +0.2, carry +0.5, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -3,7 %, 12 mois -10,7 %, -11 % du plus haut, vol 26 % ; familles trend -0.1, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois +1,8 %, 12 mois -8,9 %, -12 % du plus haut, vol 22 % ; familles trend -0.2, macro -0.3, regime -0.0 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -4,5 %, 12 mois -15,7 %, -32 % du plus haut, vol 27 % ; familles trend -0.6, macro +0.2, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois +0,9 %, 12 mois -7,0 %, -18 % du plus haut, vol 34 % ; familles trend +0.1, macro -0.2, regime -0.0, committee -0.1 → **negative** (accord 75 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 23.77 (-1.69 sur un mois, z -0.4 ; percentile 5 ans 82 %).
- VIX 3 mois : 24.51 (+1.49 sur un mois, z +0.4 ; percentile 5 ans 78 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.0 pt/an, corrélation 1 an +0.26, ratio à z +0.4 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- Downturn protection (in-house crisis offset) : mouvement d'un mois à z +2.6.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.32 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | +3.9% | +2.5% | -0.6% | -3.2% | +7.2% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -4% | +2.65 | +94% | -0.09 | -0.26 | -0.14 |
| TLT | US Treasuries 20y+ | +1.9% | -0.1% | -3.7% | -7.6% | +11.7% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -6% | +0.56 | +15% | +0.07 | +0.09 | -0.32 |
| BTAL | Anti-beta market neutral (BTAL) | -3.7% | +8.4% | -10.7% | -10.7% | +26.3% | -0.6 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | -0.61 | +11% | -0.89 | -0.66 | -0.08 |
| TAIL | Tail-risk ETF (Treasuries + puts) | +1.8% | +4.5% | -8.9% | -12.2% | +21.7% | -0.8 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -10% | +0.61 | +7% | -0.75 | -0.81 | -0.10 |
| GLD | Gold | -4.5% | -15.5% | -15.7% | -32.1% | +26.8% | -0.9 | negative | +60.0% | +0.5 | 3 | +0.0% | +0.0% | -11% | -1.10 | +76% | +0.32 | +0.23 | +0.26 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | +0.9% | +11.3% | -7.0% | -17.6% | +33.9% | -1.2 | negative | +75.0% |  | 0 | +0.0% | +0.0% | -7% | +0.19 | +17% | -1.41 | -0.71 | -0.11 |
