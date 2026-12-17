# Laboratoire de construction (H66-H69), 2026-12-17

## H66 : chaque famille mesurée actif par actif, à plusieurs horizons

IC en série temporelle (rang du score contre rendement futur normalisé par la volatilité), dates non chevauchantes ; t sur les mêmes dates. Lecture fixée avant le calcul : « lente » si |t| à 13 ou 26 semaines dépasse |t| à 1 semaine ; « sans preuve » si |t| < 2 à tous les horizons.

| famille | IC 1 sem. | IC 13 sem. | IC 26 sem. | t 1 sem. | t 26 sem. | lecture |
|---|---|---|---|---|---|---|
| carry | 0.020 | -0.005 | 0.035 | 0.036 | 0.294 | sans preuve |
| macro | -0.004 | -0.010 | -0.049 | 0.703 | -0.013 | sans preuve |
| micro | 0.011 | 0.034 | 0.062 | 0.822 | 1.044 | sans preuve |
| regime | -0.026 | 0.058 | 0.192 | -0.092 | 0.445 | sans preuve |
| trend | 0.035 | 0.003 | -0.069 | 5.720 | 2.241 | rapide |
| value | 0.008 | 0.018 | -0.002 | 0.731 | -0.475 | sans preuve |

Détail par classe d'actifs : `archive/quant_lab/family_ic_horizons.csv`.

## H67 : TREND est-il un vrai suivi de tendance ?

Corrélation mensuelle des rendements excédentaires (périodes communes). Lecture fixée : ≥ 0,5 avec le facteur TSMOM d'AQR → construction fidèle ; < 0,5 → implémentation suspecte. Source : AQR, « Time Series Momentum: Factors, Monthly » (Moskowitz, Ooi et Pedersen 2012), lu sans être stocké.

| index | TREND actuel | TREND H68 | mois |
|---|---|---|---|
| AQR TSMOM | 0.406 | 0.390 | 388.000 |
| DBMF | 0.651 | 0.672 | 90.000 |
| KMLM | 0.393 | 0.381 | 71.000 |

Verdict H67 : **implémentation suspecte**.

## H68 : TREND dimensionné sur sa covariance

Même signal, mêmes marchés, mêmes coûts ; seul le dimensionnement change. Confirmé si volatilité réalisée entre 8 % et 12 %, Sharpe ≥ actuel et perte maximale meilleure.

| index | from | annual return | volatility | Sharpe | max drawdown |
|---|---|---|---|---|---|
| actuel (cible/√n) | 1994-01 | 0.021 | 0.121 | 0.167 | -0.398 |
| H68 (covariance) | 1994-01 | 0.023 | 0.104 | 0.187 | -0.328 |

Verdict H68 : **confirmé**.

Effet sur le modèle (information, pas un critère) :

| index | annual return | volatility | Sharpe | Sharpe since 2019 | max drawdown |
|---|---|---|---|---|---|
| Modèle sans sélection, TREND actuel | 0.069 | 0.093 | 0.580 | 0.558 | -0.188 |
| Modèle sans sélection, TREND H68 | 0.069 | 0.094 | 0.573 | 0.561 | -0.189 |

## H69 : le modèle bat-il une allocation sans vues ?

ERC et HRP sans liquidités, sans stratégies maison ni sélection du gérant, ramenées chaque mois à la volatilité ex ante du 60/40 (levier ≤ 2, financé au taux des bons du Trésor), mêmes coûts.

| index | annual return | volatility | Sharpe | Sharpe since 2019 | max drawdown |
|---|---|---|---|---|---|
| Modèle sans sélection | 0.069 | 0.093 | 0.580 | 0.558 | -0.188 |
| ERC à la volatilité du 60/40 | 0.044 | 0.050 | 0.543 | 0.455 | -0.179 |
| HRP à la volatilité du 60/40 | 0.025 | 0.038 | 0.230 | -0.134 | -0.118 |
| 60/40 | 0.064 | 0.113 | 0.454 | 0.539 | -0.382 |

Verdict H69 : **le modèle bat les deux références**.
