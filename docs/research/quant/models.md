# Laboratoire du modèle — 2026-12-16

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.67 contre 0.75 ; depuis 2019 0.67 contre 0.78 ; drawdown maximal -17.8 % contre -16.0 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -2.4 pt, 2022 -1.9 % contre -2.2 %, Sharpe -0.055.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : macro, value, carry, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.55 contre 0.75 avec la sélection et 0.45 pour le 60/40 ; depuis 2019 0.55 contre 0.78 et 0.53. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.019 | 0.072 | 1.515 | 0.034 | 3.715 | 0.547 | 1145 | 2005-01 | 0.300 | 0.365 |
| macro | -0.098 | 0.024 | 0.527 | 0.029 | 2.648 | 0.536 | 1145 | 2005-01 | 0.200 | 0.166 |
| regime | -0.028 | -0.030 | -1.169 | 0.006 | 0.697 | 0.521 | 1145 | 2005-01 | 0.150 | 0.000 |
| value | 0.062 | 0.026 | 0.999 | -0.019 | -2.422 | 0.476 | 1145 | 2005-01 | 0.100 | 0.026 |
| carry | 0.296 | 0.074 | 1.147 | 0.062 | 3.598 | 0.541 | 1145 | 2005-01 | 0.150 | 0.177 |
| micro | 0.169 | 0.178 | 2.403 | 0.017 | 1.240 | 0.520 | 1127 | 2005-01 | 0.200 | 0.063 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1145 | 5.000 | 0.043 | 2.337 | -0.040 | -0.516 |
| carry | fx | 375 | 3.000 | 0.137 | 3.431 | 0.144 | 1.375 |
| macro | alt | 506 | 10.623 | 0.051 | 3.700 | 0.069 | 1.740 |
| macro | bond | 1145 | 5.874 | 0.007 | 0.430 | 0.012 | 0.154 |
| macro | credit | 991 | 3.864 | 0.020 | 1.055 | 0.101 | 1.204 |
| macro | fx | 1035 | 3.998 | 0.004 | 0.201 | -0.077 | -1.052 |
| macro | real | 1088 | 6.418 | 0.005 | 0.365 | -0.025 | -0.463 |
| macro | sector | 1145 | 5.940 | 0.012 | 0.872 | -0.029 | -0.532 |
| macro | style | 713 | 4.982 | 0.019 | 0.996 | 0.070 | 1.117 |
| micro | semis | 1128 | 5.998 | 0.017 | 1.223 | 0.178 | 2.403 |
| regime | alt | 720 | 7.574 | 0.023 | 1.424 | -0.092 | -1.761 |
| regime | bond | 1053 | 5.646 | 0.009 | 0.517 | -0.019 | -0.229 |
| regime | credit | 774 | 3.841 | 0.010 | 0.479 | 0.046 | 0.583 |
| regime | equity | 1143 | 7.731 | -0.026 | -2.069 | 0.001 | 0.020 |
| regime | fx | 815 | 3.999 | -0.009 | -0.413 | -0.062 | -0.810 |
| regime | real | 882 | 6.263 | -0.017 | -1.135 | -0.117 | -1.640 |
| regime | sector | 1145 | 5.728 | 0.016 | 1.129 | 0.004 | 0.066 |
| regime | semis | 1145 | 5.736 | -0.001 | -0.059 | -0.016 | -0.205 |
| regime | style | 506 | 4.976 | 0.032 | 1.507 | 0.035 | 0.547 |
| trend | alt | 877 | 8.418 | 0.038 | 2.369 | 0.078 | 1.173 |
| trend | bond | 1145 | 5.832 | -0.030 | -1.803 | 0.030 | 0.336 |
| trend | credit | 943 | 3.857 | -0.012 | -0.560 | 0.081 | 0.995 |
| trend | equity | 1145 | 8.260 | 0.033 | 2.494 | 0.174 | 2.072 |
| trend | fx | 987 | 3.998 | 0.035 | 1.738 | 0.008 | 0.092 |
| trend | real | 1040 | 6.391 | 0.030 | 1.879 | 0.012 | 0.192 |
| trend | sector | 1145 | 5.898 | 0.024 | 1.665 | 0.051 | 0.803 |
| trend | semis | 1145 | 5.997 | 0.041 | 2.776 | 0.176 | 1.991 |
| trend | style | 665 | 4.980 | 0.038 | 1.649 | 0.085 | 1.167 |
| value | equity | 1145 | 7.647 | -0.022 | -1.607 | 0.064 | 1.330 |
| value | fx | 801 | 3.998 | -0.025 | -1.168 | -0.112 | -1.387 |
| value | real | 843 | 4.402 | 0.057 | 2.662 | 0.063 | 0.895 |
| value | sector | 1145 | 5.690 | -0.039 | -2.788 | -0.043 | -0.702 |
| value | style | 479 | 4.973 | 0.010 | 0.376 | 0.133 | 1.907 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.087 | 0.076 | 0.083 | 0.087 | 0.087 | 0.023 | 0.066 | 0.071 | 0.068 | 0.059 | 0.070 | 0.069 | 0.071 | 0.068 | 0.066 | 0.064 |
| volatility | 0.094 | 0.091 | 0.096 | 0.097 | 0.096 | 0.010 | 0.093 | 0.096 | 0.094 | 0.088 | 0.093 | 0.094 | 0.093 | 0.093 | 0.093 | 0.113 |
| Sharpe | 0.755 | 0.666 | 0.700 | 0.736 | 0.741 | 0.583 | 0.555 | 0.586 | 0.567 | 0.505 | 0.589 | 0.571 | 0.595 | 0.571 | 0.555 | 0.452 |
| Sharpe since 2019 | 0.778 | 0.669 | 0.745 | 0.763 | 0.758 | 0.625 | 0.552 | 0.573 | 0.558 | 0.430 | 0.587 | 0.529 | 0.592 | 0.564 | 0.552 | 0.535 |
| max drawdown | -0.160 | -0.178 | -0.185 | -0.173 | -0.169 | -0.034 | -0.192 | -0.180 | -0.184 | -0.216 | -0.205 | -0.193 | -0.187 | -0.182 | -0.192 | -0.382 |
| 2022 | -0.022 | -0.103 | -0.019 | -0.005 | 0.010 | 0.002 | 0.000 | 0.002 | 0.011 | -0.093 | -0.017 | 0.013 | -0.013 | 0.003 | 0.000 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.049 | -0.121 | -0.024 | -0.093 | garde sa place |
| macro | 0.034 | 0.035 | -0.013 | -0.017 | à couper |
| regime | 0.017 | -0.022 | -0.001 | 0.013 | garde sa place |
| value | 0.041 | 0.040 | 0.005 | -0.013 | à couper |
| carry | 0.016 | 0.012 | 0.010 | 0.003 | à couper |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
