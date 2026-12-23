# Laboratoire de construction (H66-H69), 2026-12-23

## H66 : chaque famille mesurée actif par actif, à plusieurs horizons

IC en série temporelle (rang du score contre rendement futur normalisé par la volatilité), dates non chevauchantes ; t sur les mêmes dates. Lecture fixée avant le premier calcul : « lente » si l'IC à 26 semaines est positif et dépasse l'IC à 1 semaine ; « sans preuve » si |t| < 2 à tous les horizons.

| famille | IC 1 sem. | IC 13 sem. | IC 26 sem. | t 1 sem. | t 26 sem. | lecture |
|---|---|---|---|---|---|---|
| carry | 0.023 | -0.007 | 0.036 | 0.026 | 0.221 | sans preuve |
| macro | -0.003 | -0.011 | -0.048 | 0.720 | 0.012 | sans preuve |
| micro | 0.011 | 0.034 | 0.061 | 0.783 | 1.006 | sans preuve |
| regime | -0.027 | 0.062 | 0.189 | -0.134 | 0.430 | sans preuve |
| trend | 0.035 | 0.004 | -0.068 | 5.716 | 2.264 | rapide |
| value | 0.008 | 0.021 | -0.002 | 0.729 | -0.479 | sans preuve |

Détail par classe d'actifs : `archive/quant_lab/family_ic_horizons.csv`.

## H67 : TREND est-il un vrai suivi de tendance ?

Corrélation mensuelle des rendements excédentaires (périodes communes). Lecture fixée : ≥ 0,5 avec le facteur TSMOM d'AQR → construction fidèle ; < 0,5 → implémentation suspecte. Source : AQR, « Time Series Momentum: Factors, Monthly » (Moskowitz, Ooi et Pedersen 2012), lu sans être stocké.

| index | TREND actuel | TREND H68 | mois |
|---|---|---|---|
| AQR TSMOM | 0.390 | 0.390 | 388.000 |
| DBMF | 0.672 | 0.672 | 90.000 |
| KMLM | 0.381 | 0.381 | 71.000 |

Verdict H67 : **implémentation suspecte**.

## H68 : TREND dimensionné sur sa covariance

Même signal, mêmes marchés, mêmes coûts ; seul le dimensionnement change. Confirmé si volatilité réalisée entre 8 % et 12 %, Sharpe ≥ actuel et perte maximale meilleure.

| index | from | annual return | volatility | Sharpe | max drawdown |
|---|---|---|---|---|---|
| actuel (cible/√n) | 1994-01 | 0.022 | 0.104 | 0.184 | -0.328 |
| H68 (covariance) | 1994-01 | 0.022 | 0.104 | 0.184 | -0.328 |

Verdict H68 : **non confirmé**.

Effet sur le modèle (information, pas un critère) :

| index | annual return | volatility | Sharpe | Sharpe since 2019 | max drawdown |
|---|---|---|---|---|---|
| Modèle sans sélection, TREND actuel | 0.069 | 0.094 | 0.576 | 0.570 | -0.189 |
| Modèle sans sélection, TREND H68 | 0.069 | 0.094 | 0.576 | 0.570 | -0.189 |

## H69 : le modèle bat-il une allocation sans vues ?

ERC et HRP sans liquidités, sans stratégies maison ni sélection du gérant, ramenées chaque mois à la volatilité ex ante du 60/40 (levier ≤ 2, financé au taux des bons du Trésor), mêmes coûts.

| index | annual return | volatility | Sharpe | Sharpe since 2019 | max drawdown |
|---|---|---|---|---|---|
| Modèle sans sélection | 0.069 | 0.094 | 0.576 | 0.570 | -0.189 |
| ERC à la volatilité du 60/40 | 0.043 | 0.051 | 0.526 | 0.395 | -0.179 |
| HRP à la volatilité du 60/40 | 0.025 | 0.038 | 0.226 | -0.145 | -0.118 |
| 60/40 | 0.065 | 0.113 | 0.463 | 0.564 | -0.382 |

Verdict H69 : **le modèle bat les deux références**.
