# Débat 1 : la duration (AGG au-dessus de +0,5 % au 22/01)

*Comité du soir du 16/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Un seul tour, sans répliques. Toutes les voix sont rédigées par le même modèle d'IA. Calculs faits sur le dépôt avec `get`, au 16/12.*

## `risk-manager` : pour AGG (p 0,55, naïve 0,419)

1. **Le statu quo paie.** La Fed a monté le 09/12, mais le 10 ans est passé de 5,07 % (18/11) à 4,84 % (15/12). Les conditions financières sont neutres (NFCI au 57e percentile, dossier). Sur 20 ans, le Baa − Treasury est au 10e percentile : la peur se lit sur des fenêtres de 3 ans, pas dans les mesures longues.
2. **Le modèle lit la tendance, pas le niveau.** Il sous-pondère AGG de 10,9 pts. Or la tendance sur les obligations a un IC complet de −0,030 (t −1,80, docs/research/quant/models.md), et ce signal n'a aucun pouvoir sur cette classe. Avec un taux réel à 2,77 % (99e percentile), le portage fait l'essentiel du travail.
3. **La corrélation est concédée.** AGG et la décision IEF sont corrélés à 0,98 : c'est la même exposition. Je ne demande pas un pari de plus. Je demande que le comité reconnaisse que le seul vrai risque du livre est un choc de taux réel, et que cette ligne paie si ce choc ne vient pas.
4. **Cohérence avec mes paris courts.** SPY −3 % et HYG −2 % gagnent dans un stress de crédit, et AGG gagne si les taux longs baissent. L'ensemble ne tient que si la corrélation SPY-AGG reste négative. Elle l'est sur 63 séances (−0,19), mais pas sur 252 (+0,21). C'est ma faiblesse, je la nomme.

Invalidation : 10 ans au-dessus de 5,07 % en clôture, soit une perte d'environ 1,3 % (sensibilité de −5,5 % par point).

## `fx-strategist` : dollar refuge, taux en hausse

1. **Le dollar casse son plafond.** Le DXY est à 106,57 le 16/12 : plus haut des 252 séances, +2,9 % sur un mois, 97e percentile sur 20 ans (dépôt). Le plus haut annuel précédent était 105,76 (mql5, 14/12, via le dossier).
2. **La hausse du jour ne vient pas de l'Europe seule.** Reuters (News du desk) rapporte des taux et un dollar qui montent ensemble, avec la crainte d'une nouvelle hausse de la Fed. Quand le dollar et les taux montent ensemble, la duration perd son rôle de refuge, et c'est le dollar qui le prend.
3. **Le marché intègre déjà des hausses.** Environ +47 pb sont intégrés à 12 mois (note du 15/12), et la pente n'est qu'à 0,19. Une hausse surprise ne peut plus aplatir beaucoup : elle relève le 10 ans.
4. **Les catalyseurs penchent contre.** BCE le 17/12, BoJ les 17-18/12. Un euro faible et un yen à 162 nourrissent le dollar et retirent un acheteur étranger marginal de Treasuries. Les détentions étrangères au plus haut depuis juin (Bloomberg, via la synthèse taux) jouent en sens inverse ; je le concède.

Mon estimation pour AGG est proche de la naïve, autour de 0,42. Mon pari DXY au-dessus de 106 (p 0,55, naïve 0,63) est la couverture naturelle de ce scénario.

## `macro-strategist` : IEF et point mort, une seule exposition ?

1. **Oui pour IEF et AGG.** La décision IEF positif à 0,62 porte déjà la duration. AGG ajoute le même facteur, avec un peu de crédit.
2. **Non, pas tout à fait, pour T10YIE sous 2,00** (p 0,42, naïve 0,204). Les rendements d'IEF ont une corrélation de −0,53 avec les variations du point mort sur 252 séances (−0,45 sur 63) : les deux paris gagnent ensemble quand le point mort baisse. Mais si le taux réel monte, IEF et AGG perdent alors que le point mort peut rester sous 2,00. La partie commune est le scénario « réaccélération de l'inflation », qui fait perdre les trois paris.
3. **Ma lecture.** Le point mort est à 2,09 le 16/12. La baisse du 10 ans est venue du point mort, pas du réel (2,77 %, 99e percentile). Le pari le plus pur de ma thèse est donc T10YIE, pas AGG. Si le comité retient AGG, il double IEF et ne teste rien de neuf.
4. **Le juge commun est le CPI core de décembre** à +0,4 % ou plus sur un mois : c'est l'invalidation d'IEF et du point mort, et elle devrait aussi s'appliquer à AGG.

**Points à arbitrer pour le CIO** : compter AGG comme un doublon d'IEF (corrélation 0,98) ou comme une opinion distincte ; aligner l'invalidation d'AGG sur le CPI core ; dire si DXY au-dessus de 106 et AGG positif peuvent gagner ensemble ; garder T10YIE comme seule expression non dupliquée de la thèse désinflationniste.
