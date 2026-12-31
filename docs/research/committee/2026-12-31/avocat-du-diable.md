# Avocat du diable — « dix séances sans décision : l'inaction n'est pas neutre »

Comité du soir du 31/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `us-economist`. Aucun desk n'a fait de proposition ce soir. L'avocat attaque la position de fond du comité : depuis le 15/12, dix séances tenues (16, 17, 18, 22, 23, 24, 28, 29, 30 et 31/12) n'ont produit aucune décision du CIO (archive/decisions.csv).

## Thèse

1. **La vue du comité dans les poids est entièrement celle du 15/12, et elle est en partie cassée.** `committee_scores` (H64, en place depuis le 16/12) lit encore cinq décisions du 15/12 :
   - SPY au-dessus de −3 % : 2 × (0,60 − 0,848) = −0,50, une vue baissière, avec une invalidation touchée le jour même ;
   - SHY positif : +0,43 ;
   - IEF positif : +0,16, invalidée le 29/12 (10 ans à 5,07 %) ;
   - les deux VIXM négatif, en moyenne autour de −0,05.

   Le comité pèse 20 % de la sous-pondération des actions US (why.json du 31/12) avec une vue que plus personne ne défend.
2. **Le filtre est devenu un mur.** Chaque contrôle ajouté depuis le 15/12 était justifié pris à part : naïve, doublon d'exposition, pari relatif exclu, queue exclue, prix de marché exigé. Ensemble, ils ont rejeté tout ce qui passait. Le 18/12, EWJ a même été rejeté sur une règle qui n'existait plus (erratum du 30/12).
3. **Les résultats ne disent pas que le comité aurait dû s'abstenir.** Sur trois paris notés, le Brier de l'équipe est de 0,170 contre 0,395 pour la naïve (analyst_scoreboard.csv). Mais ce chiffre est porté par un pari sur une hausse de la Fed déjà annoncée (Brier 0,005) : il ne prouve rien dans un sens ni dans l'autre.

## Ce que l'avocat demande

Ne pas confondre prudence et absence. Soit le comité trouve des vues réelles, à 5 points au moins de la naïve, soit il dit au propriétaire que la famille « comité » porte aujourd'hui surtout des vues périmées. Ce serait un argument de plus pour la règle « une décision invalidée sort des poids », transmise le 30/12.

## Preuve contre moi

- **Pas de pari de circonstance.** Prendre une décision pour neutraliser la vue SPY du 15/12, par exemple « SPY au-dessus de −3 % » à une probabilité proche de la naïve, serait un pari sans opinion. C'est précisément ce que la règle des 5 points interdit.
- **Un poids faible.** Le poids du comité est de 0,05 : la vue périmée pèse peu dans le livre.
- **Des rejets mesurés.** Les rejets des desks étaient datés et chiffrés, pas réflexes.

**Recommandation de l'avocat : aucune décision de circonstance ; écrire au propriétaire que la vue du comité dans les poids est périmée, et chiffrer ce qu'elle représente.**

## Suite donnée par le CIO

Le comité suit l'avocat : aucune décision de circonstance. La note du 31/12 chiffre la vue périmée (section 5) et renforce la demande au propriétaire (section 10).
