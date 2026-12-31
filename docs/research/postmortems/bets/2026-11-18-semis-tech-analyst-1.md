# Post-mortem du pari 2026-11-18-semis-tech-analyst-1

**semis-tech-analyst**, le 2026-11-18 : « Nvidia finit l'année au-dessus de son cours du 17/11 après des résultats battus. »

| | |
|---|---|
| Cible | NVDA (rendement) au-dessus de +0.00 % |
| Horizon | 2026-12-31 |
| Probabilité annoncée | 55 % |
| Réalisé | -9.95 % |
| Résultat | non (faux) |
| Score de Brier du pari | 0.303 (0 = parfait, 0,25 = pile ou face) |
| Source | docs/research/daily/2026-11-18.md |

Constaté par le code à partir des données, sans jugement humain (scripts/process_controls.py).

## À compléter par le comité (séance suivante)
- La thèse était-elle juste pour les bonnes raisons ? (relire la note source)
  - *Réponse proposée par le desk Secteurs (31/12/2026)* : non. La thèse écrite (« au-dessus après des résultats battus ») était fausse, et la note source (docs/research/daily/2026-11-18.md) contenait déjà les raisons de s'en méfier : marge brute du T4 guidée à 71-72 % contre 74,8 %, HSBC à Conserver (14/11), règle BIS du 16/11, et une conclusion « Nvidia légèrement positif » à 45 % de confiance seulement. La baisse est venue du secteur et de la politique d'export (projet de loi sur les puces destinées à la Chine, inculpation de Megaspeed, CNBC 27/12 ; voir docs/research/postmortems/upcoming/2026-11-18-semis-tech-analyst-1.md). Le résultat donne pourtant raison à la vraie opinion : à 0,55 contre une naïve de 0,65, le pari était moins haussier que l'histoire. C'était juste dans les faits, mais pour une raison que l'auteur n'avait pas écrite. Autre défaut : le libellé vise le cours du 17/11 (155,21 $ au magasin), alors que la cible est mesurée depuis le 18/11 (150,72 $). Le pari est perdu sur les deux références.
- Le niveau d'invalidation a-t-il été touché avant l'échéance ?
  - *Réponse proposée* : aucune invalidation n'était écrite (bets_live.csv). Le seul repère, le seuil de 0 depuis le 18/11, est franchi à la baisse depuis plusieurs semaines : −19 % noté le 15/12, puis 136,67 $ à la clôture du 30/12, soit −9,3 % (snapshot/live/data.parquet). Le relevé du 31/12 (134,92 $ à 16:53 UTC) est un point de séance. Il diffère du −9,95 % du code : clôture à confirmer par `data-quality-engineer`.
- La probabilité était-elle bien calibrée ? (comparer au score de Brier de l'auteur)
  - *Réponse proposée* : avec 0,303, le pari fait pire que pile ou face (0,25). C'est le seul pari noté de l'auteur : son Brier est donc le même chiffre, et la calibration n'est pas mesurable sur un seul pari. Sur ce même pari, la naïve aurait fait 0,426 (docs/dashboard/analyst_scoreboard.csv). L'écart de −10 points était donc dans le bon sens, mais trop timide pour une thèse qui se voulait haussière.
- Leçon : rien / ajuster la façon de parier / hypothèse à pré-enregistrer
  - *Réponse proposée* : **ajuster la façon de parier**, sans hypothèse à pré-enregistrer. (1) Nommer le sens d'après l'écart à la naïve, et le dire dans `rationale` (plus ou moins probable que l'histoire). (2) Toujours écrire une invalidation sur une série du magasin, relue à chaque séance contre la dernière clôture datée (leçon du 30/12). (3) Faire coïncider la date de référence du libellé et celle de la cible. (4) Ne pas étendre un catalyseur d'une séance (les résultats) à un horizon de six semaines exposé au risque d'export.
