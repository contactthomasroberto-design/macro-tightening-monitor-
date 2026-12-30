# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 30/12/2026 15:34 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-2.0 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 15.6 (percentile 5 ans 28 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.37 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.84 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -1,3 %, 12 mois -4,3 %.
- Downturn protection (in-house crisis offset) : 1 mois -1,3 %, 12 mois -4,3 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois -2,0 %, 12 mois -5,5 %, -9 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.4, regime +0.2, carry +0.6, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -6,1 %, 12 mois -11,8 %, -13 % du plus haut, vol 29 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -2,1 %, 12 mois -18,5 %, -34 % du plus haut, vol 26 % ; familles trend -0.5, macro +0.0, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -0,4 % (-0,4 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -2,9 %, 12 mois -11,4 %, -16 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -7,8 %, 12 mois -13,0 %, -26 % du plus haut, vol 36 % ; familles trend -0.3, macro -0.2, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 15.55 (-8.21 sur un mois, z -1.7 ; percentile 5 ans 28 %).
- VIX 3 mois : 18.45 (-5.37 sur un mois, z -1.6 ; percentile 5 ans 31 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.8 pt/an, corrélation 1 an +0.28, ratio à z +1.3 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.41 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -1.3% | -0.3% | -4.3% | -7.0% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -1.16 | +73% | -0.09 | -0.26 | -0.15 |
| TLT | US Treasuries 20y+ | -2.0% | +3.3% | -5.5% | -8.9% | +10.8% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -4% | -0.63 | +8% | +0.06 | +0.08 | -0.41 |
| BTAL | Anti-beta market neutral (BTAL) | -6.1% | +5.2% | -11.8% | -12.9% | +28.5% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | -1.12 | +10% | -0.88 | -0.66 | -0.02 |
| GLD | Gold | -2.1% | -15.1% | -18.5% | -34.5% | +25.8% | -0.9 | negative | +60.0% | +0.5 | 3 | -0.4% | -0.4% | -17% | -0.68 | +74% | +0.32 | +0.23 | +0.27 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -2.9% | +1.6% | -11.4% | -15.8% | +22.4% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -9% | -0.78 | +3% | -0.75 | -0.82 | -0.13 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -7.8% | +0.8% | -13.0% | -25.5% | +35.7% | -2.0 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -1.17 | +2% | -1.41 | -0.72 | -0.13 |
