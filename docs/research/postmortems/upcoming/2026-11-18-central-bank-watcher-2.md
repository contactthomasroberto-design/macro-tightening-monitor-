# Pari bientôt à échéance : 2026-11-18-central-bank-watcher-2

*Préparé par GitHub (scripts/evening_prep.py). À compléter par `central-bank-watcher` en réunion de desk.*

- **Pari** : La BoJ relève son taux : le call rate dépasse 1,40 % fin décembre.
- **Cible** : `JP_CALL_D` (niveau), au-dessus de 1.40
- **Probabilité annoncée** : 70 %
- **Échéance** : 2026-12-31
- **Aujourd'hui** : 1.48 (du bon côté)

## À compléter par l'auteur

1. La thèse tient-elle encore, pour les raisons annoncées ?
2. L'invalidation a-t-elle été touchée ?
3. Avec ce qu'on sait aujourd'hui, quelle probabilité donnerais-tu ? (le pari enregistré ne change pas)
4. Leçon provisoire.

*Réponses de `central-bank-watcher`, réunion de desk du 28/12/2026 ([PV](../../meetings/2026-12-28/pv-macro-et-strategie.md)).*

1. Oui : la BoJ a relevé son taux à 1,50 % le 18/12 (7 voix contre 2, MUFG Research, 21/12) ; l'effet apparaît dans JP_CALL_D le 21/12 (premier jour ouvré suivant), pas le jour de la décision.
2. Le pari n'avait pas d'invalidation écrite. La condition contraire (call rate sous 1,40 %) n'est pas touchée : dernière valeur 1,478 % le 24/12, 8 pb au-dessus du seuil, stable depuis le 21/12. Seul risque restant : un creux de fin d'année du taux au jour le jour, que rien dans les données n'indique.
3. 0,97 (contre 0,70 enregistré).
4. La naïve (0,05) reflète une décennie dominée par des taux nuls ou négatifs : elle est inadaptée à un événement annoncé et à un taux administré qui ne bouge qu'aux réunions. L'écart de 65 points à la naïve ne mesure pas un talent ; la seule mesure honnête aurait été la probabilité de hausse en décembre intégrée par les OIS le 18/11, que le pari n'a pas notée. Leçon : pour un pari sur une décision annoncée, écrire le prix du marché au jour du pari dans `market` et juger l'opinion contre lui, pas contre la naïve.
