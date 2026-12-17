# PV — Réunion de desk « Stratégies alternatives » — 17/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*

- **Présent** : `volatility-tail-strategist`.
- **Absents** : `cta-trend-strategist`, `multi-strategy-analyst`. Leurs paris en cours (échéance 15/01) figurent dans le dossier (section « Paris en cours du desk ») et n'ont pas été rediscutés.
- **Entrée unique** : `dossier-strategies-alternatives.md`. Aucun tableau n'est recopié ici : les renvois pointent vers les sections du dossier. Un seul autre fichier a été ouvert, la note calculée du desk (`docs/research/desk/volatility-tail-strategist.md`), pour trancher un point de dates sur la structure par terme.

## Points de données relevés en ouverture

- Qualité des données : le dossier ne signale rien.
- **Dates décalées dans le bulletin** (dossier, section 3) : le VIX est daté du 17/12, le VIX 3 mois du 16/12. Un rapport VIX/VIX3M calculé sur ces deux lignes mélangerait deux séances : il n'est pas calculé. La note du desk donne le rapport du 16/12, même date des deux côtés : 0,97, contango. Le VIX de la note (23,77) est la clôture de la veille ; le recul du jour du dossier le ramène au niveau du 17/12. Les deux sources concordent.
- **Percentiles du VIX** : le dossier donne un percentile sur 20 ans (section 4 bis), la note un percentile sur 5 ans. Les deux fenêtres ne se comparent pas ; le PV cite la fenêtre de 20 ans.
- VIXM, véhicule de mon périmètre, est absent du scanner. Le modèle ne donne qu'une ligne, VNQ, hors périmètre. Aucune maison ne porte sur le VIX, TAIL ou VIXM. Ce sont des absences : notées, non recherchées.
- **Attribution à vérifier** : le pari « VIXM perd plus de 5 % » (p = 0,38) est attribué à `cta-trend-strategist` dans le dossier, mais figure comme thèse ouverte dans ma mémoire. Je ne modifie aucun pari. Je signale l'écart pour le comité.
- Pas d'alerte de consensus (dossier, « Contrôle de consensus »).

## Contre-thèse imposée n° 1 : scénario baissier (écrite par le membre)

La baisse du VIX est un piège de fin d'année. Le VIX a perdu plus de 5 points en une semaine pendant que l'OAS haut rendement prenait 24 pb, au 98e percentile de sa fenêtre (dossier, sections 3 et 4 bis). Actions et crédit divergent ; dans ce cas, le crédit a souvent raison le premier. Le pétrole monte, les craintes de hausse de la Fed reviennent (« News du desk »). Une déception sur Micron après l'échéance trimestrielle d'options suffit : le VIX repasse 30, VIX/VIX3M s'inverse, mes deux paris en cours sont invalidés et TAIL paie enfin.

## Contre-thèse imposée n° 2 : statu quo, « rien ne change » (écrite par le membre)

Rien ne change, et le VIX continue de glisser. Le rallye de 2 % du S&P mené par l'IA (« News du desk ») et la fin des couvertures après l'échéance d'options compriment la volatilité implicite jusqu'aux fêtes. Le crédit reste élargi mais stable, sous 4,20. Le VIX finit vers ses moyennes de long terme, la courbe reste en contango, VIXM s'érode, TAIL perd son portage. Dans ce monde, un pari « VIX au-dessus de 20 » perd. Mes deux paris en cours gagnent. Proposer davantage serait chercher une opinion là où le marché n'offre que du portage négatif.

## Position de `volatility-tail-strategist`

**Recherches web (2, rien d'exploitable en chiffres).** La première (VIX et échéance trimestrielle d'options de décembre 2026) remonte le titre d'une note hebdomadaire de Cboe, [« Week of 12/14/2026: Equity Volatility Calm as Investors Monetize Hedges »](https://www.cboe.com/insights/posts/week-of-12-14-2026-equity-volatility-calm-as-investors-monetize-hedges/), datée de la semaine du 14/12, soit à la limite des 72 h. Seul le titre est lisible : il confirme que les investisseurs ont soldé leurs couvertures, sans chiffre repris. L'échéance tombe vendredi 18/12 selon plusieurs pages de vulgarisation, non retenues comme sources. La seconde recherche (séance du 17/12) ne remonte rien daté de moins de 72 h. Comme le 15/12, je pars des chiffres du dépôt.

**Régime.** Le VIX est revenu au 68e percentile de sa fenêtre de 20 ans, près de son milieu de distribution. Le MOVE est au 59e. L'OAS haut rendement, lui, est au 98e percentile, et l'écart haut rendement–IG au plus haut de sa fenêtre (section 4 bis). La volatilité actions s'est détendue d'un coup, le crédit non. Le VIX 3 mois a monté sur la semaine pendant que le VIX baissait : la courbe se pentifie par le bas, c'est la vente de couvertures à court terme, pas une baisse du risque perçu à trois mois. Les véhicules de protection l'ont subi le jour même (VIXY, TAIL et BTAL en baisse, scanner).

**Thèse.** La détente du VIX est réelle mais limitée par le crédit. Au 15/01, le VIX clôture au-dessus de 20. Ce pari est cohérent avec mes deux paris en cours : VIXM peut finir négatif par l'effet de roulement en contango alors que le VIX ne baisse plus, et SPY peut tenir −4 % avec un VIX légèrement au-dessus de 20.

**Expression.** Pas de nouvelle position : la protection est moins chère qu'il y a une semaine (put à 1 mois, 5 % hors de la monnaie, autour de 1,1 % du notionnel selon la note du desk, approximation Black-Scholes sur la clôture du 16/12). Si le comité veut l'exprimer, je préfère l'overlay de puts du modèle à VIXM, qui paie le roulement.

## Tour de critique (auto-critique face aux contre-thèses)

Le statu quo est la vraie menace : un VIX à 20,83 n'a que 0,83 point de marge, et une fin d'année sans nouvelles l'efface. Ma défense tient sur un seul facteur : le crédit à haut rendement qui ne s'est pas détendu. Si l'OAS revient sous 3,65, son niveau d'il y a une semaine (dossier, section 3), l'argument tombe. D'où l'invalidation. Le scénario baissier, lui, fait gagner mon pari mais perdre mes deux autres : le livre du membre reste globalement vendeur de volatilité, et ce pari en est une couverture partielle, pas une thèse de crise. Je ramène ma probabilité de 0,58 à 0,55. Ma leçon du 15/12 s'applique : sans la naïve, je ne sais pas si 0,55 est une opinion. GitHub la calculera.

## Décisions de séance

- Une proposition (VIX au-dessus de 20 au 15/01, série VIXCLS) est transmise au comité dans la synthèse. Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'a été modifié.
- Post-mortems à venir : aucune fiche de `docs/research/postmortems/upcoming/` ne concerne `volatility-tail-strategist`.
