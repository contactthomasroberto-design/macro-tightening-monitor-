# Pari bientôt à échéance : 2026-11-18-semis-tech-analyst-1

*Préparé par GitHub (scripts/evening_prep.py). À compléter par `semis-tech-analyst` en réunion de desk.*

- **Pari** : Nvidia finit l'année au-dessus de son cours du 17/11 après des résultats battus.
- **Cible** : `NVDA` (rendement depuis le 2026-11-18), au-dessus de +0.00 %
- **Probabilité annoncée** : 55 %
- **Échéance** : 2026-12-31
- **Aujourd'hui** : -9.32 % (contre le pari)

## À compléter par l'auteur

1. La thèse tient-elle encore, pour les raisons annoncées ?
   Non. Le titre est à −7,22 % depuis le 18/11, à trois séances de l'échéance (29, 30 et 31/12). Les résultats battus ont été dominés par le facteur secteur et le facteur politique : projet de loi sur les puces destinées à la Chine, recul des fabricants de puces (News du desk, Reuters, 28/12) et inculpation par Singapour de Megaspeed, ancien client de Nvidia (CNBC, 27/12 : https://www.cnbc.com/2026/12/28/singapore-megaspeed-charges-nvidia-servers.html). Le titre a repris une partie du terrain depuis le −19 % noté le 15/12, mais pas assez.
2. L'invalidation a-t-elle été touchée ?
   Le pari n'a aucune invalidation écrite (bets_live.csv). Le seul repère est le seuil, un rendement de 0 depuis le 18/11 : il est franchi à la baisse depuis plusieurs semaines.
3. Avec ce qu'on sait aujourd'hui, quelle probabilité donnerais-tu ? (le pari enregistré ne change pas)
   Environ 0,08. Il faut près de +7,8 % en trois séances, dans un secteur sous pression politique et alors que le modèle est négatif sur NVDA (−1,7 pt, trend 73 %). C'est un jugement, pas un calcul de fréquence.
4. Leçon provisoire.
   À 0,55 contre une naïve de 0,65, ce pari « haussier » était en réalité moins probable que l'histoire. Il était donc baissier dans les faits, mais mal étiqueté et sans invalidation. Pour la suite : comparer à la naïve avant de nommer le sens du pari ; écrire une invalidation sur une série du magasin (par exemple, NVDA à plus de −5 % depuis l'entrée) ; ne pas étendre un catalyseur d'une séance (les résultats) à un horizon de six semaines exposé au risque d'export.

- 29/12/2026 : NVDA clôture à 140,99 $ (−0,6 %), soit −6,45 % depuis les 150,72 $ du 18/11 (snapshot/live/data.parquet) : il faut environ +6,9 % en deux séances ; probabilité revue à environ 0,05 (jugement). Le −7,22 % écrit le 28/12 ne se retrouve pas dans le magasin (141,85 $ le 28/12, soit −5,9 %) : signalé à data-quality-engineer.
- 30/12/2026 : NVDA 137,145 $ au point de séance du 30/12 (relevé de 16:52 UTC, pas une clôture), soit **−2,12 % sur le jour** contre la clôture du 29/12 (140,11 $) et **−9,01 %** depuis les 150,72 $ du 18/11 (snapshot/live/data.parquet) ; il faut environ +9,9 % d'ici la clôture du 31/12 ; probabilité revue à environ 0,02 (jugement). Correction : la clôture du 29/12 dans le magasin est 140,11 $ (−7,04 %), et non 140,99 $ (−6,45 %) comme écrit la veille, sans doute un point de séance. Pari non modifié.
