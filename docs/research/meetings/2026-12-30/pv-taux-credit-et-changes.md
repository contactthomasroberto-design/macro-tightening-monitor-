# PV — Desk « Taux, crédit et changes » — 30/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Présents : `rates-credit-analyst` (rédige ; rôle statu quo) et `high-yield-credit-analyst` (rôle baissier). Entrée unique : [dossier-taux-credit-et-changes.md](dossier-taux-credit-et-changes.md), tableaux non recopiés. Référence : [synthèse du 29/12](../2026-12-29/synthese-taux-credit-et-changes.md). Points précis tranchés hors dossier, dans snapshot/live/data.parquet (relevé du 30/12, 16:51-16:55 UTC) : DGS10, IEF, UUP, DXY, USDJPY, SHY, LQD, HYG, BAMLH0A0HYM2, STLFSI4.*

## Faits nouveaux depuis le 29/12

1. La clôture du 10 ans du 28/12 est publiée : 5,04 %. Celle du 29/12 manque encore.
2. USD/JPY clôture à 162,58 le 29/12. C'est une clôture datée au-dessus de 162 ; hier, on n'avait qu'un point de séance.
3. L'OAS HY est à 3,51 au 29/12, à 1 pb de 3,50.
4. Le stress St. Louis est passé à −0,72 au 25/12, contre −0,24 au 18/12.

## 1. Position de `rates-credit-analyst` (statu quo)

**Décision IEF du 15/12.** L'invalidation est fixée à DGS10 au-dessus de 5,05 % en clôture. La dernière clôture datée vaut **5,04 % le 28/12**, comme le 24/12 : la décision n'est **pas touchée, mais reste à 1 pb**. Le 29/12 n'est pas mesuré. IEF clôture pourtant à 90,51 ce jour-là contre 90,72 le 28/12 (−0,23 %), et un titre du 29/12 (Motley Fool, News du desk) parle de rendements en hausse. Je dis donc « non touchée au 28/12, non mesurée au 29/12 ». IEF est à −1,40 % depuis le 15/12 (91,83 → 90,55, en séance le 30/12).

**UUP n'est toujours pas rétro-ajusté.** Le 21/12, UUP fait −2,62 % (30,49 → 29,69) contre −0,12 % pour le DXY (106,29 → 106,16). Le gel du 28/12 tient, et la tendance de la ligne (64 %, why.csv) porte toujours le détachement.

**Le reste du livre.** SHY est à −0,10 % depuis le 15/12 contre +0,25 % visé, donc du mauvais côté. DGS2 est à 4,85 % le 28/12, à 20 pb de son invalidation. LQD est à −0,87 %, du côté de l'énoncé, avec un OAS IG à 0,96 le 29/12, à 6 pb de 0,90. L'OAS HY est à 3,51 et HY − IG à 2,55 : loin des invalidations de mon pari « OAS HY < 4,20 » (3,00 sur HY − IG ; 0 sur le stress, à −0,72). En revanche, ma thèse de paire long LQD / short HYG du 15/12, non inscrite, est **à 1 pb de son abandon** (OAS HY sous 3,50). Le DXY est à 106,94 au 30/12, du bon côté de 106,0.

**Le change.** La clôture de USD/JPY à 162,58 le 29/12 place le pari `fx-strategist` « sous 162 au 15/01 » du mauvais côté sur une clôture datée. Le point du 30/12 (162,43) reste au-dessus. La thèse de son auteur prévoit un abandon si la paire reste « durablement » au-dessus de 162 : c'est à lui d'en juger, et je le signale au comité.

**Recherche.** « 10-year Treasury yield December 29 2026 » ne donne aucune clôture de moins de 72 h : seulement des pages Kalshi du 21-22/12 et des articles de 2025. Je n'en cite rien.

**Proposition : aucune.** Tout pari de taux doublerait IEF, SHY ou LQD, et la règle du 17/12 (facteur crédit et front court) tient toujours.

## 2. Position de `high-yield-credit-analyst` (scénario baissier)

**Le risque vient des taux, pas des spreads.** L'OAS HY continue de se resserrer (3,51, −6 pb sur la semaine, −17 pb sur un mois au 29/12). Il est au percentile 91 de sa courte fenêtre de trois ans, mais Baa − 10 ans est au percentile 7 sur vingt ans (24/12). Le prix intègre un crédit sans accident. Le stress St. Louis à −0,72 (25/12) va contre moi, et je le concède.

**Le scénario baissier pour le livre.** Le 10 ans franchit 5,05 % sur une clôture que le dépôt n'a pas encore, avec un taux réel à 2,87 % (percentile 99) et un MOVE à 89,67 qui remonte (+2,78 pt sur la semaine). IEF, LQD et HYG baissent alors ensemble. Le portage du HY ne compense pas, puisqu'HYG ne fait que +0,67 % depuis le 15/12. Un spread serré à 3,51 laisse peu de coussin. À 1 pb de 3,50, l'abandon de la paire LQD/HYG ne dit pas que le crédit va bien : il dit que le prix ne paie plus le risque.

**Recherche.** « junk bond spreads December 29 2026 » ne remonte rien de moins de 72 h. Le titre Bloomberg Government du 24/12 (spreads des CCC, « fausse alerte ») a 6 jours, et Zawya, Serrari et Cryptobriefing ne sont pas datés ou sont plus anciens. Je n'en retiens rien comme chiffre d'appui.

**Proposition : aucune.** Ma vue d'un élargissement ne dépasse pas 0,5 dans son propre sens à l'horizon de 2 à 6 semaines : le stress baisse et rien de daté n'annonce un choc. De toute façon, HYG négatif doublerait LQD et l'OAS HY, et le 10 ans au-dessus de 5,05 % serait le miroir de la décision IEF.

## 3. Critique (un tour)

- `high-yield-credit-analyst` à `rates-credit-analyst` : votre statu quo affiche trois expositions du mauvais côté aux dernières clôtures datées (SHY, USD/JPY, et IEF à −1,4 % au cours). Il cache aussi que la paire LQD/HYG est à 1 pb de son abandon. « Rien à faire » ne veut pas dire « tout va bien ».
- `rates-credit-analyst` à `high-yield-credit-analyst` : votre canal par les taux est réel, mais il est déjà dans le livre : c'est l'invalidation IEF. Et un stress à −0,72 n'est pas un début d'élargissement. Votre scénario reste une hypothèse, pas une probabilité supérieure à 0,5.

Synthèse : [synthese-taux-credit-et-changes.md](synthese-taux-credit-et-changes.md). Aucun pari, aucune décision, aucun paramètre modifié.
