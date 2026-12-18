# Synthèse — Macro et stratégie — 18/12/2026

*Rédigée par `macro-strategist`. Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Les tableaux restent dans le dossier du jour (docs/research/meetings/2026-12-18/dossier-macro-et-strategie.md) ; on y renvoie par section. Détail des échanges : pv-macro-et-strategie.md.*

## Ce qui est neuf

Selon la revue de presse du dossier, la BoJ a relevé son taux (1,50 % selon PrimeXBT) ; la série du call rate s'arrête au 16/12 et ne le montre pas encore. Michigan final est en hausse, avec des anticipations d'inflation en baisse (Kitco). Six recherches web : aucune source de moins de 72 h, rien de cité hors dossier.

## Accords

- La hausse de la BoJ était attendue. Le pari « call rate au-dessus de 1,40 % » de `central-bank-watcher` devrait gagner, à vérifier quand la série sera à jour. Sa naïve (0,05) ne convient pas à un événement annoncé : ce succès ne mesurera aucun talent.
- Ni la Fed ni la BCE ne bougent avant le 22/01. VIX et MOVE sont au milieu de leur histoire (section 4 bis).
- La question est le rythme des hausses qui suivent : le 2 ans JGB se tient au-dessus du nouveau taux (section 2).
- BIL (suspect) et les séries anciennes de la section 5 ne sont pas utilisés.

## Désaccords

- **10 ans JGB.** Pour `macro-strategist` et `us-economist`, il remonte : yen faible, Fed restrictive, BoE qui monte, taux réel japonais négatif (sur un CPI ancien). Pour `central-bank-watcher`, la hausse annoncée sera vendue une fois connue : −22 pb sur un mois, et les fêtes devraient garder le niveau stable. Non tranché ; la conviction est réduite à 0,30.
- **Stagflation.** `us-economist` maintient sa thèse à 25 %, malgré Michigan. Le rapatriement des capitaux japonais reste un mécanisme, pas une donnée.
- **Livre du desk.** Un 10 ans JGB en hausse peut faire perdre le pari IEF : c'est **une couverture partielle, pas une confirmation**. Aucun pari ni aucune décision ouverts ne portent sur les JGB (archive/decisions.csv). Le pari `fx-strategist` « USD/JPY sous 162 » partage le facteur « BoJ restrictive », avec un autre risque (différentiel de taux, intervention) : recoupement à voir par le comité.

## Contrôle de consensus

Pas d'alerte dans le dossier : sans objet.

## Proposition

```yaml
proposals:
  - ticker: JP_10Y
    metric: level
    target: "JP_10Y"
    direction: above
    threshold: 2.90
    horizon: 2027-01-22
    probability: 0.30
    vehicle: "série du dépôt (JGB 10 ans, ministère des Finances japonais) ; pas d'ETF retenu, pas de pari relatif"
    invalidation: "JP_10Y sous 2,55 % en clôture, ou BoJ qui écarte publiquement toute nouvelle hausse avant avril 2027"
    rationale: "Le desk juge l'événement PLUS probable que sa fréquence historique : la fenêtre de 10 ans est dominée par le contrôle de la courbe, où le 10 ans JGB bougeait à peine. Une part de l'écart à la naïve est donc mécanique ; face au seul régime récent, l'opinion est modeste. Thèse : hausse BoJ du 18/12, d'autres hausses intégrées sur le 2 ans, yen faible, Fed restrictive, BoE en hausse (section 5 ter) ; −22 pb sur un mois ont allégé la position (section 2). Désaccord : central-bank-watcher (statu quo)."
    market: "prix : 10 ans JGB à 2,70 % le 17/12, 2 ans au-dessus du taux directeur, donc d'autres hausses intégrées sur le court ; la thèse suppose que le long terme rattrape le cycle de hausses d'ici cinq semaines, alors que le marché vient d'en retirer 22 pb ; aucune donnée OIS japonaise dans le dossier"
    houses: "d'accord (yen faible, BoJ sous pression) : Morgan Stanley (16/11, FXY −1) ; d'accord (taux en hausse) : ING (04/11, IEF −0,5) ; contre (obligations internationales) : Morgan Stanley (16/11, BWX +0,5) ; aucune maison ne publie sur les JGB eux-mêmes ; dossier, « Maisons publiées »"
    model: "aucune position du modèle sur les JGB ; dans le sens du modèle sur la duration (AGG −11,6 pts, porté à 83 % par la macro) et sur le dollar (UUP +8,0 pts, tendance) ; docs/dashboard/why.csv via le dossier"
```

Les paris en cours sont inchangés (dossier, « Paris en cours »). La probabilité naïve sera calculée par GitHub ; si elle dépasse 0,30, la proposition dit l'inverse de la thèse et est retirée.
