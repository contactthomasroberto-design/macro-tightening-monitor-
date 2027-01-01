# Volatilité, couverture et protection en baisse (calcul GitHub)

*`volatility-tail-strategist` — 01/01/2027 02:22 UTC. Note calculée par GitHub Actions à partir des données et des modèles du dépôt : aucune opinion, les positions viennent des règles. Le comité du soir la discute.*

**En bref** : Préféré : Downturn protection (in-house crisis offset) (-0.2 pt/an) ; le moins attractif : Long volatility (mid-term VIX futures, VIXM) (-2.0 pt/an). 1 désaccord(s) avec les vues publiées.

- VIX 16.8 (percentile 5 ans 42 %) ; put S&P 500 à 1 mois 5 % hors de la monnaie ≈ 0.47 % du notionnel (Black-Scholes, vol implicite = VIX × 1,15, approximation).
- Structure par terme VIX / VIX3M 0.88 (normale (contango)).
- Sleeve de protection CRISIS : **défensif (court actions, long Treasuries, or, dollar)** ; 1 mois -1,2 %, 12 mois -4,2 %.
- Downturn protection (in-house crisis offset) : 1 mois -1,2 %, 12 mois -4,2 %, -7 % du plus haut, vol 9 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- US Treasuries 20y+ : 1 mois -2,1 %, 12 mois -5,6 %, -9 % du plus haut, vol 11 % ; familles trend -0.3, macro -0.4, regime +0.2, carry +0.6, house -0.5 → **negative** (accord 60 %) ; vues publiées -0.5 (1) ; poids +0,0 % (+0,0 % vs 60/40).
- Anti-beta market neutral (BTAL) : 1 mois -5,9 %, 12 mois -11,7 %, -13 % du plus haut, vol 28 % ; familles trend -0.2, macro -0.2, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Gold : 1 mois -3,0 %, 12 mois -19,2 %, -35 % du plus haut, vol 26 % ; familles trend -0.5, macro +0.0, regime -0.3, value -0.5, house +0.5 → **negative** (accord 60 %) ; vues publiées +0.5 (3) ; poids -0,4 % (-0,4 % vs 60/40).
- Tail-risk ETF (Treasuries + puts) : 1 mois -2,3 %, 12 mois -10,8 %, -15 % du plus haut, vol 22 % ; familles trend -0.5, macro -0.4, regime -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- Long volatility (mid-term VIX futures, VIXM) : 1 mois -6,8 %, 12 mois -12,0 %, -25 % du plus haut, vol 36 % ; familles trend -0.3, macro -0.2, regime -0.1, committee -0.1 → **negative** (accord 100 %) ; poids +0,0 % (+0,0 % vs 60/40).
- **Marché au sens large**
- VIX : 16.82 (-5.03 sur un mois, z -1.0 ; percentile 5 ans 41 %).
- VIX 3 mois : 19.12 (-3.51 sur un mois, z -1.0 ; percentile 5 ans 39 %).
- Valeur relative candidate : long Downturn protection (in-house crisis offset) / short Long volatility (mid-term VIX futures, VIXM) — écart de vues +1.8 pt/an, corrélation 1 an +0.28, ratio à z +1.1 sur un an .

**À surveiller / à débattre**

- Gold : nos signaux (negative) contredisent les vues publiées (+0.5) — à débattre.
- US Treasuries 20y+ : corrélation au S&P 500 en rupture (-0.41 sur 3 mois).

|  | name | 1 month | 3 months | 12 months | from 1y high | vol 3m | model tilt (pp/yr) | stance | agreement | house views | n views | weight | vs benchmark | 12-1 momentum | 1m z | 5y percentile | beta SPY | corr SPY | corr change 3m |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRISIS | Downturn protection (in-house crisis offset) | -1.2% | -0.3% | -4.2% | -6.9% | +9.3% | -0.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -3% | -1.12 | +74% | -0.09 | -0.26 | -0.15 |
| TLT | US Treasuries 20y+ | -2.1% | +3.1% | -5.6% | -9.0% | +10.8% | -0.2 | negative | +60.0% | -0.5 | 1 | +0.0% | +0.0% | -4% | -0.67 | +8% | +0.06 | +0.08 | -0.41 |
| BTAL | Anti-beta market neutral (BTAL) | -5.9% | +5.4% | -11.7% | -12.8% | +28.4% | -0.9 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -5% | -1.09 | +10% | -0.88 | -0.66 | +0.00 |
| GLD | Gold | -3.0% | -15.8% | -19.2% | -35.0% | +25.8% | -0.9 | negative | +60.0% | +0.5 | 3 | -0.4% | -0.4% | -17% | -0.83 | +73% | +0.32 | +0.23 | +0.27 |
| TAIL | Tail-risk ETF (Treasuries + puts) | -2.3% | +2.3% | -10.8% | -15.2% | +22.5% | -1.2 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -9% | -0.57 | +4% | -0.75 | -0.82 | -0.13 |
| VIXM | Long volatility (mid-term VIX futures, VIXM) | -6.8% | +2.0% | -12.0% | -24.7% | +35.7% | -2.0 | negative | +100.0% |  | 0 | +0.0% | +0.0% | -6% | -1.01 | +4% | -1.41 | -0.72 | -0.13 |
