# Avocat du diable : « VGK sous −6 % au 28/01/2027 »

Comité du soir du 17/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. L'avocat désigné est `volatility-tail-strategist`, qui n'est pas l'auteur. Proposition de `europe-analyst` ([synthèse](../../meetings/2026-12-17/synthese-actions-par-zone.md)) : p 0,20 pour une naïve de 0,084, soit +11,6 pts (proposals_check.csv), seule du jour au-dessus de sa naïve.

**Thèse : la queue gauche de VGK n'est pas plus épaisse que l'historique. L'argument conditionnel qui la grossit repose sur un seul épisode, 2022.**

## 1. La volatilité n'est pas en régime de queue

Sur le dépôt (`get('VGK')`, 17/12), la volatilité réalisée sur 63 séances est de 17,9 %, contre une moyenne de 16,6 % sur 10 ans (74e percentile). Sur 21 séances, elle est de 19,6 %, contre 16,0 % (81e percentile). Sur les 10 ans entiers, les rendements quotidiens ont une volatilité de 18,7 %, au-dessus des 17,9 % actuels. C'est un peu au-dessus de la normale, rien qui ressemble à 2020 ou 2022.

## 2. L'euro faible n'épaissit presque pas la queue

Fréquence d'une baisse de plus de 6 % de VGK sur 42 jours calendaires, sur 10 ans (2 484 fenêtres) :

| condition au départ | fenêtres | fréquence |
|---|---|---|
| aucune (la naïve) | 2 484 | 0,084 |
| EUR/USD en baisse sur 63 séances | 1 334 | 0,104 |
| idem, hors premier semestre 2020 | 1 261 | 0,088 |
| EUR/USD sous sa moyenne 200 jours | 1 310 | 0,120 |
| EUR en baisse **et** volatilité 63 j ≥ 17,9 % | 325 | 0,191 |

Aujourd'hui, l'EUR/USD est à 1,0719, en baisse de 6,59 % sur 63 séances, contre une moyenne 200 jours à 1,1428. La seule ligne qui justifie 0,20 est la dernière, et elle ne vaut rien. Ses 62 baisses de plus de 6 % viennent **toutes de 2022** (62 sur 180 fenêtres). Les 57 fenêtres de 2020 et les 67 fenêtres de 2026 dans les mêmes conditions n'en comptent aucune. Les fenêtres se chevauchent : c'est un épisode, pas une fréquence.

## 3. La BCE : aucune donnée

Mes deux recherches web n'ont trouvé aucune source de moins de 72 h sur la décision du 17/12. Le dépôt donne un taux de dépôt de 2,50 %. Le PV signale une hausse de 25 pb attendue, mais par une source de plus de 72 h (Newsquawk, 14/12), qui n'est pas citable ici. L'argument central, « erreur de politique », n'a donc ni prix ni décision. Si la hausse était attendue, le marché l'a déjà intégrée : VGK a perdu 4,45 % sur un mois (dépôt).

Le pari du 18/11, « VGK positif au 17/02 » (p 0,55, naïve 0,69, bets_live.csv), est déjà sous sa naïve : ce pari ajoute une deuxième lecture baissière de VGK, de la même cause.

## Preuve contre moi

Une loi normale calibrée sur la volatilité de 63 séances (17,9 %, 28 séances jusqu'au 28/01) donne environ 0,15 pour une baisse de plus de 6 %. La naïve est plus basse que ce calcul simple. Sur 2005-2026, la fréquence conditionnée à un euro en baisse est de 0,143, parce qu'elle inclut 2008 et 2011. Si la BCE a monté ses taux ce soir face à un HICP à −2,0 écarts-types (bulletin § 5 bis), 2022 cesse d'être un cas isolé.

**Probabilité que je jugerais juste : 0,12.**

## Suite donnée par le CIO

L'avocat du diable l'emporte : à 0,12, l'écart à la naïve (0,084) tombe sous 5 points, et le seul chiffre qui justifie 0,20 vient d'un épisode unique (2022). VGK n'est pas adopté comme décision. Une seconde raison s'y ajoute : le modèle lit une décision du comité comme `direction × (2p − 1)` sans regarder le seuil (leçon du 15/12), si bien que « VGK sous −6 % à 0,20 » comme « VGK au-dessus de −6 % à 0,80 » entreraient tous deux comme une vue **positive** sur VGK, à l'inverse de l'intention. Un pari de queue ne peut pas passer par la famille « comité » tant que H64 n'est pas tranchée. Le pari de `europe-analyst` est enregistré à 0,20 pour son score (`2026-12-17-europe-analyst-1`).
