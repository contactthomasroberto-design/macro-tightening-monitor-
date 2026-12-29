# Avocat du diable : lever le derisk ×0,90 du 24/12 maintenant

Comité du soir du 29/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `financials-analyst`, contre le maintien du derisk du 24/12 (×0,90 jusqu'au 07/01, archive/committee_actions.csv). Celui du 15/12 a expiré ce jour. Source : data/cache/results/live/portfolio.pkl (calcul du 29/12, prix au 29/12), livre rééquilibré le 28/12 (archive/portfolio_book.csv). J'ai repris la méthode du 22/12 : refaire la cible avec le même code, avec et sans derisk, bande de non-transaction et gel d'UUP et KMLM compris. Ma version avec derisk retrouve celle du fichier (−14,2 %). Aucune recherche web.

## 1. La thèse

- **Le stress baisse.** Depuis le 22/12, le scénario « crise de crédit » s'améliore dans les trois cas : −16,1 % sans derisk (contre −16,5 %), −14,2 % avec ×0,90 (contre −14,4 %), −15,1 % à ×0,95 (contre −15,4 %). Sans l'action, le dépassement de la limite passe de 1,5 point à 1,1 point.
- **Le derisk coûte surtout de l'exposition, peu de risque de queue.** Sans lui, SHY perd 5,1 points. RSP en gagne 3,5, SPY 0,7, SOXX 0,7, MU 0,6, VLUE 0,5 et VNQ 0,4. L'exposition actions nette passe de 54,6 % à 60,1 %. La couverture de queue monte avec elle : elle rapporte 3,7 points sans derisk dans le scénario, contre 3,4 points avec.
- **La limite relative n'est pas en cause.** Le 60/40 perd −20,8 % dans le scénario. Même sans derisk, le livre fait mieux de 4,7 points.
- **UUP et KMLM sont gelés** : leurs poids (8,1 % et 0,3 %) sont identiques dans tous les cas.

## 2. La condition de levée

La condition du 24/12 est : « stress recalculé SANS l'action sous 15 % ». Sans derisk, on est à −16,1 %. **Elle n'est pas remplie.** Même un demi-derisk (×0,95) reste au-delà, à −15,1 %.

## Preuve contre moi

Le stress se rapproche de la limite, mais il ne baisse que de 0,4 point en une semaine. À ce rythme, la condition ne sera pas remplie d'elle-même avant l'échéance du 07/01. Le scénario applique des chocs fixes (HYG −20 %, SPY −30 %) : seul un changement du livre peut le faire descendre, pas le marché. Et la principale perte, SPY à −6,5 % de la VL sans derisk, augmente si l'on lève l'action. Lever maintenant, ce serait choisir un dépassement de 1,1 point de la limite absolue.

**Recommandation de l'avocat : maintenir.**

## Réponse de risk-manager

La condition de levée a été écrite pour qu'aucune lecture favorable des marchés ne s'y substitue : stress recalculé sans l'action, sous 15 %. Ce soir, ce stress est de −16,1 %. La condition n'est pas remplie, et l'avocat le reconnaît. Le progrès de 0,4 point est réel mais faible. Il ne vient pas du marché, puisque les chocs du scénario sont fixes : il vient du livre et de la covariance. Le ×0,95 ne tient pas non plus la limite (−15,1 %) : ce n'est pas un compromis disponible. Le derisk reste à ×0,90 jusqu'au 07/01. Chaque comité recalcule le stress sans l'action, et l'action est levée le jour même où ce stress passe sous 15 %. Si le comité juge le scénario trop sévère, il doit proposer ouvertement d'en changer. Il ne doit pas lever le derisk pour contourner la limite.

## Suite donnée par le CIO

Le derisk ×0,90 du 24/12 est maintenu jusqu'au 07/01. La condition de levée écrite le 24/12 n'est pas remplie : sur le livre du 28/12 et les prix du 29/12, le stress « crise de crédit » sans l'action est à −16,1 %, au-delà de la limite de 15 % ; ×0,95 la dépasse aussi (−15,1 %). Le stress a peu bougé depuis le 22/12 (−16,5 % sans, −14,4 % avec) malgré le rallye : le livre n'a pas changé de structure. Le comité du 07/01 (ou celui qui précède l'échéance) devra recalculer et décider d'un renouvellement explicite, selon la leçon du 24/12.
