# Débat 1 (séance du soir) — Le consensus défensif du 15/12 : 9 paris sur 9 du même côté

*Comité du soir du 15/12/2026. Portefeuille modèle sur papier, aucune recommandation à quiconque.*

- **Déclencheur** : `docs/dashboard/consensus_check.csv`, ligne du 15/12 : 9 paris à écart net, 0 favorable au risque, 9 défavorables, `flag = True`.
- **Avocat du diable** : `europe-analyst`, désigné par le CIO. Il n'est l'auteur d'aucun pari du 15/12 ni d'aucune proposition du soir.
- **Deuxième voix** : `risk-manager`.
- **Format** : un tour, 250 mots au plus par intervenant.
- **Limite à connaître** : cette session n'a pas d'outil pour lancer des agents. Le CIO a donc rédigé les deux positions dans les rôles imposés. Un seul modèle d'IA tient les trois voix : le débat aide à structurer la réflexion, il ne remplace pas des avis indépendants. Les chiffres viennent de calculs GitHub ou de sources datées, pas des rôles.

## Avocat du diable (`europe-analyst`) : le consensus est un biais mesurable, pas de la prudence

1. **Plus pessimistes que l'histoire, et de loin** (naïve sur 10 ans, `bets_live.csv`) :
   - décision « SPY au-dessus de −3 % au 15/01 » : 0,60 contre 0,848 ;
   - « SPY au-dessus de −4 % » : 0,70 contre 0,879 ;
   - « SPY sous −8 % » : 0,12 contre 0,036.

   Ces dix années comptent 2018, 2020, 2022 et 2025.
2. **Les dates comparables vont contre nous** (`analogs/latest.md`) : 4 des 5 sont suivies d'un S&P en hausse à 3 mois (+3,7 % à +13,4 %). La seule exception est 05/2007 (−3,7 %).
3. **Le stress n'est pas systémique** (bulletin macro) : NFCI −0,42 (percentile 59), St. Louis −0,45, récession EBP 17 %, Baa − 10 ans au percentile 8 sur 20 ans, MOVE en baisse de 6,2 points sur un mois.
4. **Les maisons pensent l'inverse** : Goldman Sachs et Morgan Stanley (16/11) surpondèrent les actions US (8 700 fin 2027). Wilson (01/12, [247wallst](https://247wallst.com/investing/2026/12/01/morgan-stanleys-mike-wilson-says-the-stock-market-correction-is-over/)) juge la correction terminée.
5. **La baisse est en partie dans le prix** : S&P 6 893, −11,8 % sous son plus haut sur un an.

Ma probabilité : 0,75 à 0,80. Concession : les vues des maisons précèdent le décrochage de décembre.

## Directeur des risques (`risk-manager`)

1. **Sur la calibration, l'avocat du diable a raison.** 0,60 contre une naïve de 0,85, c'est une couverture présentée comme une prévision. Elle coûtera au score de Brier.
2. **Le livre ne porte pas ce consensus.** Le poids du comité est de 0,05 et sa part dans les écarts contre le 60/40 de 0,35 % (`docs/dashboard/why.json`, `committee: 0.0035`). L'alerte coûte en score, pas en valeur liquidative.
3. **Le risque n'a pas disparu pour autant** (synthèse du desk Quant et risque) :
   - OAS haut rendement à 3,85 %, +62 pb en un mois ;
   - HY − IG à 2,84, percentile 97 depuis 2023 ;
   - pire stress, le scénario crédit, à −13,7 % pour une limite de −15 % ;
   - semi-conducteurs : 26,6 % du risque ex ante pour 4,8 % de poids net.
4. **Le seul analogue qui coûterait est celui que l'on écarte.** Parmi les 5 dates comparables, 05/2007 est la seule suivie d'une récession.
5. **Ce que je demande ce soir** :
   - n'adopter aucun nouveau pari de risque du même côté ;
   - garder le derisk ×0,90 jusqu'au 29/12, comme décidé ;
   - retenir au moins une idée qui va contre le consensus, s'il y en a une de solide.

## Verdict du CIO

- **Sur le fond, l'avocat du diable l'emporte.** Le consensus du 15/12 tient plus d'un biais de calibration que de l'information. Les écarts négatifs sur SPY (−18 à −25 points) viennent d'une même arithmétique de volatilité, déjà signalée dans `lessons.md`.
- **Conséquences ce soir** :
  - la proposition XLF sous −3 % est rejetée comme décision : ce serait un dixième pari du même côté, corrélé au bêta de SPY ;
  - l'idée VIXM, qui va contre le consensus, est retenue sous une forme reformulée ;
  - IEF n'entre pas dans le calcul de l'alerte : son `risk_sign` est nul, car sa corrélation quotidienne au SPY sur 3 ans est sous 0,2.
- **Les paris existants ne sont pas modifiés.**
- **Pourquoi ce n'est pas seulement le biais commun d'un même modèle** : les arguments décisifs viennent de calculs GitHub sans IA (naïve, dates comparables, percentiles) et de voix externes datées. Ce soir, ces voix contredisent l'équipe, et c'est ce qui a fait bouger le comité. Une réserve demeure : l'avocat du diable est lui aussi le même modèle.
