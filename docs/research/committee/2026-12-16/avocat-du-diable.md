# Avocat du diable : « AGG au-dessus de +0,5 % au 22/01/2027 »

Comité du soir du 16/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. L'avocat désigné est `us-equity-analyst`, qui n'est pas l'auteur. La proposition attaquée est celle de `risk-manager` ([synthèse](../../meetings/2026-12-16/synthese-quant-et-risque.md)) : p 0,55 pour une naïve de 0,419 (docs/dashboard/proposals_check.csv). Elle va contre le modèle, qui sous-pondère AGG de 10,9 pts.

**Thèse : ce pari reprend une exposition à la duration que le livre porte déjà, alors que le dollar et le taux réel disent que la Fed n'a pas fini.**

## 1. D'abord le consensus

Le 15/12, 10 paris sur 12 étaient défensifs (docs/dashboard/consensus_check.csv), puis le comité a adopté « IEF positif au 22/01, p 0,62 » (`2026-12-15-chief-investment-officer-4`, archive/decisions.csv). Sur 252 séances, AGG et IEF ont une corrélation quotidienne de 0,98 (calcul sur le dépôt). Cela fait deux tickers, mais un seul risque, à la même échéance. Depuis le 15/12, AGG recule de 0,29 % et IEF de 0,41 % (docs/dashboard/bets_live.csv) : les deux reculent déjà ensemble. Le même auteur est en outre court SPY (−3 %) et HYG (−2 %). Si actions et obligations cessent de se compenser, quatre paris perdent en même temps.

## 2. La meilleure thèse contraire

- **La Fed peut encore monter.** La courbe intègre environ +47 pb de hausses à 12 mois (4,61 % contre un SOFR à 4,14 %, note du desk du 15/12, reprise dans proposals_check.csv). La pente 10 ans − 2 ans n'est que de 0,19 (dossier taux) : une nouvelle hausse pourrait relever le 10 ans plutôt que l'aplatir. ING (04/11) voit le 10 ans à 5,25 % au premier trimestre.
- **Le dollar est à son plus haut annuel.** Le DXY est à 106,57 le 16/12, plus haut des 252 séances et 97e percentile sur 20 ans (dépôt). Un dollar refuge qui monte avec les taux n'annonce pas de détente.
- **Le taux réel est au 99e percentile** (2,77 %, dossier). La baisse du 10 ans, de 5,07 % à 4,84 %, est venue du point mort et non du taux réel (synthèse macro).
- **La corrélation actions-obligations est instable.** Entre SPY et AGG, elle vaut −0,19 sur 63 séances et +0,21 sur 252 (dépôt). Le scénario « taux et actions ensemble » coûte 11,8 % au livre (débat du 15/12).
- **Le seuil est étroit.** AGG perd 5,5 % par point de 10 ans (régression sur 250 séances). Atteindre +0,5 % demande donc environ 9 pb de baisse hors portage, et l'invalidation (5,07 %) coûte environ 1,3 %.

Mes deux recherches web n'ont trouvé aucune source de moins de 72 h.

## 3. Un biais commun d'un même modèle d'IA ?

Probablement en partie. Les quatre synthèses se concluent toutes par « ce n'est pas un biais commun », chacune en invoquant une donnée « distincte ». Un modèle qui écrit tous les rôles produit précisément cette justification uniforme. Le bon test porte sur le facteur de risque, et ce facteur, la duration US, est celui de la décision IEF.

## Preuve contre moi

Le 10 ans a baissé de 23 pb depuis le 18/11, malgré la hausse du 09/12. La tendance obligataire qui fonde la sous-pondération du modèle a un IC complet de −0,030 (t −1,80) et de 0,030 sur 52 semaines (t 0,34, docs/research/quant/models.md) : c'est un signal faible, voire inverse. Si la Fed aplatit la courbe, l'auteur a raison.

**Probabilité que je jugerais juste : 0,45.** Le pari ne doit pas compter comme une deuxième preuve à côté d'IEF.

## Suite donnée par le CIO

L'avocat du diable l'emporte sur la décision, pas sur le pari. AGG n'est **pas** adopté comme décision du comité : il double la décision IEF du 15/12 (corrélation 0,98), et à 0,45 l'écart à la naïve (0,419) tombe sous 5 points. Le pari de `risk-manager` est enregistré tel quel pour son score (`2026-12-16-risk-manager-1`, p 0,55). Le point 3 est retenu comme leçon (docs/research/lessons.md, 16/12) : le contrôle d'un biais commun se fait sur le facteur de risque, pas sur la formule de la synthèse.
