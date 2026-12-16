# Synthèse — Macro et stratégie — 16/12/2026

*Rédigée par `macro-strategist`, seul membre présent. Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Les tableaux restent dans le dossier du jour, on y renvoie.*

## Ce qui est neuf

Trois faits changent la lecture depuis le 15/12. La baisse du 10 ans passe surtout par le point mort, pas par le taux réel, qui reste au percentile 99 (voir dossier, sections 2 et 4 bis). Les surprises d'inflation US reculent, tirées par l'énergie (section 5 bis), et Reuters signale le pétrole au plus bas de quatre mois (« News du desk »). La naïve GitHub du pari IEF est 0,30 : l'écart à 0,46 dépasse 5 points, le pari reste.

Aucune source web de moins de 72 h trouvée (2 recherches) : rien n'est cité hors du dossier.

## Accords (membre face aux contre-thèses)

- La désinflation de l'énergie est réelle dans les données publiées (CPI énergie, PPI, moyenne tronquée : section 5 bis). Le scénario baissier ne la conteste pas ; il conteste sa durée.
- Le statu quo et la position s'accordent sur un point : le taux réel ne baisse pas vite. Le pari « réel au-dessus de 2,70 % mi-février » profite des deux scénarios.
- Les conditions financières globales sont neutres (NFCI, stress St. Louis, section 4 bis) : pas de choc de liquidité à l'horizon de cinq semaines.

## Désaccords

- **Services et alimentation.** Le scénario baissier voit une inflation de cœur qui résiste (services, alimentation, PCE core en hausse sur un an, sections 5 et 5 bis). La position répond que l'énergie domine les points morts à court terme. Non tranché ; le CPI core de décembre tranchera.
- **Crédit.** OAS haut rendement et IG au haut de leur fenêtre (section 4 bis), NFCI neutre. Le scénario baissier y lit un début de stress ; la position note que la fenêtre ICE BofA (depuis 2023) est trop courte pour conclure.
- **Corrélation des paris.** IEF et point mort perdent ensemble si l'inflation réaccélère : une seule exposition, pas deux preuves.

## Alerte de consensus

Oui, le desk penche du même côté que la séance du 15/12 (désinflation et duration, donc défensif) ; ce n'est pas un biais commun parce que la nouvelle proposition repose sur une donnée distincte (énergie, surprises de prix) et va **contre** le modèle, long pétrole et énergie par la tendance, dont l'IC sur 13 semaines est négatif (docs/research/quant/models.md). Le risque reconnu : en stagflation, les paris défensifs du desk perdent tous ensemble.

## Données à manier avec prudence

- Écart OAT-Bund au percentile 100 : point du 01/11, ancien de six semaines (section 4 bis).
- Calendrier FOMC quotidien du 16 au 30/12 : artefact déjà noté par `central-bank-watcher`, pas une réunion (section 7).

## Proposition

```yaml
proposals:
  - ticker: T10YIE
    metric: level            # niveau du point mort 10 ans US (FRED T10YIE), en %, clôture du 22/01
    target: "T10YIE"
    direction: below
    threshold: 2.00
    horizon: 2027-01-22
    probability: 0.42
    vehicle: "série du dépôt (pas d'ETF) ; expression possible : TIP contre IEF"
    invalidation: "T10YIE au-dessus de 2,20 % en clôture, ou CPI core de décembre à +0,4 % ou plus sur un mois"
    rationale: "nominal qui baisse par le point mort ; surprises énergie, PPI et moyenne tronquée négatives ; pétrole au plus bas de quatre mois (Reuters) ; voir dossier sections 2, 4 bis, 5 bis"
    market: "prix : point mort 10 ans à 2,07 % et 5 ans dans 5 ans à 2,11 % (percentile 30) au 15/12 ; le marché intègre déjà une inflation modérée, la thèse suppose 7 pb de plus en cinq semaines"
    houses: "d'accord (pétrole baissier) : EIA (10/11, BNO −0,5) et Goldman Sachs (16/11, BNO −0,5) ; contre (taux) : ING (04/11, IEF −0,5) ; aucune maison publiée sur le point mort lui-même ; voir dossier, « Maisons publiées »"
    model: "contre le modèle : long BNO (+4,1 pts) et XLE (+5,3 pts), portés par la tendance (docs/dashboard/why.csv via dossier) ; la tendance a un IC 13 semaines de −0,044 (docs/research/quant/models.md), le signal récent est donc peu fiable"
```

Paris en cours inchangés (voir dossier, « Paris en cours »). Naïve de la nouvelle proposition : calculée par GitHub ; si l'écart tombe sous 5 points, la proposition est retirée.
