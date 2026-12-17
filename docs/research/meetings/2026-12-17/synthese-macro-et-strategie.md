# Synthèse — Macro et stratégie — 17/12/2026

*Rédigée par `us-economist`, seul membre présent. Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Les tableaux restent dans le dossier du jour (docs/research/meetings/2026-12-17/dossier-macro-et-strategie.md) ; on y renvoie par section. Détail des échanges : pv-macro-et-strategie.md.*

## Ce qui est neuf

Les inscriptions au chômage reculent encore (section 5) et le taux hypothécaire 30 ans baisse légèrement (section 1). Les surprises d'inflation US retombent près de zéro, celles d'activité se dégradent (section 5 bis). Le 2 ans a perdu 16 pb en une semaine (section 2). Aucune source web de moins de 72 h trouvée (2 recherches ; articles du 10/12 hors fenêtre, non cités).

## Accords (position face aux contre-thèses)

- Le marché du travail n'est pas en retournement à ce stade : deux indicateurs sur trois (inscriptions, chômage) restent tendus malgré un mois d'emplois négatif. Le scénario baissier l'admet implicitement : il s'appuie sur l'activité, pas sur le chômage.
- La surprise négative sur les prix vient de l'énergie, du PPI et des biens ; services et alimentation surprennent à la hausse (section 5 bis). Les trois lectures s'accordent sur ce partage.
- Rien de décisif avant le PCE du 23/12 et le CPI de décembre : le statu quo est le scénario central à court terme.

## Désaccords

- **Activité.** Le scénario baissier lit dans le panier activité (−0,25) et le Weekly Economic Index en recul le début d'un ralentissement qui forcera la Fed à reculer. La position répond qu'une Fed qui vient de monter réagit au cœur de l'inflation, pas aux mises en chantier. Non tranché.
- **Crédit.** OAS haut rendement et IG au haut de leur fenêtre (section 4 bis) : signal de stress pour le scénario baissier ; fenêtre ICE BofA trop courte (depuis 2023) pour la position.
- **Informativité du pari.** Le statu quo fait gagner la proposition par inertie. Elle n'a de valeur que si la naïve GitHub est nettement sous 0,60 ; sinon elle est retirée.
- **Au sein du desk.** La proposition est l'opposé direct du pari IEF de `macro-strategist` (dossier, « Paris en cours ») et va dans le sens de son pari « taux réel au-dessus de 2,70 % ». Le comité doit le voir comme un désaccord explicite sur le front end, pas comme une couverture.

## Contrôle de consensus

Pas d'alerte dans le dossier : sans objet.

## Données à manier avec prudence

- GDPNow et sentiment Michigan portent la période 10/2026 (section 5) : anciens, non utilisés.
- Inscriptions de la semaine précédente à 195 000 dans le dossier contre 193 000 dans la mémoire du 15/12 : révision probable, non vérifiée.
- Calendrier FOMC quotidien (section 7) : artefact connu, pas une réunion.

## Proposition

```yaml
proposals:
  - ticker: DGS2
    metric: level            # rendement du Treasury 2 ans (FRED DGS2), en %, clôture du 22/01
    target: "DGS2"
    direction: above
    threshold: 4.50
    horizon: 2027-01-22
    probability: 0.60
    vehicle: "série du dépôt (pas d'ETF) ; expression possible : sous-pondérer SHY"
    invalidation: "DGS2 sous 4,45 % en clôture, ou PCE core de novembre (publié le 23/12) sous +0,2 % sur un mois"
    rationale: "Fed qui vient de monter ; inscriptions et chômage bas ; surprises de prix négatives concentrées sur l'énergie et les biens, services et alimentation au-dessus de leur tendance ; PCE core d'octobre en accélération sur un an ; voir dossier sections 2, 5, 5 bis"
    market: "prix : 2 ans nettement au-dessus de la borne haute Fed (section 2), donc des hausses intégrées, mais −16 pb en une semaine ; la thèse dit que ce recul ne se prolonge pas au-delà de ~17 pb d'ici le 22/01, quand la tendance récente l'y mènerait"
    houses: "d'accord (taux plus hauts) : ING (04/11, IEF −0,5) ; contre (duration favorisée) : Goldman Sachs (16/11, IEF +0,5), J.P. Morgan AM (19/10, IEF +0,5), BlackRock (09/11, SHY +1) ; aucune maison sur DGS2 lui-même ; voir dossier, « Maisons publiées »"
    model: "contre le modèle sur le court : SHY +6,1 pts porté à 81 % par la tendance (docs/dashboard/why.csv via dossier) ; avec le modèle sur AGG (−11,4 pts, macro 82 %) ; la tendance prolonge une semaine de baisse des taux que le cœur de l'inflation ne justifie pas"
```

Paris en cours inchangés (voir dossier, « Paris en cours »). Naïve : calculée par GitHub ; si l'écart à 0,60 tombe sous 5 points, la proposition est retirée.
