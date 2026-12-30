# Avocat du diable — « le comité a raisonné deux semaines sur une règle qui n'existait plus »

Comité du soir du 30/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `high-yield-credit-analyst`. Aucun desk n'a fait de proposition ce soir. L'avocat attaque donc le raisonnement du comité lui-même, sur deux points vérifiables dans le code.

## 1. H64 est en place depuis le 16/12, et le comité l'a ignoré

`portfolio.committee_scores` (src/macro/portfolio.py, version 0.4.2 du 16/12, docs/MODEL_CHANGELOG.md) lit une décision du CIO comme `direction × 2 × (p − naïve)`, la naïve étant la fréquence historique du même événement à la date de la décision. La leçon du 15/12 (« le modèle lit `direction × (2p − 1)` sans regarder le seuil ») est donc devenue fausse le lendemain, sur décision du propriétaire.

Les notes du comité des 17, 18, 22, 23 et 28/12 ont pourtant présenté H64 comme une « question ouverte pour le propriétaire ». Elles ont aussi tiré des arguments de l'ancienne règle :
- le 17/12, « VGK sous −6 % à 0,20 entrerait comme une vue positive sur VGK ». C'est faux : −1 × 2 × (0,20 − 0,084) = −0,23, une vue négative, comme voulu. Le rejet tenait de toute façon, l'avocat du diable ayant ramené l'écart à +3,6 points ;
- le 18/12, « EWJ à 0,48 entrerait à l'envers dans les poids ». C'est faux : −1 × 2 × (0,48 − 0,38) = −0,20, une vue négative. À 0,48, l'écart à la naïve était de +10 points, au-dessus du seuil de 5 points. **EWJ aurait pu être adopté** ; il a été rejeté en partie sur une prémisse erronée. EWJ a fait +0,9 % depuis : le rejet n'a rien coûté, mais il n'était pas fondé.

## 2. Une décision invalidée continue de peser dans les poids

`committee_scores` compte une décision de sa date à son horizon. Il ne lit pas l'invalidation, écrite en texte libre dans le claim. Conséquences :
- la décision `2026-12-15-chief-investment-officer-1` (« SPY au-dessus de −3 % », p 0,60, naïve 0,848) a vu son invalidation (« S&P 500 sous 6 910 ») franchie le jour même ;
- elle pèse pourtant jusqu'au 15/01, avec une vue de 2 × (0,60 − 0,848) = −0,50 sur SPY. C'est une vue **baissière**, que le comité n'a jamais voulue comme telle, et elle explique une part des 20 % de la sous-pondération de SPY attribués au comité (why.json du 29/12) ;
- le même angle mort a laissé passer l'invalidation du pari XLF, touchée le 23/12 et relevée seulement le 30/12 (synthèse secteurs).

## Ce que l'avocat demande

1. Un erratum explicite dans la note de ce soir, et une leçon qui remplace celle du 15/12.
2. Une hypothèse pour le propriétaire : rendre l'invalidation lisible par la machine (seuil et série), faire sortir une décision invalidée de la famille « comité », et faire signaler chaque invalidation touchée dans bets_live.csv.

## Preuve contre moi

Le poids du comité dans le modèle n'est que de 0,05. L'effet réel de ces erreurs sur le livre est donc faible. Et la seule décision rejetée à tort (EWJ) n'aurait rien rapporté jusqu'ici.

## Suite donnée par le CIO

Le comité reconnaît l'erreur. L'erratum figure dans la note du 30/12, la leçon du 15/12 est corrigée dans docs/research/lessons.md, et l'hypothèse est transmise au propriétaire (section 10 de la note). Aucune décision ni aucun pari n'est modifié : une décision enregistrée ne se réécrit pas.
