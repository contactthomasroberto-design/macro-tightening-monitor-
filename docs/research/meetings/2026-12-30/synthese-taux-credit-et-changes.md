# SYNTHÈSE — Desk « Taux, crédit et changes » — 30/12/2026

*Rédigée par `rates-credit-analyst`. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Tableaux : [dossier](dossier-taux-credit-et-changes.md) ; débat : [PV](pv-taux-credit-et-changes.md) ; séries : snapshot/live/data.parquet (relevé du 30/12, 16:51-16:55 UTC).*

## Décision IEF du 15/12

L'invalidation est fixée à DGS10 au-dessus de 5,05 % en clôture. La dernière clôture datée est celle du **28/12 : 5,04 %**, comme le 24/12. La décision **n'est pas invalidée**, mais elle reste à **1 pb** du seuil. La clôture du 29/12 n'est pas encore dans le dépôt. Ce jour-là, IEF a perdu 0,23 % (90,72 → 90,51) et un titre du dossier parle de rendements en hausse. Le seuil a donc pu être franchi le 29/12 sans être mesuré. IEF est à −1,40 % depuis le 15/12 au cours de séance du 30/12, du mauvais côté de « IEF positif ». À relire sur la clôture FRED du 29/12.

## UUP : toujours pas rétro-ajusté

Le 21/12, UUP affiche **−2,62 %** contre **−0,12 %** pour le DXY dans `snapshot/live/data.parquet`. Ce sont les mêmes chiffres qu'hier : la série n'a pas été corrigée, neuf jours après le détachement. Le gel du 28/12 reste justifié, et sa condition de levée n'est pas remplie. La tendance de la ligne (64 % du poids UUP, why.csv) porte toujours l'artefact.

## Faits nouveaux

1. **USD/JPY a clôturé au-dessus de 162** : 162,58 le 29/12, puis 162,43 au point du 30/12. Le pari `fx-strategist` « sous 162 au 15/01 » (p=0,65, naïve 0,69) est maintenant du mauvais côté sur une clôture datée. Sa thèse prévoit un abandon si la paire reste « durablement » au-dessus de 162 sans intervention. Deux points ne suffisent pas encore à le dire : c'est à l'auteur, absent, d'en juger. Le comité doit le savoir.
2. **OAS HY à 3,51 au 29/12**, soit 1 pb au-dessus du seuil d'abandon (3,50) de la paire long LQD / short HYG du 15/12, qui n'est pas inscrite comme pari. Ce même seuil est l'un des critères d'invalidation du pari « XLF sous −3 % » du desk Secteurs.
3. **Stress St. Louis à −0,72 au 25/12**, contre −0,24 le 18/12. L'invalidation du pari « OAS HY < 4,20 », fixée à un stress au-dessus de 0, s'éloigne.

## Ce qui ne change pas

- SHY : −0,10 % depuis le 15/12, contre +0,25 % visé. DGS2 est à 4,85 % le 28/12, à 20 pb de 5,05 %.
- LQD : −0,87 %, du côté de l'énoncé. OAS IG à 0,96, à 6 pb de l'invalidation fixée à 0,90.
- DXY : 106,94 le 30/12, du bon côté de 106,0.

## Débat

`high-yield-credit-analyst` voit le risque dans les taux et non dans les spreads. Le 10 ans franchirait 5,05 % avec un taux réel à 2,87 % (percentile 99) et un MOVE en hausse. IEF, LQD et HYG baisseraient alors ensemble sur un spread trop serré pour amortir le choc (Baa − 10 ans au percentile 7 sur 20 ans). Le statu quo répond que ce canal est déjà dans le livre, par l'invalidation IEF, et qu'un stress à −0,72 ne montre aucun début d'élargissement.

Deux points sont retenus. D'abord, trois expositions sont du mauvais côté aux dernières clôtures datées (SHY, USD/JPY, IEF au cours), et « rien à proposer » ne doit pas le masquer. Ensuite, la vue baissière ne dépasse pas 0,5 dans son propre sens et n'a aucun véhicule propre : HYG négatif doublerait LQD et l'OAS HY, et un 10 ans au-dessus de 5,05 % serait le miroir de la décision IEF.

Sources web : une recherche par membre. Aucune source de moins de 72 h n'a été trouvée, donc rien n'est cité ; seules les news du dossier (24 h) sont fraîches.

## Propositions

```yaml
proposals: []
market: "DGS10 5,04 % et DGS2 4,85 % au 28/12 (FRED), OAS HY 3,51 et IG 0,96 au 29/12, DXY 106,94 et USD/JPY 162,43 au 30/12 : aucun pari ne se distingue de ces prix sans doubler IEF, SHY, LQD, l'OAS HY, le DXY ou USD/JPY."
houses: "Goldman (16/11) IEF +0,5 et HYG −1 ; ING taux (04/11) IEF −0,5 ; Morgan Stanley (16/11) UUP +0,5 et FXY −1 ; rien de plus récent."
model: "AGG 28,4 % (macro 80 %), UUP 8,1 % (tendance 64 %, gelée), SHY 5,1 % (tendance 80 %) dans why.csv : la vue baissière irait contre AGG, mais elle est déjà portée par l'invalidation IEF."
invalidation: "À relire : DGS10 au-dessus de 5,05 % sur la clôture du 29/12 ou une suivante (décision IEF), OAS HY sous 3,50 (paire LQD/HYG ; XLF sous −3 %), OAS IG sous 0,90 (LQD), DGS2 au-dessus de 5,05 % (SHY), DXY sous 105,0, USD/JPY au-dessus de 162 en clôture une séance de plus (thèse fx-strategist)."
```
