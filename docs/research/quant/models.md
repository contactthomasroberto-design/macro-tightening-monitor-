# Laboratoire du modèle — 2026-12-19

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.80 contre 0.83 ; depuis 2019 0.78 contre 0.82 ; drawdown maximal -15.9 % contre -17.4 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal +1.2 pt, 2022 +0.9 % contre +1.1 %, Sharpe -0.021.
- **H62** (un modèle plus simple fait aussi bien) : **confirmée** — H62 tendance seule, H62 tendance + macro.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : regime, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.70 contre 0.83 avec la sélection et 0.50 pour le 60/40 ; depuis 2019 0.64 contre 0.82 et 0.56. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 0.028 | 0.084 | 1.708 | 0.037 | 3.882 | 0.553 | 1145 | 2005-01 | 0.300 | 0.384 |
| macro | -0.055 | 0.045 | 0.971 | 0.030 | 2.577 | 0.541 | 1145 | 2005-01 | 0.200 | 0.180 |
| value | 0.036 | 0.020 | 0.750 | -0.019 | -2.460 | 0.475 | 1145 | 2005-01 | 0.100 | 0.019 |
| micro | 0.080 | 0.156 | 2.084 | 0.016 | 1.167 | 0.518 | 1127 | 2005-01 | 0.200 | 0.044 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| macro | alt | 506 | 10.623 | 0.032 | 2.322 | 0.059 | 1.465 |
| macro | bond | 1145 | 4.874 | -0.024 | -1.131 | 0.046 | 0.465 |
| macro | credit | 991 | 3.864 | 0.019 | 0.985 | 0.136 | 1.606 |
| macro | fx | 1035 | 3.998 | 0.005 | 0.267 | -0.088 | -1.173 |
| macro | real | 1088 | 5.506 | 0.005 | 0.329 | 0.060 | 0.935 |
| macro | sector | 1145 | 5.940 | 0.011 | 0.733 | 0.072 | 1.345 |
| macro | style | 713 | 4.982 | 0.012 | 0.668 | 0.041 | 0.673 |
| micro | semis | 1128 | 5.998 | 0.016 | 1.150 | 0.156 | 2.084 |
| trend | alt | 877 | 8.418 | 0.039 | 2.426 | 0.097 | 1.413 |
| trend | bond | 1145 | 5.832 | -0.030 | -1.811 | 0.031 | 0.348 |
| trend | credit | 943 | 3.857 | -0.010 | -0.478 | 0.112 | 1.387 |
| trend | equity | 1145 | 8.260 | 0.034 | 2.547 | 0.189 | 2.257 |
| trend | fx | 987 | 3.998 | 0.035 | 1.747 | 0.012 | 0.136 |
| trend | real | 1040 | 6.391 | 0.030 | 1.886 | 0.014 | 0.235 |
| trend | sector | 1145 | 5.898 | 0.024 | 1.665 | 0.051 | 0.803 |
| trend | semis | 1145 | 5.997 | 0.040 | 2.698 | 0.152 | 1.680 |
| trend | style | 665 | 4.980 | 0.037 | 1.607 | 0.073 | 0.988 |
| value | equity | 1145 | 7.647 | -0.022 | -1.637 | 0.055 | 1.111 |
| value | fx | 801 | 3.998 | -0.025 | -1.179 | -0.115 | -1.432 |
| value | real | 843 | 4.402 | 0.057 | 2.678 | 0.069 | 0.968 |
| value | sector | 1145 | 5.690 | -0.040 | -2.844 | -0.059 | -1.002 |
| value | style | 479 | 4.973 | 0.008 | 0.326 | 0.121 | 1.685 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.091 | 0.087 | 0.089 | 0.097 | 0.095 | 0.028 | 0.076 | 0.080 | 0.078 | 0.062 | 0.078 | 0.076 | 0.078 | 0.076 | 0.076 | 0.065 |
| volatility | 0.095 | 0.093 | 0.096 | 0.097 | 0.096 | 0.018 | 0.094 | 0.096 | 0.095 | 0.089 | 0.095 | 0.094 | 0.095 | 0.094 | 0.094 | 0.113 |
| Sharpe | 0.832 | 0.805 | 0.811 | 0.872 | 0.865 | 0.804 | 0.697 | 0.719 | 0.709 | 0.582 | 0.707 | 0.697 | 0.710 | 0.696 | 0.697 | 0.502 |
| Sharpe since 2019 | 0.818 | 0.775 | 0.780 | 0.885 | 0.822 | 0.608 | 0.645 | 0.668 | 0.624 | 0.461 | 0.639 | 0.645 | 0.627 | 0.643 | 0.645 | 0.561 |
| max drawdown | -0.174 | -0.159 | -0.162 | -0.176 | -0.166 | -0.046 | -0.193 | -0.179 | -0.183 | -0.201 | -0.191 | -0.193 | -0.183 | -0.193 | -0.193 | -0.382 |
| 2022 | 0.011 | -0.081 | 0.009 | 0.011 | -0.001 | 0.001 | 0.027 | 0.015 | 0.009 | -0.087 | 0.034 | 0.027 | 0.009 | 0.027 | 0.027 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.115 | -0.183 | -0.007 | -0.114 | garde sa place |
| macro | 0.010 | -0.006 | 0.003 | 0.007 | garde sa place |
| regime | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
| value | 0.013 | -0.018 | 0.011 | -0.019 | garde sa place |
| carry | -0.001 | -0.002 | 0.000 | 0.000 | garde sa place |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
