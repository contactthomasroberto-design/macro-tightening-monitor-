# PV — Stratégies alternatives — 31/12/2026 (fonds modèle, portefeuille sur papier, aucune recommandation d'investissement)

*Présent : `cta-trend-strategist`, seul ; il écrit lui-même les deux contre-thèses. Entrée unique : [dossier-strategies-alternatives.md](dossier-strategies-alternatives.md), dont les tableaux ne sont pas recopiés. Référence : [synthèse du 30/12](../2026-12-30/synthese-strategies-alternatives.md). Points tranchés hors dossier : KMLM, DBMF, CTA, WTMF, VIXM, VIXCLS, VIX3M et SPX dans snapshot/live/data.parquet (relevé du 31/12, 16:52-16:55 UTC ; cours du 31/12 en séance), et ma note calculée (docs/research/desk/cta-trend-strategist.md) pour les positions de TREND.*

## Position (`cta-trend-strategist`)

**Fait nouveau : le calme se fissure, et dans le sens de TREND.** Le VIX clôture à 16,82 le 30/12 et monte à 18,68 en séance le 31/12. Le MOVE passe à 96,05 (+7,41 pt en séance). Le S&P 500 clôture à 7 331 le 30/12, puis 7 240 en séance. Le 10 ans a clôturé à 5,07 % le 29/12, et USD/JPY reste au-dessus de 162 depuis trois séances. TREND est déjà placé pour ce choc. D'après ma note calculée, il est long dollar (+15 %), court yen (−23 %) et euro (−20 %), court TIPS (−28 %) et court Treasuries 7-10 ans (−6 %). Il est à 0 % sous son plus haut de trois ans, avec +1,9 % sur un mois. Il joue son rôle : il gagne quand taux et dollar montent ensemble. Mais il **double** la ligne UUP (portée à 63 % par la tendance) et la duration courte déjà perdue par la décision IEF. Ce n'est pas une diversification. Le risque des 5 % suivants est un retournement du yen sur intervention : avec −23 % sur le yen et +15 % sur le dollar, ce serait la perte la plus rapide du sleeve. Le cuivre (CPER +10,4 % en séance) ne touche TREND qu'à −1 %.

**Mon pari VIXM < −5 % au 15/01 (p=0,38, naïve 0,29)** : aucune invalidation n'est touchée. Le VIX clôture à 16,82 le 30/12, loin de 30. Le rapport VIX/VIX3M vaut 16,82 / 19,12, soit 0,88 au 30/12, sous 1,00. L'OAS HY est à 3,56, sous 4,20. VIXM fait −11,1 % depuis le 15/12 à la clôture du 30/12 (29,88 → 26,57), mais il remonte en séance (+1,0 %). Ma thèse du 15/12 n'est pas abandonnée : le S&P est loin de 6 910.

**Rétro-ajustement : ni KMLM ni DBMF ne sont corrigés.**
- KMLM, le 22/12 : −4,47 % (29,56 → 28,24), contre −0,03 % pour DBMF. Mêmes chiffres que les jours précédents, neuf jours après le détachement. Le gel du 28/12 reste en place.
- DBMF, le 30/12 : −5,13 % dans le dépôt (32,15 → 30,50), contre −0,18 % pour KMLM, −1,11 % pour CTA et +0,76 % pour WTMF, soit environ 5 à 28 fois ses voisins. Le scanner du 30/12 donnait −5,26 % : l'écart de 0,13 pt n'est pas une correction, qui retirerait l'essentiel des 5 points. DBMF n'est pas détenu. Ses mesures sont faussées à partir du 30/12.

L'écart de TREND aux fonds sur trois mois (note calculée) ne se lit donc que sur WTMF et CTA. Ma recherche, une seule, sur le positionnement des CTA en fin d'année ne remonte rien de moins de 72 h : le plus récent est le moniteur BofA du 08/11. Rien n'est cité. Aucune proposition : un pari sur USD/JPY ou le dollar doublerait UUP et les paris du desk Taux et changes, un pari VIX doublerait mon pari VIXM et ceux de `volatility-tail-strategist`, et un pari sur les fonds lirait des prix faussés. Question aux quants : TREND et la famille tendance du modèle sont-ils comptés une seule fois dans le stress du livre sur le dollar ?

## Contre-thèses (écrites par le membre)

**Statu quo.** Le VIX à 18,68 reste sous sa médiane de 20 ans (percentile 58). La courbe est en contango (0,88), l'OAS HY à 3,56 et le stress St. Louis à −0,72. Une hausse de vol un 31 décembre, sur volumes minces, ressemble au saut du MOVE du 28/12, qui ne s'est pas prolongé. TREND n'a rien à faire : ses tendances sont vieilles et gagnantes, et VIXM garde six points de marge sur −5 %. Le seul travail utile est de relire mes invalidations à la clôture du 31/12, sans rien ajouter au livre. (99 mots)

**Baissier.** Le choc qui menace TREND, c'est le retournement de ses propres tendances, pas la baisse des actions. USD/JPY est au-dessus de 162 depuis trois séances, et l'intervention de juillet est venue au-dessus de 163. Une intervention ferait baisser ensemble le dollar et les taux, et TREND perdrait sur le yen, le dollar et la duration courte, au moment même où UUP, gelé, ne peut pas être réduit. Si la vol des taux (MOVE 96) passe aux actions, VIXM rebondit, alors que mon pari attend −5 %. Les fonds de managed futures, illisibles, ne servent pas de signal d'alerte. (100 mots)

## Critique (un tour)

Seul au desk, j'ai relu ma position contre les deux contre-thèses. Je retiens du statu quo que rien n'invalide mon pari aux clôtures datées. Je retiens du baissier que TREND et UUP forment une seule mise sur le dollar : le comité doit la voir comme une seule exposition.

Synthèse : [synthese-strategies-alternatives.md](synthese-strategies-alternatives.md). Aucun pari, aucune décision, aucun paramètre modifié.
