# SYNTHÈSE — Desk « Stratégies alternatives » — 31/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Rédigée par `cta-trend-strategist`, seul présent. Débat : [PV](pv-strategies-alternatives.md). Tableaux : [dossier](dossier-strategies-alternatives.md), non recopiés. Séries : snapshot/live/data.parquet (relevé du 31/12, 16:52-16:55 UTC ; cours du 31/12 en séance). Les paris de `volatility-tail-strategist` et de `multi-strategy-analyst`, absents, ne sont pas relus ici.*

## 1. Rétro-ajustement : KMLM et DBMF ne sont toujours pas corrigés

- **KMLM (détenu, gelé depuis le 28/12)** : le 22/12, il fait **−4,47 %** contre −0,03 % pour DBMF dans le dépôt, comme les jours précédents, neuf jours après le détachement. La condition de levée du gel (rendement du 22/12 corrigé) n'est pas remplie, et le gel reste en place.
- **DBMF (non détenu)** : le 30/12, il fait **−5,13 %** dans le dépôt, contre −0,18 % pour KMLM, −1,11 % pour CTA et +0,76 % pour WTMF. C'est une distribution non ajustée. Ses mesures à une semaine, à un mois et de tendance sont faussées à partir du 30/12. Il n'y a pas de gel à poser, puisque la ligne n'est pas détenue.

Deux des quatre fonds de managed futures sont donc illisibles. L'écart de TREND aux fonds ne se mesure plus que sur WTMF et CTA.

## 2. Fait nouveau : le calme se fissure

Le VIX clôture à 16,82 le 30/12 et monte à 18,68 en séance le 31/12. Le MOVE passe à 96,05 (+7,41 pt en séance). Le S&P 500 clôture à 7 331 le 30/12. Le 10 ans a clôturé à 5,07 % le 29/12, et USD/JPY est au-dessus de 162 depuis trois séances. Le choc vient des taux et du dollar.

## 3. Invalidation du pari ouvert du membre

**VIXM perd plus de 5 % au 15/01** (`cta-trend-strategist`, p=0,38, naïve 0,29) : aucune des trois conditions n'est touchée aux clôtures datées.
- VIX à 16,82 le 30/12, sous 30.
- VIX/VIX3M à 0,88 au 30/12 (16,82 / 19,12), sous 1,00.
- OAS HY à 3,56 le 30/12, sous 4,20.

Le pari est du bon côté : VIXM fait −11,1 % depuis le 15/12 à la clôture du 30/12, mais il remonte de 1,0 % en séance le 31/12. La thèse TREND du 15/12 n'est pas abandonnée, puisque le S&P 500 reste loin de 6 910.

## 4. TREND : il fait son travail, mais il double le livre

Selon la note calculée, TREND est long dollar (+15 %), court yen (−23 %), court euro (−20 %), court TIPS (−28 %) et court Treasuries 7-10 ans (−6 %). Il est au plus haut de trois ans (+1,9 % sur un mois). Il gagne dans le choc de taux et de dollar, ce qui est son rôle. Mais il porte **la même mise que UUP**, dont la tendance fait 63 % du poids, et la même que la duration courte. Le comité doit voir ces positions comme une seule exposition au dollar et aux taux. Le cuivre (CPER +10,4 % en séance) ne le touche qu'à −1 %.

## 5. Contre-thèses

- **Statu quo** : le VIX à 18,68 reste sous sa médiane de 20 ans (percentile 58), la courbe est en contango, l'OAS HY est à 3,56 et le stress à −0,72. Une hausse un 31 décembre, sur volumes minces, ressemble au saut du MOVE du 28/12, qui ne s'est pas prolongé.
- **Baissier** : le risque est le retournement des tendances de TREND, pas la baisse des actions. Une intervention japonaise au-dessus de 162 ferait baisser ensemble le dollar et les taux. TREND perdrait alors sur le yen, le dollar et la duration courte, pendant que UUP, gelé, ne peut pas être réduit. Si la volatilité des taux passe aux actions, VIXM rebondit contre mon pari.

Une recherche web sur le positionnement des CTA n'a rien donné de moins de 72 h (le plus récent : BofA, 08/11). Rien n'est cité.

## 6. Propositions

Aucune. Un pari dollar ou yen doublerait UUP et les paris du desk Taux et changes, et un pari VIX doublerait le pari VIXM et ceux de `volatility-tail-strategist`. Un pari sur KMLM, DBMF ou CTA lirait des prix faussés ou suivrait la tendance du modèle.

```yaml
proposals: []
market: "VIX 16,82 (30/12) et 18,68 en séance (31/12), VIX/VIX3M 0,88 (30/12, contango), MOVE 96,05 (31/12), OAS HY 3,56 (30/12) : le marché intègre encore un régime calme sur les actions, pas sur les taux"
houses: "seule J.P. Morgan AM (19/10, DBMF +0,5), sur une série désormais faussée par la distribution du 30/12 ; rien de moins de 72 h sur les managed futures"
model: "seule ligne du desk dans why.csv : VNQ (tendance 99 %) ; TREND va dans le sens de la tendance du modèle sur UUP (63 %) et la double"
invalidation: "pari VIXM abandonné si le VIX clôture au-dessus de 30, si VIX/VIX3M dépasse 1,00 deux clôtures de suite ou si l'OAS HY dépasse 4,20 ; gel de KMLM levé selon la condition du 28/12 (rendement du 22/12 corrigé), non modifiée ; mesures de DBMF exclues jusqu'à la correction du 30/12"
```

Aucun pari, aucune décision, aucun paramètre modifié.
