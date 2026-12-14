# Laboratoire du modèle — 2026-12-14

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.67 contre 0.76 ; depuis 2019 0.67 contre 0.79 ; drawdown maximal -18.0 % contre -16.1 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -2.2 pt, 2022 -1.9 % contre -2.2 %, Sharpe -0.051.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.021 | 0.072 | 1.502 | 0.034 | 3.710 | 0.547 | 1145 | 2005-01 | 0.300 | 0.364 |
| macro | -0.104 | 0.023 | 0.490 | 0.029 | 2.642 | 0.536 | 1145 | 2005-01 | 0.200 | 0.164 |
| regime | 0.022 | -0.018 | -0.587 | 0.006 | 0.763 | 0.523 | 1145 | 2005-01 | 0.150 | 0.000 |
| value | 0.062 | 0.026 | 0.999 | -0.019 | -2.423 | 0.476 | 1145 | 2005-01 | 0.100 | 0.026 |
| carry | 0.308 | 0.077 | 1.183 | 0.062 | 3.603 | 0.541 | 1145 | 2005-01 | 0.150 | 0.178 |
| micro | 0.127 | 0.158 | 2.116 | 0.017 | 1.200 | 0.520 | 1126 | 2005-01 | 0.200 | 0.047 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | 60/40 |
|---|---|---|---|---|---|---|---|
| annual return | 0.087 | 0.076 | 0.083 | 0.087 | 0.087 | 0.023 | 0.064 |
| volatility | 0.094 | 0.091 | 0.096 | 0.097 | 0.096 | 0.010 | 0.113 |
| Sharpe | 0.757 | 0.667 | 0.705 | 0.736 | 0.745 | 0.583 | 0.457 |
| Sharpe since 2019 | 0.789 | 0.672 | 0.756 | 0.764 | 0.768 | 0.624 | 0.548 |
| max drawdown | -0.161 | -0.180 | -0.183 | -0.173 | -0.169 | -0.034 | -0.382 |
| 2022 | -0.022 | -0.104 | -0.019 | -0.003 | 0.010 | 0.002 | -0.159 |
