# Post-mortem du pari 2026-11-18-central-bank-watcher-1

**central-bank-watcher**, le 2026-11-18 : « La Fed relève sa borne haute au-dessus de 4,10 % d'ici fin décembre (hausse du 9/12). »

| | |
|---|---|
| Cible | DFEDTARU (niveau) au-dessus de 4.1 |
| Horizon | 2026-12-31 |
| Probabilité annoncée | 93 % |
| Réalisé | 4.25 |
| Résultat | oui (juste) |
| Score de Brier du pari | 0.005 (0 = parfait, 0,25 = pile ou face) |
| Source | docs/research/daily/2026-11-18.md |

Constaté par le code à partir des données, sans jugement humain (scripts/process_controls.py).

## À compléter par le comité (séance suivante)
- La thèse était-elle juste pour les bonnes raisons ? (relire la note source)
- Le niveau d'invalidation a-t-il été touché avant l'échéance ?
- La probabilité était-elle bien calibrée ? (comparer au score de Brier de l'auteur)
- Leçon : rien / ajuster la façon de parier / hypothèse à pré-enregistrer

*Réponses du comité, réunion de desk « Macro et stratégie » du 31/12/2026 ([PV](../../meetings/2026-12-31/pv-macro-et-strategie.md)), rédigées par `us-economist` avec `central-bank-watcher`.*

- **Juste pour les bonnes raisons ?** Oui, mais la raison était connue à l'avance. L'énoncé citait lui-même la hausse du 9/12. DFEDTARU passe de 4,00 à 4,25 le 10/12, jour de prise d'effet, puis reste à 4,25 jusqu'au 31/12 (snapshot/live/data.parquet). Le pari a gagné parce que l'événement annoncé a eu lieu, et non grâce à une lecture originale de la Fed.
- **Invalidation touchée ?** Le pari n'avait pas d'invalidation écrite. Le seul cas contraire, une baisse d'au moins 15 pb avant le 31/12, ne s'est pas produit : aucune réunion ne s'est tenue après le 9/12, et la série n'a jamais quitté 4,25 après le 10/12.
- **Calibration.** Le Brier de 0,005 est presque parfait. Il ne mesure pourtant aucun talent. La naïve de GitHub (0,23, fiche upcoming) donne la fréquence historique d'une borne haute au-dessus de 4,10 %, pas l'information disponible le 18/11. Pour un événement annoncé, battre la naïve est mécanique. La seule mesure honnête aurait été la probabilité de hausse intégrée par les futures sur fed funds le 18/11 : elle n'a pas été notée, si bien que l'écart réel au marché reste inconnu. Aucun autre pari de l'auteur n'est encore noté, et son Brier ne se compare donc à rien. Le comité ne compte pas ce pari comme une preuve de compétence.
- **Leçon : ajuster la façon de parier.** Un pari sur une décision annoncée doit écrire dans `market` le prix du marché au jour du pari, et il se juge contre ce prix. Le comité propose de pré-enregistrer l'hypothèse suivante : les paris dont l'énoncé cite un événement déjà annoncé sont signalés à part dans les scores de Brier par auteur. Rien n'est modifié ici.
