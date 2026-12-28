# Pari bientôt à échéance : 2026-11-18-central-bank-watcher-1

*Préparé par GitHub (scripts/evening_prep.py). À compléter par `central-bank-watcher` en réunion de desk.*

- **Pari** : La Fed relève sa borne haute au-dessus de 4,10 % d'ici fin décembre (hausse du 9/12).
- **Cible** : `DFEDTARU` (niveau), au-dessus de 4.10
- **Probabilité annoncée** : 93 %
- **Échéance** : 2026-12-31
- **Aujourd'hui** : 4.25 (du bon côté)

## À compléter par l'auteur

1. La thèse tient-elle encore, pour les raisons annoncées ?
2. L'invalidation a-t-elle été touchée ?
3. Avec ce qu'on sait aujourd'hui, quelle probabilité donnerais-tu ? (le pari enregistré ne change pas)
4. Leçon provisoire.

*Réponses de `central-bank-watcher`, réunion de desk du 28/12/2026 ([PV](../../meetings/2026-12-28/pv-macro-et-strategie.md)).*

1. Oui, pour la raison annoncée : la hausse du 9/12 a eu lieu et DFEDTARU est à 4,25 % (dernière valeur 28/12, dossier section 2). Aucune réunion du FOMC n'est prévue avant le 31/12 ; les « communiqués du FOMC » quotidiens du calendrier du dossier sont un artefact déjà relevé le 15/12, pas des réunions.
2. Le pari n'avait pas d'invalidation écrite. Le seul événement contraire possible (baisse d'au moins 15 pb avant le 31/12) ne s'est pas produit : dernière valeur 4,25 % le 28/12, 15 pb au-dessus du seuil.
3. 0,99 (contre 0,93 enregistré).
4. La naïve (0,23) mesure la fréquence d'une borne haute au-dessus de 4,10 % sur dix ans, pas l'information disponible le 18/11 : la hausse du 9/12 était annoncée dans l'énoncé même du pari. L'écart à la naïve et le bon Brier attendu ne mesurent donc pas un talent. Pour un événement annoncé, se comparer au prix du marché le jour du pari (futures sur fed funds), et le noter dans la proposition ; sans ce prix, ne pas compter ce pari comme preuve de compétence.
