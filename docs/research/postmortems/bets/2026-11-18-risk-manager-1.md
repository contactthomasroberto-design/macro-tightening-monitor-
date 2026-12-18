# Post-mortem du pari 2026-11-18-risk-manager-1

**risk-manager**, le 2026-11-18 : « AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines). »

| | |
|---|---|
| Cible | AGG (rendement) en dessous de +0.00 % |
| Horizon | 2026-12-18 |
| Probabilité annoncée | 45 % |
| Réalisé | +0.37 % |
| Résultat | non (faux) |
| Score de Brier du pari | 0.203 (0 = parfait, 0,25 = pile ou face) |
| Source | docs/research/daily/2026-11-18.md |

Constaté par le code à partir des données, sans jugement humain (scripts/process_controls.py).

## À compléter par le comité (séance suivante)

*Complété par le comité du 18/12/2026 (docs/research/daily/2026-12-18.md), à partir de la fiche préparatoire de l'auteur (docs/research/postmortems/upcoming/2026-11-18-risk-manager-1.md).*

- **La thèse était-elle juste pour les bonnes raisons ?** Non. La première prémisse s'est réalisée (la Fed a monté le 09/12, borne haute 4,25 %), mais elle ne commandait pas le résultat : le 10 ans est passé de 5,07 % au départ à 4,90 % le 16/12, et AGG suit le 10 ans, pas la Fed. La seconde prémisse, une corrélation actions-obligations positive sur 52 semaines, était fausse dès l'origine (−0,04 au 18/11, fiche de l'auteur).
- **L'invalidation a-t-elle été touchée ?** Aucune n'était écrite : rien n'obligeait à fermer le pari en route. AGG n'a jamais clôturé sous son niveau de départ (synthèses des desks Quant et risque, 15-18/12).
- **La probabilité était-elle bien calibrée ?** Non, et elle n'exprimait pas d'opinion : 0,45 contre une naïve de 0,41 (4 points, fiche de l'auteur). Brier du pari 0,203, contre 0,168 pour la naïve (0,41²) : la prévision naïve aurait fait mieux.
- **Donnée** : le réalisé (+0,37 %) est lu sur une clôture du 18/12 que la distribution iShares de fin d'année n'a pas encore ajustée (AGG −0,28 % contre BND +0,11 % le même jour, docs/engineering/bugs.md) ; ajusté, le réalisé serait plus haut. Le résultat (perdu) ne change pas.
- **Leçon** : ajuster la façon de parier. Parier sur ce qui fait le prix de l'instrument (le 10 ans pour AGG), vérifier chaque prémisse dans le dépôt avant d'enregistrer, écrire une invalidation, et ne pas enregistrer de pari à moins de 5 points de sa naïve. Ces règles sont déjà dans docs/research/lessons.md (15-17/12) ; rien de nouveau à y ajouter.
