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
