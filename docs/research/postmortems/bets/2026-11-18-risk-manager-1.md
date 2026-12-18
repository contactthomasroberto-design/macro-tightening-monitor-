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
- La thèse était-elle juste pour les bonnes raisons ? (relire la note source)
- Le niveau d'invalidation a-t-il été touché avant l'échéance ?
- La probabilité était-elle bien calibrée ? (comparer au score de Brier de l'auteur)
- Leçon : rien / ajuster la façon de parier / hypothèse à pré-enregistrer
