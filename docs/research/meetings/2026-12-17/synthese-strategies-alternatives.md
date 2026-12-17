# Synthèse — Desk « Stratégies alternatives » — 17/12/2026

*Rédigée par `volatility-tail-strategist`, seul membre présent. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Les tableaux restent dans le dossier (`dossier-strategies-alternatives.md`) : la synthèse y renvoie sans les recopier.*

## Ce qui est neuf

Volatilité actions et crédit divergent. Le VIX a perdu plus de 5 points en une semaine et revient au 68e percentile sur 20 ans ; l'OAS haut rendement a pris 24 pb et reste au 98e percentile (dossier, sections 3 et 4 bis). Le VIX 3 mois a monté pendant ce temps : vente de couvertures à court terme, pas baisse du risque à trois mois. Les recherches web n'ont rien donné de chiffré (voir le PV).

## Accords (le membre avec ses propres contre-thèses)

- La détente vient du rallye de l'IA et de l'échéance d'options, pas d'une baisse du stress de crédit.
- Courbe en contango (0,97 au 16/12, note du desk). Le bulletin date le VIX du 17/12 et le VIX 3 mois du 16/12 : aucun rapport n'est calculé sur ces lignes.
- L'OAS haut rendement à 4,20 reste la ligne de rupture commune du desk.

## Désaccords

- **Contre le statu quo.** Il a raison sur le sens, pas sur le plancher : tant que le crédit reste en queue de distribution, le VIX a peu de place sous 20. Un seul facteur, d'où une invalidation sur l'OAS.
- **Contre le scénario baissier.** Un VIX au-dessus de 30 exige un catalyseur que le dossier ne date pas. Pas de pari de crise ; celui du jour couvre en partie mes deux paris en cours.
- **Point non tranché.** Le dossier attribue le pari « VIXM perd plus de 5 % » à `cta-trend-strategist`, ma mémoire le porte comme ma thèse. Au comité de vérifier ; rien n'est modifié.
- **Absences notées.** VIXM hors scanner, modèle limité à VNQ, aucune maison sur le VIX, futures VIX de janvier absents.

## Alerte de consensus

Pas d'alerte (dossier : 1 pari, 1 défensif, 0 offensif à la séance du 16/12).

## Proposition au comité

```yaml
proposals:
  - ticker: VIX
    target: VIXCLS
    metric: level
    direction: above
    threshold: 20.0
    horizon: 2027-01-15
    probability: 0.55
    vehicle: "aucun nouveau (observation) ; si le comité veut l'exprimer : overlay de puts S&P 500 du modèle plutôt que VIXM"
    invalidation: "OAS haut rendement sous 3,65 en clôture (son niveau d'il y a une semaine), ou VIX sous 17 en clôture deux jours de suite"
    rationale: "VIX revenu au 68e percentile sur 20 ans après −5,40 pts en une semaine, pendant que l'OAS HY prenait 24 pb (98e percentile) et que le VIX 3 mois montait : vente de couvertures, pas baisse du risque ; voir dossier sections 3 et 4 bis, et le PV"
    market: "prix : courbe VIX en contango (0,97 au 16/12, note du desk) et VIX 3 mois à 24,51 au-dessus du VIX ; le recul du jour (−2,94 pts) prolonge la détente après l'échéance d'options. Le pari dit que le VIX au comptant ne prolonge pas cette baisse sous 20 tant que le crédit ne se détend pas. Futures VIX de janvier absents du dossier"
    houses: "aucune maison publiée sur le VIX, TAIL ou VIXM dans les 6 derniers mois (dossier : seul J.P. Morgan AM, 19/10/2026, DBMF +0,5) ; ni d'accord ni contre. Note Cboe de la semaine du 14/12 (titre seul) : couvertures soldées, ce qui va dans le sens de la détente, donc contre le pari"
    model: "le modèle ne porte pas le VIX (why.csv : seule ligne VNQ, hors périmètre) ; la note du desk classe VIXM et TAIL en négatif : le pari va contre la pente anti-volatilité du modèle, sur le seul argument du crédit"
```

La probabilité naïve n'est pas calculée ici : GitHub la calculera. Si l'écart est inférieur à 5 points, le membre requalifiera le pari au post-mortem.

## Suites

- Aucune fiche de `docs/research/postmortems/upcoming/` ne concerne `volatility-tail-strategist`.
- La mémoire du membre est mise à jour (thèse ouverte sur le VIX, leçon sur les dates du bulletin, écart d'attribution signalé, sources). Le bloc automatique n'est pas touché.
- Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'a été modifié.
