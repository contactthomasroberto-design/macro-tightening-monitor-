# Laboratoire du modèle — 2027-01-02

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/model_lab.py). Hypothèses H60 à H62 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record. Une hypothèse confirmée ne change rien d'elle-même : le propriétaire décide, puis une nouvelle version du modèle est publiée.*

## Verdicts

- **H60** (confiance calibrée sur l'IC de chaque famille) : **rejetée** — Sharpe 0.69 contre 0.75 ; depuis 2019 0.67 contre 0.78 ; drawdown maximal -16.0 % contre -17.4 %.
- **H61** (planchers TREND 10 % et CRISIS 5 %) : **rejetée** — drawdown maximal +0.0 pt, 2022 -2.8 % contre -2.6 %, Sharpe -0.041.
- **H62** (un modèle plus simple fait aussi bien) : **rejetée** — aucun modèle réduit n'atteint les deux seuils.
- **H63** (une famille dont le retrait ne dégrade ni le Sharpe 2005-2026 ni celui depuis 2019 n'a pas sa place) : à couper : macro, value, micro. Budget de complexité : 7 familles actives pour un maximum de 7. Mesuré sans la sélection 2026 du propriétaire.
- **Sans la sélection 2026 du propriétaire** (semi-conducteurs par SOXX seul) : Sharpe 0.57 contre 0.75 avec la sélection et 0.46 pour le 60/40 ; depuis 2019 0.56 contre 0.78 et 0.55. C'est la comparaison honnête : un backtest qui tient depuis 2005 des titres choisis en 2026 sait déjà qu'ils ont monté.

## 1. Bulletin des familles de signaux

IC = corrélation de rang, chaque semaine, entre les scores d'une famille et les rendements de la semaine suivante, sur tout l'univers. Un IC moyen de 0,02 à 0,05 tenu dans la durée est déjà utile ; t > 2 = significatif. « confiance (IC rule) » = ce que la règle H60 donnerait aujourd'hui.

| famille | IC 13w | IC 52w | t 52w | IC full | t full | hit rate | weeks | from | confidence (set) | confidence (IC rule) |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | -0.040 | 0.075 | 1.529 | 0.035 | 3.781 | 0.548 | 1147 | 2005-01 | 0.300 | 0.384 |
| macro | -0.051 | 0.024 | 0.550 | 0.030 | 2.733 | 0.541 | 1147 | 2005-01 | 0.200 | 0.188 |
| regime | 0.006 | -0.025 | -0.985 | 0.006 | 0.715 | 0.525 | 1147 | 2005-01 | 0.150 | 0.000 |
| value | 0.064 | 0.018 | 0.686 | -0.019 | -2.439 | 0.475 | 1147 | 2005-01 | 0.100 | 0.020 |
| carry | 0.213 | 0.069 | 1.086 | 0.062 | 3.565 | 0.540 | 1147 | 2005-01 | 0.150 | 0.173 |
| micro | 0.038 | 0.120 | 1.645 | 0.016 | 1.150 | 0.517 | 1129 | 2005-01 | 0.200 | 0.032 |

### Par classe d'actifs

Le même IC calculé à l'intérieur de chaque poche (au moins 3 instruments par semaine) : une famille peut fonctionner sur une classe et pas sur une autre. Information pour le comité et le propriétaire ; les confiances du modèle ne changent pas.

| family | group | weeks | assets | IC full | t full | IC 52w | t 52w |
|---|---|---|---|---|---|---|---|
| carry | bond | 1147 | 5.000 | 0.042 | 2.302 | -0.054 | -0.708 |
| carry | fx | 377 | 3.000 | 0.137 | 3.427 | 0.154 | 1.490 |
| macro | alt | 508 | 10.628 | 0.053 | 3.821 | 0.076 | 1.936 |
| macro | bond | 1147 | 5.874 | 0.009 | 0.523 | 0.043 | 0.543 |
| macro | credit | 993 | 3.864 | 0.023 | 1.202 | 0.150 | 1.774 |
| macro | fx | 1037 | 3.998 | 0.003 | 0.179 | -0.069 | -0.925 |
| macro | real | 1090 | 6.419 | 0.005 | 0.387 | -0.020 | -0.345 |
| macro | sector | 1147 | 5.940 | 0.013 | 0.965 | -0.003 | -0.061 |
| macro | style | 715 | 4.982 | 0.017 | 0.887 | 0.026 | 0.406 |
| micro | semis | 1130 | 5.998 | 0.016 | 1.134 | 0.120 | 1.645 |
| regime | alt | 722 | 7.586 | 0.022 | 1.314 | -0.088 | -1.717 |
| regime | bond | 1055 | 5.646 | 0.009 | 0.520 | -0.015 | -0.192 |
| regime | credit | 776 | 3.841 | 0.010 | 0.443 | 0.031 | 0.386 |
| regime | equity | 1145 | 7.734 | -0.027 | -2.155 | -0.027 | -0.558 |
| regime | fx | 817 | 3.999 | -0.008 | -0.389 | -0.062 | -0.797 |
| regime | real | 884 | 6.265 | -0.016 | -1.086 | -0.109 | -1.560 |
| regime | sector | 1147 | 5.729 | 0.017 | 1.174 | 0.019 | 0.279 |
| regime | semis | 1147 | 5.737 | -0.002 | -0.134 | -0.069 | -0.871 |
| regime | style | 508 | 4.976 | 0.032 | 1.532 | 0.033 | 0.520 |
| trend | alt | 879 | 8.427 | 0.039 | 2.423 | 0.099 | 1.445 |
| trend | bond | 1147 | 5.833 | -0.029 | -1.747 | 0.048 | 0.563 |
| trend | credit | 945 | 3.857 | -0.008 | -0.405 | 0.119 | 1.473 |
| trend | equity | 1147 | 8.262 | 0.033 | 2.520 | 0.161 | 1.921 |
| trend | fx | 989 | 3.998 | 0.035 | 1.754 | 0.027 | 0.314 |
| trend | real | 1042 | 6.393 | 0.030 | 1.886 | 0.014 | 0.248 |
| trend | sector | 1147 | 5.898 | 0.025 | 1.698 | 0.056 | 0.877 |
| trend | semis | 1147 | 5.997 | 0.039 | 2.653 | 0.104 | 1.172 |
| trend | style | 667 | 4.981 | 0.036 | 1.579 | 0.040 | 0.548 |
| value | equity | 1147 | 7.650 | -0.022 | -1.631 | 0.042 | 0.849 |
| value | fx | 803 | 3.998 | -0.026 | -1.190 | -0.119 | -1.487 |
| value | real | 845 | 4.404 | 0.058 | 2.704 | 0.077 | 1.140 |
| value | sector | 1147 | 5.690 | -0.040 | -2.863 | -0.055 | -0.927 |
| value | style | 481 | 4.973 | 0.010 | 0.407 | 0.121 | 1.671 |

## 2. Le modèle actuel et les variantes (walk-forward, mêmes coûts, mêmes semaines)

| index | Modèle actuel | H60 confiance par IC | H61 planchers TREND/CRISIS | H62 tendance seule | H62 tendance + macro | H62 parité de risque (ERC) | Sans sélection : modèle complet | Sans sélection : tendance seule | Sans sélection : tendance + macro | H63 sans trend | H63 sans macro | H63 sans regime | H63 sans value | H63 sans carry | H63 sans micro | 60/40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| annual return | 0.087 | 0.079 | 0.083 | 0.086 | 0.088 | 0.023 | 0.069 | 0.072 | 0.070 | 0.061 | 0.070 | 0.069 | 0.074 | 0.067 | 0.069 | 0.065 |
| volatility | 0.096 | 0.092 | 0.095 | 0.097 | 0.096 | 0.010 | 0.094 | 0.096 | 0.095 | 0.088 | 0.093 | 0.094 | 0.094 | 0.094 | 0.094 | 0.113 |
| Sharpe | 0.746 | 0.686 | 0.705 | 0.722 | 0.750 | 0.553 | 0.571 | 0.591 | 0.581 | 0.519 | 0.586 | 0.573 | 0.618 | 0.558 | 0.571 | 0.458 |
| Sharpe since 2019 | 0.777 | 0.670 | 0.724 | 0.764 | 0.759 | 0.533 | 0.557 | 0.578 | 0.555 | 0.458 | 0.593 | 0.528 | 0.609 | 0.588 | 0.557 | 0.551 |
| max drawdown | -0.174 | -0.160 | -0.174 | -0.176 | -0.161 | -0.033 | -0.190 | -0.179 | -0.178 | -0.214 | -0.198 | -0.194 | -0.175 | -0.196 | -0.190 | -0.382 |
| 2022 | -0.026 | -0.105 | -0.028 | -0.003 | 0.004 | 0.001 | -0.004 | 0.002 | 0.012 | -0.100 | -0.019 | 0.007 | -0.014 | -0.000 | -0.004 | -0.159 |

## 3. Chaque famille mérite-t-elle sa place ? (H63, retrait d'une famille à la fois)

Écart du modèle sans la famille contre le modèle actuel (Δ négatif = la famille aide). Une famille « à couper » est signalée au propriétaire, qui décide ; le modèle ne change pas de lui-même.

| family | d_sharpe | d_sharpe_recent | d_max_drawdown | d_2022 | verdict |
|---|---|---|---|---|---|
| trend | -0.052 | -0.099 | -0.024 | -0.096 | garde sa place |
| macro | 0.015 | 0.035 | -0.008 | -0.015 | à couper |
| regime | 0.002 | -0.029 | -0.004 | 0.011 | garde sa place |
| value | 0.047 | 0.052 | 0.014 | -0.010 | à couper |
| carry | -0.013 | 0.031 | -0.006 | 0.004 | garde sa place |
| micro | 0.000 | 0.000 | 0.000 | 0.000 | à couper |
