# Laboratoire du modèle — 2026-12-26

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.69 contre 0.75 ; depuis 2019 0.68 contre 0.80 ; drawdown maximal -15.9 % contre -17.5 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -0.0 pt, 2022 -2.2 % contre -2.4 %, Sharpe -0.035.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : macro, value, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.58 contre 0.75 avec la sélection et 0.47 pour le 60/40 ; depuis 2019 0.58 contre 0.80 et 0.57. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.022 | 0.079 | 1.608 | 0.035 | 3.779 | 0.547 | 1146 | 2005-01 | 0.300 | 0.371 |
| macro | -0.053 | 0.034 | 0.752 | 0.030 | 2.738 | 0.541 | 1146 | 2005-01 | 0.200 | 0.191 |
| regime | 0.006 | -0.019 | -0.733 | 0.006 | 0.726 | 0.526 | 1146 | 2005-01 | 0.150 | 0.000 |
| value | 0.036 | 0.014 | 0.528 | -0.019 | -2.460 | 0.475 | 1146 | 2005-01 | 0.100 | 0.014 |
| carry | 0.209 | 0.066 | 1.043 | 0.061 | 3.546 | 0.539 | 1146 | 2005-01 | 0.150 | 0.177 |
| micro | 0.005 | 0.136 | 1.839 | 0.016 | 1.154 | 0.518 | 1128 | 2005-01 | 0.200 | 0.033 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1146 | 5.000 | 0.042 | 2.319 | -0.060 | -0.778 |
| carry | fx | 376 | 3.000 | 0.136 | 3.395 | 0.154 | 1.490 |
| macro | alt | 507 | 10.625 | 0.053 | 3.855 | 0.076 | 1.936 |
| macro | bond | 1146 | 5.874 | 0.008 | 0.482 | 0.043 | 0.543 |
| macro | credit | 992 | 3.864 | 0.023 | 1.170 | 0.150 | 1.774 |
| macro | fx | 1036 | 3.998 | 0.004 | 0.222 | -0.069 | -0.925 |
| macro | real | 1089 | 6.419 | 0.005 | 0.332 | -0.030 | -0.544 |
| macro | sector | 1146 | 5.940 | 0.013 | 0.946 | -0.009 | -0.164 |
| macro | style | 714 | 4.982 | 0.018 | 0.945 | 0.046 | 0.727 |
| micro | semis | 1129 | 5.998 | 0.016 | 1.137 | 0.136 | 1.839 |
| regime | alt | 721 | 7.580 | 0.020 | 1.199 | -0.083 | -1.597 |
| regime | bond | 1054 | 5.646 | 0.008 | 0.502 | -0.012 | -0.150 |
| regime | credit | 775 | 3.841 | 0.009 | 0.431 | 0.019 | 0.240 |
| regime | equity | 1144 | 7.733 | -0.027 | -2.132 | -0.014 | -0.296 |
| regime | fx | 816 | 3.999 | -0.009 | -0.435 | -0.062 | -0.797 |
| regime | real | 883 | 6.264 | -0.017 | -1.124 | -0.101 | -1.417 |
| regime | sector | 1146 | 5.729 | 0.017 | 1.162 | 0.018 | 0.263 |
| regime | semis | 1146 | 5.736 | -0.001 | -0.093 | -0.043 | -0.538 |
| regime | style | 507 | 4.976 | 0.030 | 1.421 | 0.012 | 0.188 |
| trend | alt | 878 | 8.423 | 0.039 | 2.425 | 0.097 | 1.415 |
| trend | bond | 1146 | 5.832 | -0.029 | -1.787 | 0.051 | 0.586 |
| trend | credit | 944 | 3.857 | -0.009 | -0.447 | 0.119 | 1.473 |
| trend | equity | 1146 | 8.261 | 0.033 | 2.517 | 0.171 | 2.026 |
| trend | fx | 988 | 3.998 | 0.034 | 1.705 | -0.012 | -0.134 |
| trend | real | 1041 | 6.392 | 0.030 | 1.878 | -0.003 | -0.046 |
| trend | sector | 1146 | 5.898 | 0.024 | 1.660 | 0.043 | 0.683 |
| trend | semis | 1146 | 5.997 | 0.039 | 2.675 | 0.130 | 1.441 |
| trend | style | 666 | 4.980 | 0.037 | 1.608 | 0.063 | 0.872 |
| value | equity | 1146 | 7.648 | -0.023 | -1.655 | 0.045 | 0.900 |
| value | fx | 802 | 3.998 | -0.025 | -1.167 | -0.119 | -1.487 |
| value | real | 844 | 4.403 | 0.057 | 2.672 | 0.048 | 0.694 |
| value | sector | 1146 | 5.690 | -0.040 | -2.880 | -0.073 | -1.208 |
| value | style | 480 | 4.973 | 0.011 | 0.415 | 0.125 | 1.722 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.088 | 0.079 | 0.085 | 0.086 | 0.088 | 0.023 | 0.069 | 0.072 | 0.070 | 0.061 | 0.070 | 0.069 | 0.073 | 0.069 | 0.069 | 0.065 |
| volatility | 0.096 | 0.091 | 0.096 | 0.097 | 0.096 | 0.010 | 0.094 | 0.096 | 0.095 | 0.088 | 0.093 | 0.094 | 0.094 | 0.095 | 0.094 | 0.113 |
| Sharpe | 0.753 | 0.691 | 0.718 | 0.726 | 0.750 | 0.563 | 0.580 | 0.596 | 0.583 | 0.525 | 0.593 | 0.579 | 0.615 | 0.571 | 0.580 | 0.466 |
| Sharpe since 2019 | 0.797 | 0.679 | 0.758 | 0.774 | 0.755 | 0.561 | 0.578 | 0.590 | 0.562 | 0.475 | 0.608 | 0.541 | 0.600 | 0.590 | 0.578 | 0.572 |
| max drawdown | -0.175 | -0.159 | -0.175 | -0.176 | -0.162 | -0.033 | -0.188 | -0.179 | -0.179 | -0.214 | -0.197 | -0.194 | -0.176 | -0.184 | -0.188 | -0.382 |
| 2022 | -0.024 | -0.105 | -0.022 | -0.002 | -0.001 | 0.001 | -0.004 | 0.002 | 0.011 | -0.100 | -0.019 | 0.007 | -0.015 | 0.002 | -0.004 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.055 | -0.103 | -0.026 | -0.095 | garde sa place |
| macro | 0.013 | 0.030 | -0.009 | -0.015 | à couper |
| regime | -0.001 | -0.037 | -0.006 | 0.011 | garde sa place |
| value | 0.036 | 0.022 | 0.012 | -0.010 | à couper |
| carry | -0.009 | 0.012 | 0.004 | 0.006 | garde sa place |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
