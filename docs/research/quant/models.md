# Laboratoire du modèle — 2026-12-15

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.66 contre 0.75 ; depuis 2019 0.66 contre 0.78 ; drawdown maximal -17.7 % contre -16.1 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -2.2 pt, 2022 -1.9 % contre -2.1 %, Sharpe -0.049.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : macro, value, carry, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.56 contre 0.75 avec la sélection et 0.45 pour le 60/40 ; depuis 2019 0.55 contre 0.78 et 0.53. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.042 | 0.067 | 1.382 | 0.034 | 3.684 | 0.546 | 1145 | 2005-01 | 0.300 | 0.350 |
| macro | -0.108 | 0.022 | 0.466 | 0.029 | 2.637 | 0.536 | 1145 | 2005-01 | 0.200 | 0.162 |
| regime | 0.008 | -0.021 | -0.706 | 0.006 | 0.754 | 0.522 | 1145 | 2005-01 | 0.150 | 0.000 |
| value | 0.051 | 0.024 | 0.900 | -0.019 | -2.438 | 0.476 | 1145 | 2005-01 | 0.100 | 0.023 |
| carry | 0.303 | 0.076 | 1.171 | 0.062 | 3.602 | 0.541 | 1145 | 2005-01 | 0.150 | 0.178 |
| micro | 0.151 | 0.174 | 2.356 | 0.017 | 1.226 | 0.519 | 1127 | 2005-01 | 0.200 | 0.059 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1145 | 5.000 | 0.044 | 2.398 | -0.017 | -0.218 |
| carry | fx | 375 | 3.000 | 0.139 | 3.460 | 0.154 | 1.452 |
| macro | alt | 506 | 10.623 | 0.051 | 3.670 | 0.066 | 1.630 |
| macro | bond | 1145 | 5.874 | 0.006 | 0.382 | -0.005 | -0.069 |
| macro | credit | 991 | 3.864 | 0.020 | 1.038 | 0.095 | 1.115 |
| macro | fx | 1035 | 3.998 | 0.004 | 0.233 | -0.065 | -0.903 |
| macro | real | 1088 | 6.418 | 0.004 | 0.314 | -0.040 | -0.730 |
| macro | sector | 1145 | 5.940 | 0.012 | 0.846 | -0.036 | -0.652 |
| macro | style | 713 | 4.982 | 0.019 | 1.000 | 0.064 | 1.029 |
| micro | semis | 1128 | 5.998 | 0.017 | 1.209 | 0.174 | 2.356 |
| regime | alt | 720 | 7.579 | 0.025 | 1.540 | -0.104 | -2.084 |
| regime | bond | 1053 | 5.646 | 0.007 | 0.408 | -0.056 | -0.758 |
| regime | credit | 774 | 3.841 | 0.012 | 0.551 | 0.069 | 0.870 |
| regime | equity | 1143 | 7.731 | -0.026 | -2.066 | 0.002 | 0.041 |
| regime | fx | 815 | 3.999 | -0.006 | -0.287 | -0.019 | -0.255 |
| regime | real | 882 | 6.263 | -0.017 | -1.152 | -0.122 | -1.709 |
| regime | sector | 1145 | 5.728 | 0.017 | 1.200 | 0.027 | 0.398 |
| regime | semis | 1145 | 5.736 | -0.002 | -0.114 | -0.035 | -0.445 |
| regime | style | 506 | 4.976 | 0.031 | 1.488 | 0.037 | 0.631 |
| trend | alt | 877 | 8.418 | 0.038 | 2.335 | 0.069 | 1.024 |
| trend | bond | 1145 | 5.832 | -0.030 | -1.832 | 0.016 | 0.189 |
| trend | credit | 943 | 3.857 | -0.012 | -0.560 | 0.081 | 0.995 |
| trend | equity | 1145 | 8.260 | 0.033 | 2.485 | 0.171 | 2.034 |
| trend | fx | 987 | 3.998 | 0.034 | 1.718 | -0.000 | -0.000 |
| trend | real | 1040 | 6.391 | 0.029 | 1.807 | -0.012 | -0.197 |
| trend | sector | 1145 | 5.898 | 0.024 | 1.629 | 0.040 | 0.618 |
| trend | semis | 1145 | 5.997 | 0.041 | 2.794 | 0.182 | 2.051 |
| trend | style | 665 | 4.980 | 0.037 | 1.617 | 0.081 | 1.109 |
| value | equity | 1145 | 7.647 | -0.022 | -1.605 | 0.065 | 1.344 |
| value | fx | 801 | 3.998 | -0.025 | -1.179 | -0.115 | -1.432 |
| value | real | 843 | 4.402 | 0.056 | 2.599 | 0.042 | 0.582 |
| value | sector | 1145 | 5.690 | -0.039 | -2.796 | -0.045 | -0.744 |
| value | style | 479 | 4.973 | 0.010 | 0.409 | 0.137 | 1.973 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.086 | 0.076 | 0.083 | 0.087 | 0.087 | 0.023 | 0.067 | 0.070 | 0.068 | 0.059 | 0.069 | 0.068 | 0.070 | 0.068 | 0.067 | 0.064 |
| volatility | 0.094 | 0.090 | 0.096 | 0.097 | 0.096 | 0.010 | 0.093 | 0.096 | 0.094 | 0.088 | 0.093 | 0.094 | 0.093 | 0.093 | 0.093 | 0.113 |
| Sharpe | 0.752 | 0.664 | 0.703 | 0.731 | 0.741 | 0.579 | 0.556 | 0.581 | 0.561 | 0.501 | 0.581 | 0.566 | 0.593 | 0.572 | 0.556 | 0.452 |
| Sharpe since 2019 | 0.776 | 0.662 | 0.747 | 0.753 | 0.757 | 0.614 | 0.548 | 0.561 | 0.543 | 0.421 | 0.584 | 0.517 | 0.587 | 0.563 | 0.548 | 0.533 |
| max drawdown | -0.161 | -0.177 | -0.183 | -0.173 | -0.169 | -0.034 | -0.192 | -0.180 | -0.184 | -0.216 | -0.205 | -0.193 | -0.186 | -0.181 | -0.192 | -0.382 |
| 2022 | -0.021 | -0.103 | -0.019 | -0.005 | 0.010 | 0.002 | -0.001 | 0.002 | 0.011 | -0.093 | -0.016 | 0.013 | -0.014 | 0.004 | -0.001 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.055 | -0.127 | -0.024 | -0.093 | garde sa place |
| macro | 0.025 | 0.036 | -0.013 | -0.015 | à couper |
| regime | 0.011 | -0.031 | -0.001 | 0.013 | garde sa place |
| value | 0.037 | 0.039 | 0.006 | -0.013 | à couper |
| carry | 0.017 | 0.015 | 0.010 | 0.004 | à couper |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
