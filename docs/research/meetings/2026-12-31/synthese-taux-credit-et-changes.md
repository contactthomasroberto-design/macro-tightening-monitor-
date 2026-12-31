# SYNTHÈSE — Desk « Taux, crédit et changes » — 31/12/2026

*Rédigée par `rates-credit-analyst`. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Tableaux : [dossier](dossier-taux-credit-et-changes.md) ; débat : [PV](pv-taux-credit-et-changes.md) ; séries : snapshot/live/data.parquet (relevé du 31/12, 16:52-16:55 UTC). Les cours du 31/12 sont des cours de séance.*

## Bilan : trois des six expositions du desk sont perdues ou hors thèse

### 1. La décision IEF du 15/12 est invalidée

L'invalidation est fixée à DGS10 au-dessus de 5,05 % en clôture. **Le 10 ans a clôturé à 5,07 % le 29/12** (bulletin, section 2 du dossier ; DGS10 du dépôt). C'était la clôture « non mesurée » de notre synthèse du 30/12. Le seuil est donc touché, et la décision est invalidée selon ses propres termes. Le comité doit la retirer ou la renouveler : le desk ne la modifie pas. Le pari IEF de `macro-strategist` (IEF > +1 % au 22/01) tombe sur la même clôture, comme le signale la synthèse macro du jour.

### 2. Les autres invalidations, contre la dernière clôture datée

- **SHY > +0,25 % au 15/01** : pas d'invalidation. DGS2 est à 4,85 % le 29/12, à 20 pb de 5,05 %. Le pari reste du **mauvais côté** : −0,10 % au cours depuis le 15/12, à la clôture du 30/12.
- **LQD négatif au 22/01** : pas d'invalidation. L'OAS IG est à 0,96 le 30/12, à 6 pb de 0,90, et le 10 ans à 5,07 %, loin de 4,70 %. Le pari est du côté de l'énoncé, à −0,90 % au cours.
- **OAS HY < 4,20 au 15/01** : pas d'invalidation. L'OAS HY est à 3,56 le 30/12, HY − IG à 2,60 (seuil 3,00) et le stress St. Louis à −0,72 le 25/12 (seuil 0). La paire LQD/HYG, non inscrite, s'éloigne de son abandon à 3,50.
- **DXY > 106,0 au 15/01** : pas d'invalidation. Le DXY est à 107,00 le 30/12, loin de 105,0, et aucune intervention japonaise n'est confirmée. Le pari est du bon côté.
- **USD/JPY < 162 au 15/01** : ce pari n'a pas d'invalidation écrite. Il est du **mauvais côté** sur trois points datés de suite : 162,58 le 29/12, 162,74 le 30/12, puis 162,87 en séance le 31/12. `fx-strategist`, qui en est l'auteur, juge rempli son critère « durablement au-dessus de 162 sans intervention » et **abandonne la thèse**. Le pari n'est pas modifié.

## UUP n'est pas rétro-ajusté

Le 21/12, UUP fait **−2,62 %** contre **−0,12 %** pour le DXY dans le dépôt. Ce sont les mêmes chiffres qu'hier, dix jours après le détachement. Le gel du 28/12 reste en place et sa condition de levée n'est pas remplie.

## Alerte BIL (z +2,7)

Mécanique : +0,03 % sur le jour pour un écart-type quotidien d'environ 0,01 % sur trois mois. C'est le portage d'un fonds monétaire rapporté à une volatilité minuscule, pas un signal.

## Lecture sous la règle H64

Le modèle lit chaque pari comme `direction × 2 × (p − naïve)` depuis le 16/12. Deux de nos paris ont moins de 5 points d'écart à la naïve et ne sont donc pas des opinions : LQD (0,43 contre 0,40) et USD/JPY (0,65 contre 0,69). Le pari DXY (0,55 contre 0,64) entre comme une vue baissière sur le dollar par rapport à l'histoire. Il compense en partie la ligne UUP, comme l'écrivait la note du 18/12. Le pari OAS HY (0,60 contre 0,85) entre comme une vue d'élargissement, conforme à son intention. Nos leçons des 22-23/12 sur le « sens dans les poids » reposaient sur l'ancienne règle et sont corrigées en mémoire.

## Débat

`fx-strategist` défend un scénario baissier : dollar refuge, taux réel à 2,89 % (percentile 99) et MOVE à 96,05 (+7,41 pt le 31/12). Le livre le porte déjà par UUP, qui est gelé, et par le pari DXY. Le statu quo du crédit tient : spreads stables, Baa − 10 ans au percentile 7. Celui de la duration est tombé avec la clôture du 29/12.

Sources web : une recherche par membre. La seule source de moins de 72 h est Stockanalysis (29/12), qui donne le 10 ans à 5,054 % en début de séance ; elle est secondaire et concorde avec FRED. Rien de moins de 72 h sur le yen.

## Propositions

```yaml
proposals: []
market: "DGS10 5,07 % et DGS2 4,85 % au 29/12 (FRED), OAS HY 3,56 et IG 0,96 au 30/12, DXY 107,00 et USD/JPY 162,74 au 30/12, MOVE 96,05 au 31/12 : un pari sur le 10 ans serait le miroir de la décision IEF invalidée, un pari dollar doublerait UUP et le pari DXY"
houses: "Goldman (16/11) IEF +0,5 et HYG −1 ; ING taux (04/11) IEF −0,5 ; Morgan Stanley (16/11) UUP +0,5 et FXY −1 ; rien de moins de 72 h"
model: "AGG 28,4 % (macro 80 %), UUP 8,2 % (tendance 63 %, gelée), SHY 5,1 % (tendance 80 %) dans why.csv ; la vue baissière va contre AGG et SHY, mais l'invalidation IEF la porte déjà"
invalidation: "à relire : DGS2 au-dessus de 5,05 % (SHY), OAS IG sous 0,90 ou 10 ans sous 4,70 % (LQD), HY − IG au-dessus de 3,00 ou stress au-dessus de 0 (OAS HY), DXY sous 105,0 ou intervention confirmée (DXY) ; décision IEF : au comité"
```
