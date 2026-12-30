# Laboratoire du modèle — 2026-12-30

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.69 contre 0.75 ; depuis 2019 0.68 contre 0.79 ; drawdown maximal -15.9 % contre -17.4 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal -0.1 pt, 2022 -2.4 % contre -2.3 %, Sharpe -0.037.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : macro, value, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.58 contre 0.75 avec la sélection et 0.46 pour le 60/40 ; depuis 2019 0.58 contre 0.79 et 0.57. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.024 | 0.079 | 1.608 | 0.035 | 3.799 | 0.548 | 1147 | 2005-01 | 0.300 | 0.392 |
| macro | -0.070 | 0.020 | 0.439 | 0.030 | 2.713 | 0.541 | 1147 | 2005-01 | 0.200 | 0.181 |
| regime | 0.011 | -0.024 | -0.948 | 0.006 | 0.727 | 0.526 | 1147 | 2005-01 | 0.150 | 0.000 |
| value | 0.047 | 0.014 | 0.527 | -0.019 | -2.464 | 0.474 | 1147 | 2005-01 | 0.100 | 0.016 |
| carry | 0.243 | 0.076 | 1.186 | 0.062 | 3.583 | 0.540 | 1147 | 2005-01 | 0.150 | 0.177 |
| micro | 0.004 | 0.112 | 1.513 | 0.016 | 1.122 | 0.518 | 1129 | 2005-01 | 0.200 | 0.025 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1147 | 5.000 | 0.042 | 2.302 | -0.054 | -0.708 |
| carry | fx | 377 | 3.000 | 0.137 | 3.427 | 0.154 | 1.490 |
| macro | alt | 508 | 10.628 | 0.053 | 3.873 | 0.082 | 2.130 |
| macro | bond | 1147 | 5.874 | 0.009 | 0.514 | 0.040 | 0.504 |
| macro | credit | 993 | 3.864 | 0.023 | 1.186 | 0.144 | 1.711 |
| macro | fx | 1037 | 3.998 | 0.003 | 0.179 | -0.069 | -0.925 |
| macro | real | 1090 | 6.419 | 0.005 | 0.323 | -0.039 | -0.710 |
| macro | sector | 1147 | 5.940 | 0.013 | 0.951 | -0.008 | -0.143 |
| macro | style | 715 | 4.982 | 0.017 | 0.907 | 0.031 | 0.488 |
| micro | semis | 1130 | 5.998 | 0.016 | 1.106 | 0.112 | 1.513 |
| regime | alt | 722 | 7.586 | 0.016 | 0.998 | -0.093 | -1.816 |
| regime | bond | 1055 | 5.646 | 0.009 | 0.523 | -0.014 | -0.178 |
| regime | credit | 776 | 3.841 | 0.009 | 0.431 | 0.027 | 0.338 |
| regime | equity | 1145 | 7.734 | -0.027 | -2.157 | -0.027 | -0.571 |
| regime | fx | 817 | 3.999 | -0.008 | -0.389 | -0.062 | -0.797 |
| regime | real | 884 | 6.265 | -0.016 | -1.086 | -0.109 | -1.560 |
| regime | sector | 1147 | 5.729 | 0.017 | 1.181 | 0.021 | 0.312 |
| regime | semis | 1147 | 5.737 | -0.002 | -0.137 | -0.070 | -0.882 |
| regime | style | 508 | 4.976 | 0.032 | 1.515 | 0.029 | 0.465 |
| trend | alt | 879 | 8.427 | 0.040 | 2.454 | 0.108 | 1.569 |
| trend | bond | 1147 | 5.833 | -0.029 | -1.735 | 0.049 | 0.574 |
| trend | credit | 945 | 3.857 | -0.009 | -0.436 | 0.108 | 1.348 |
| trend | equity | 1147 | 8.262 | 0.034 | 2.543 | 0.169 | 2.010 |
| trend | fx | 989 | 3.998 | 0.035 | 1.754 | 0.027 | 0.314 |
| trend | real | 1042 | 6.393 | 0.031 | 1.911 | 0.023 | 0.384 |
| trend | sector | 1147 | 5.898 | 0.025 | 1.695 | 0.055 | 0.863 |
| trend | semis | 1147 | 5.997 | 0.039 | 2.623 | 0.096 | 1.058 |
| trend | style | 667 | 4.981 | 0.036 | 1.593 | 0.044 | 0.606 |
| value | equity | 1147 | 7.650 | -0.023 | -1.686 | 0.025 | 0.506 |
| value | fx | 803 | 3.998 | -0.026 | -1.190 | -0.119 | -1.487 |
| value | real | 845 | 4.404 | 0.058 | 2.704 | 0.077 | 1.140 |
| value | sector | 1147 | 5.690 | -0.040 | -2.859 | -0.054 | -0.907 |
| value | style | 481 | 4.973 | 0.011 | 0.423 | 0.125 | 1.722 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.088 | 0.079 | 0.084 | 0.087 | 0.088 | 0.023 | 0.069 | 0.068 | 0.070 | 0.061 | 0.070 | 0.069 | 0.073 | 0.067 | 0.069 | 0.065 |
| volatility | 0.096 | 0.091 | 0.096 | 0.097 | 0.096 | 0.010 | 0.094 | 0.095 | 0.095 | 0.088 | 0.093 | 0.094 | 0.094 | 0.094 | 0.094 | 0.113 |
| Sharpe | 0.751 | 0.690 | 0.714 | 0.728 | 0.753 | 0.561 | 0.577 | 0.555 | 0.583 | 0.521 | 0.593 | 0.578 | 0.612 | 0.559 | 0.577 | 0.464 |
| Sharpe since 2019 | 0.790 | 0.676 | 0.751 | 0.778 | 0.767 | 0.556 | 0.575 | 0.505 | 0.561 | 0.462 | 0.607 | 0.540 | 0.603 | 0.592 | 0.575 | 0.565 |
| max drawdown | -0.174 | -0.159 | -0.175 | -0.176 | -0.161 | -0.033 | -0.189 | -0.179 | -0.179 | -0.214 | -0.199 | -0.194 | -0.175 | -0.196 | -0.189 | -0.382 |
| 2022 | -0.023 | -0.104 | -0.024 | -0.003 | 0.004 | 0.001 | -0.003 | 0.001 | 0.011 | -0.099 | -0.019 | 0.007 | -0.014 | 0.001 | -0.003 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.057 | -0.113 | -0.025 | -0.096 | garde sa place |
| macro | 0.016 | 0.032 | -0.010 | -0.016 | à couper |
| regime | 0.001 | -0.036 | -0.005 | 0.010 | garde sa place |
| value | 0.035 | 0.028 | 0.015 | -0.010 | à couper |
| carry | -0.018 | 0.017 | -0.007 | 0.004 | garde sa place |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
