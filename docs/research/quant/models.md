# Laboratoire du modèle — 2026-12-15

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.66 contre 0.76 ; depuis 2019 0.66 contre 0.79 ; drawdown maximal -17.9 % contre -16.0 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -2.3 pt, 2022 -1.9 % contre -2.1 %, Sharpe -0.054.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.045 | 0.066 | 1.365 | 0.034 | 3.679 | 0.546 | 1145 | 2005-01 | 0.300 | 0.348 |
| macro | -0.115 | 0.020 | 0.424 | 0.029 | 2.628 | 0.536 | 1145 | 2005-01 | 0.200 | 0.160 |
| regime | 0.006 | -0.022 | -0.723 | 0.006 | 0.741 | 0.523 | 1145 | 2005-01 | 0.150 | 0.000 |
| value | 0.066 | 0.028 | 1.038 | -0.019 | -2.415 | 0.476 | 1145 | 2005-01 | 0.100 | 0.027 |
| carry | 0.317 | 0.079 | 1.209 | 0.062 | 3.608 | 0.541 | 1145 | 2005-01 | 0.150 | 0.179 |
| micro | 0.109 | 0.163 | 2.209 | 0.017 | 1.191 | 0.518 | 1127 | 2005-01 | 0.200 | 0.050 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1145 | 5.000 | 0.044 | 2.398 | -0.017 | -0.218 |
| carry | fx | 375 | 3.000 | 0.137 | 3.431 | 0.144 | 1.375 |
| macro | alt | 506 | 10.623 | 0.051 | 3.685 | 0.067 | 1.686 |
| macro | bond | 1145 | 5.874 | 0.006 | 0.382 | -0.005 | -0.069 |
| macro | credit | 991 | 3.864 | 0.020 | 1.055 | 0.101 | 1.204 |
| macro | fx | 1035 | 3.998 | 0.004 | 0.201 | -0.077 | -1.052 |
| macro | real | 1088 | 6.418 | 0.005 | 0.358 | -0.027 | -0.503 |
| macro | sector | 1145 | 5.940 | 0.012 | 0.858 | -0.033 | -0.603 |
| macro | style | 713 | 4.982 | 0.018 | 0.961 | 0.054 | 0.864 |
| micro | semis | 1128 | 5.998 | 0.017 | 1.175 | 0.163 | 2.209 |
| regime | alt | 720 | 7.579 | 0.025 | 1.526 | -0.109 | -2.142 |
| regime | bond | 1053 | 5.646 | 0.007 | 0.408 | -0.056 | -0.758 |
| regime | credit | 774 | 3.841 | 0.011 | 0.516 | 0.058 | 0.737 |
| regime | equity | 1143 | 7.731 | -0.026 | -2.062 | 0.003 | 0.068 |
| regime | fx | 815 | 3.999 | -0.005 | -0.252 | -0.008 | -0.101 |
| regime | real | 882 | 6.263 | -0.016 | -1.048 | -0.095 | -1.340 |
| regime | sector | 1145 | 5.728 | 0.018 | 1.224 | 0.035 | 0.507 |
| regime | semis | 1145 | 5.736 | -0.002 | -0.144 | -0.045 | -0.578 |
| regime | style | 506 | 4.976 | 0.031 | 1.470 | 0.033 | 0.568 |
| trend | alt | 877 | 8.418 | 0.038 | 2.342 | 0.071 | 1.055 |
| trend | bond | 1145 | 5.832 | -0.030 | -1.832 | 0.016 | 0.189 |
| trend | credit | 943 | 3.857 | -0.012 | -0.560 | 0.081 | 0.995 |
| trend | equity | 1145 | 8.260 | 0.033 | 2.480 | 0.170 | 2.015 |
| trend | fx | 987 | 3.998 | 0.035 | 1.738 | 0.008 | 0.092 |
| trend | real | 1040 | 6.391 | 0.030 | 1.879 | 0.012 | 0.192 |
| trend | sector | 1145 | 5.898 | 0.024 | 1.647 | 0.045 | 0.713 |
| trend | semis | 1145 | 5.997 | 0.041 | 2.766 | 0.173 | 1.956 |
| trend | style | 665 | 4.980 | 0.038 | 1.643 | 0.088 | 1.221 |
| value | equity | 1145 | 7.647 | -0.022 | -1.604 | 0.065 | 1.351 |
| value | fx | 801 | 3.998 | -0.025 | -1.168 | -0.112 | -1.387 |
| value | real | 843 | 4.402 | 0.057 | 2.662 | 0.063 | 0.895 |
| value | sector | 1145 | 5.690 | -0.039 | -2.807 | -0.048 | -0.807 |
| value | style | 479 | 4.973 | 0.012 | 0.474 | 0.152 | 2.174 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | 60/40 |
|---|---|---|---|---|---|---|---|
| annual return | 0.087 | 0.076 | 0.083 | 0.087 | 0.087 | 0.023 | 0.064 |
| volatility | 0.094 | 0.091 | 0.096 | 0.097 | 0.095 | 0.010 | 0.113 |
| Sharpe | 0.756 | 0.664 | 0.702 | 0.734 | 0.746 | 0.583 | 0.455 |
| Sharpe since 2019 | 0.787 | 0.659 | 0.746 | 0.759 | 0.770 | 0.624 | 0.542 |
| max drawdown | -0.160 | -0.179 | -0.183 | -0.173 | -0.169 | -0.034 | -0.382 |
| 2022 | -0.021 | -0.107 | -0.019 | -0.003 | 0.008 | 0.002 | -0.159 |
