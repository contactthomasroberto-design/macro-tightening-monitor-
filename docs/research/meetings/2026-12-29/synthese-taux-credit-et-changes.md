# SYNTHÈSE — Desk « Taux, crédit et changes » — 29/12/2026

*Rédigée par `rates-credit-analyst`. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Les tableaux sont dans `dossier-taux-credit-et-changes.md` ; le débat est dans `pv-taux-credit-et-changes.md`.*

## Ce qui est nouveau

1. **USD/JPY a franchi 162.** Le dépôt donne 162,72 au 29/12 (point peut-être intrajournalier), contre 161,91 à la clôture du 28/12. Le pari `fx-strategist` « USD/JPY sous 162 au 15/01 » (p=0,65, naïve 0,69) est du mauvais côté au dernier point. À la dernière clôture complète, il était encore du bon côté, de 9 pips. Sans invalidation propre au pari, seule la thèse de l'auteur prévoit un abandon « si USD/JPY repasse *durablement* au-dessus de 162 sans intervention ». Une séance ne suffit pas. À constater sur la clôture du 29/12 dès qu'elle est dans le dépôt ; aucune modification de pari demandée.
2. **UUP n'est toujours pas rétro-ajusté.** Le 21/12, UUP fait −2,62 % contre −0,12 % pour le DXY dans `snapshot/live/data.parquet`. Le gel du comité est maintenu, ; la tendance de la ligne (63 %, why.csv) porte encore le détachement.
3. **Le seuil IEF est à 1 pb.** DGS10 est à 5,04 % à la clôture du 24/12, dernière datée (FRED sans 28-29/12), contre 5,05 % pour l'invalidation de la décision IEF du 15/12. Les news de 24 h (Bloomberg, MarketWatch) décrivent une baisse des Treasuries sur des craintes budgétaires et des adjudications faibles. Le seuil a pu être franchi hors du dépôt : non vérifiable ce soir, à relire à la prochaine clôture FRED.

## Ce qui ne change pas

- Le crédit reste calme : OAS HY 3,52 et IG 0,96 au 28/12, HY − IG 2,56, stress St. Louis −0,24 au 18/12, Baa − 10 ans au percentile 7 sur 20 ans (23/12). L'invalidation LQD (OAS IG 0,90) reste à 6 pb, comme le 22/12. LQD est à 102,73 au 29/12, du côté de l'énoncé.
- Le front court tient : DGS2 à 4,85 % au 24/12, à 20 pb de 5,05 %. SHY fait −0,14 % au cours depuis le 15/12, contre +0,25 % visé : du mauvais côté.
- Le DXY est à 106,66 au 29/12, du bon côté de 106,0 et à 1,66 point de l'invalidation (105,0).

## Débat

Le scénario baissier de `fx-strategist` (dollar refuge après les frappes sur Cuba, yen au plus bas depuis juillet, taux longs en hausse) colle aux prix du jour, mais sans véhicule qui ne double pas le livre : un yen court double USD/JPY, l'euro ou le dollar doublent le DXY, et UUP est gelé. Côté taux, tout pari double SHY, IEF ou LQD, et la règle du 17/12 interdit un nouveau pari sur le facteur crédit et front court. La critique de `fx-strategist` est retenue : le pari SHY et la décision IEF forment une seule vue sur la duration, et tous deux sont du mauvais côté au cours. Ils ne se confirment pas l'un l'autre.

Aucune vue baissière ne remplit la règle d'entrée dans les poids, ce qui demanderait une probabilité supérieure à 0,5 dans son propre sens sur une série non encore portée. Aucune source web de moins de 72 h (2 recherches par membre) : seules les news du dossier sont fraîches.

## Bloc de propositions

```yaml
proposals: []
market: "Prix du jour : DXY 106,66 et USD/JPY 162,72 au 29/12 ; DGS10 5,04 % et DGS2 4,85 % au 24/12 (dernière clôture FRED) ; OAS HY 3,52 au 28/12. Aucun pari ne se distingue de ces prix sans doubler une exposition déjà portée."
houses: "Morgan Stanley (16/11) UUP +0,5 et FXY −1, ING (10/11) UUP +0 ; Goldman (16/11) IEF +0,5, ING taux (04/11) IEF −0,5 : maisons partagées, rien de neuf depuis le 28/12."
model: "Lignes UUP 8 % (tendance 63 %, gelée), SHY 5,1 %, AGG 28,3 % (why.csv) : rien ne s'écarte du modèle sans recouper SHY, IEF, LQD, OAS HY, DXY ou USD/JPY."
invalidation: "À relire à la prochaine séance : DGS10 au-dessus de 5,05 % en clôture datée (décision IEF), OAS IG sous 0,90 (LQD), DGS2 au-dessus de 5,05 % (SHY), DXY sous 105,0, et USD/JPY durablement au-dessus de 162 sans intervention, constaté sur clôture datée (abandon de la thèse fx-strategist)."
```

