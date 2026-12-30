# SYNTHÈSE — Desk « Secteurs » — 30/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Rédigée par `financials-analyst` (statu quo), avec `semis-tech-analyst` (scénario baissier). Chiffres : [dossier](dossier-secteurs.md), [PV](pv-secteurs.md), snapshot/live/data.parquet (relevé du 30/12, 16:51-16:53 UTC). Aucun tableau recopié.*

## Fait nouveau : une invalidation touchée depuis le 23/12

Le pari `financials-analyst` « XLF sous −3 % au 22/01 » (p=0,27, naïve 0,20) prévoit une invalidation si XLF clôture au-dessus de 55,50 $. Or XLF a clôturé à **55,52 $ le 23/12**, puis à 56,10 $, 55,98 $ et 55,97 $ (24, 28 et 29/12), et il cote 55,595 $ en séance le 30/12. **L'invalidation est touchée depuis le 23/12.** Le desk ne l'a relevé ni le 24, ni le 28, ni le 29/12 : la synthèse d'hier présentait encore ce pari comme le porteur de la vue baissière sur les financières. Cause : le dossier ne donne pas XLF en dollars, et personne n'a relu le seuil dans le magasin. Le pari n'est pas modifié ; le constat est signalé au comité. Le second critère du pari (OAS HY sous 3,50) n'est pas touché, mais l'OAS est à 3,51 le 29/12.

La vue baissière sur les financières n'a donc plus de pari vivant dans son sens. L'autre pari XLF, « au-dessus de +2 % » à 0,42, est du bon côté : +5,68 % depuis le 15/12.

## Pari NVDA à échéance le 31/12

NVDA vaut 137,145 $ au point de séance du 30/12, soit **−2,12 % sur le jour** par rapport à la clôture du 29/12 (140,11 $) et −9,01 % depuis le 18/11 (150,72 $). Il faudrait environ +9,9 % d'ici la clôture du 31/12 : le pari est perdu sauf accident. Une ligne datée du 30/12 a été ajoutée à la fiche, sans modifier le pari. Correction : la clôture du 29/12 est de 140,11 $ dans le magasin, et non de 140,99 $ comme écrit hier. C'est le second écart de chiffre sur cette fiche.

## Ce qui ne change pas

- **MU négatif au 22/01** : −12,95 % depuis le 18/12, du bon côté, loin de l'invalidation (859,64 $). D'après les clôtures de Séoul du 29/12, HYNIX fait −5,55 % et SAMSUNG +1,68 % depuis le 18/12 : le second critère, qui exige les deux à plus de +5 %, n'est pas rempli.
- **LQD négatif** : −0,87 % depuis le 15/12, du côté de l'énoncé.
- **Crédit** : le stress St. Louis est à −0,72 au 25/12. Les critères d'abandon du statu quo (OAS HY au-dessus de 4,50, stress au-dessus de 0) sont loin.

## Désaccords

- **Les régionales.** Pour le scénario baissier, KRE à −12,5 % sur un mois (−1,5 % sur le jour) pendant que XLF monte trahit un stress que les séries de crédit ne voient pas. Le statu quo répond que KRE n'a pas de série et qu'aucune source datée ne relie cette baisse au crédit. La thèse est suivie au scanner, sans pari.
- **La mémoire.** Le scénario baissier voit la suite du choc dans le titre Bloomberg (Samsung vers son pire trimestre en 26 ans) et dans la semaine de Micron (−7 %, vente d'un administrateur, échéance des permis chinois, News du desk). Le statu quo répond que SAMSUNG fait +1,7 % depuis le 18/12 et qu'un bilan trimestriel n'est pas une nouvelle. Le modèle reste long d'environ 5,5 points sur ce facteur (why.csv) : c'est le risque à suivre.

Sources web : une recherche par membre. La seule source de moins de 72 h est le communiqué de la Fed du [29/12/2026](https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261229a.htm) sur les seuils du Community Reinvestment Act, sans effet sur les paris.

## Propositions

Aucune vue baissière ne dépasse 0,5 dans son propre sens avec une preuve datée. Sur la mémoire, tout pari doublerait MU (HYNIX, SAMSUNG). Un pari NVDA négatif irait avec le modèle.

```yaml
proposals: []
market: "XLF 55,595 $ et NVDA 137,145 $ en séance le 30/12, MU 712,35 $ à la clôture du 29/12, OAS HY 3,51 au 29/12 : aucun stress de crédit dans les prix ; aucun prix daté (options, positionnement) pour s'en distinguer"
houses: "HSBC neutre sur NVDA (14/11) ; vendeurs de la mémoire à +1 (13/11) ; Goldman +1 sur HYNIX et SAMSUNG (10/11) ; aucune maison sur les banques dans le dossier"
model: "MU +2,1, SAMSUNG +1,8, HYNIX +1,6, NVDA −1,7 pt (why.csv) ; le scénario baissier va contre le modèle sur la mémoire, mais il est déjà porté par le pari MU"
invalidation: "statu quo abandonné si l'OAS HY dépasse 4,50 ou si le stress St. Louis passe au-dessus de 0 ; scénario baissier mémoire abandonné si HYNIX et SAMSUNG gagnent chacun plus de 5 % depuis le 24/12"
```

## Signalements au comité (sans modification)

- `2026-12-15-financials-analyst-3` : invalidation « XLF au-dessus de 55,50 $ en clôture » touchée le 23/12 (55,52 $), et toujours touchée depuis.
- Fiche NVDA : la clôture du 29/12 est corrigée à 140,11 $ (et non 140,99 $). À vérifier par `data-quality-engineer`, avec l'écart du 28/12.
