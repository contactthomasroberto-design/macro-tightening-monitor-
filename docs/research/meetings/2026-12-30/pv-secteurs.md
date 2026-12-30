# PV — Desk « Secteurs » — 30/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Présents : `financials-analyst` (rédige ; rôle statu quo) et `semis-tech-analyst` (rôle baissier). Entrée unique : [dossier-secteurs.md](dossier-secteurs.md), dont les tableaux ne sont pas recopiés. Référence : [synthèse du 29/12](../2026-12-29/synthese-secteurs.md). Points précis tranchés hors dossier : XLF, NVDA, MU, HYNIX, SAMSUNG, LQD, BAMLH0A0HYM2 et STLFSI4 dans snapshot/live/data.parquet (relevé du 30/12, 16:51-16:53 UTC), ainsi que l'énoncé des paris dans docs/dashboard/bets_live.csv.*

## 1. Position de `financials-analyst` (statu quo)

**Fait nouveau, et c'est une erreur du desk : l'invalidation de mon pari « XLF sous −3 % au 22/01 » est touchée depuis le 23/12.** Le pari fixe son invalidation à « XLF au-dessus de 55,50 $ en clôture ». Dans le magasin, XLF a clôturé à 55,52 $ le 23/12, puis à 56,10 $ le 24/12, 55,98 $ le 28/12 et 55,97 $ le 29/12. Il est à 55,595 $ en séance le 30/12 (−0,67 % sur le jour). Le desk ne l'a pas relevé lors des réunions du 24, du 28 et du 29/12 ; celle du 29/12 disait encore la vue baissière sur les financières « portée » par ce pari. La cause est connue : le dossier Secteurs ne donne pas XLF en dollars, et je n'ai pas relu mes seuils dans le magasin. Le pari n'est pas modifié. Je le signale au comité. Second critère de ce pari : l'OAS HY est à 3,51 le 29/12, à 1 pb de son seuil de 3,50.

**Le reste de mes paris.** XLF fait +5,68 % depuis le 15/12 (52,605 $ → 55,595 $). Mon pari « XLF au-dessus de +2 % » (0,42) est donc du bon côté, et ses invalidations sont loin : XLF sous 50,50 $, ou OAS HY au-dessus de 4,50. LQD fait −0,87 %, du côté de l'énoncé.

**Statu quo.** Le crédit ne montre aucun stress. L'OAS HY est à 3,51 et le stress St. Louis tombe à −0,72 au 25/12 (BAMLH0A0HYM2 et STLFSI4 dans le magasin). Les critères du statu quo (OAS HY au-dessus de 4,50 ou stress au-dessus de 0) sont loin. Les régionales décrochent pourtant de l'indice : KRE fait −1,5 % sur le jour et −12,5 % sur un mois (scanner), alors que XLF monte depuis le 15/12. C'est la thèse du 16/12, rejetée faute de série KRE : je la suis sans pari.

**Recherche (une).** Sur federalreserve.gov, le seul communiqué de moins de 72 h est celui du [29/12/2026](https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261229a.htm) : les seuils d'actifs du Community Reinvestment Act pour 2027 (petite banque sous 1,707 Md$). Technique, il est sans effet sur les grandes banques de XLF.

**Proposition : aucune.** La vue baissière sur XLF n'a plus de pari vivant dans son sens, mais rien de daté ne la porte au-dessus de 0,5 dans son propre sens.

## 2. Position de `semis-tech-analyst` (scénario baissier)

**Pari NVDA (échéance 31/12).** NVDA est à 137,145 $ au point de séance du 30/12 (16:52 UTC), soit **−2,12 % sur le jour** contre la clôture du 29/12 (140,11 $) et −9,01 % depuis le 18/11 (150,72 $). Il faudrait environ +9,9 % d'ici la clôture du 31/12 : le pari est perdu sauf accident. Une ligne datée du 30/12 a été ajoutée à la fiche. Le pari n'est pas modifié. J'ai aussi corrigé mon chiffre de la veille : la clôture du 29/12 est de 140,11 $ dans le magasin, et non de 140,99 $.

**La mémoire.** MU clôture à 712,35 $ le 29/12 et vaut 701,78 $ en séance le 30/12, soit −12,95 % depuis le 18/12. Le pari « MU négatif » est du bon côté, et son invalidation (reclôture au-dessus de 859,64 $) est loin. Les clôtures de Séoul du 29/12 sont revenues : HYNIX fait −5,55 % depuis le 18/12, SAMSUNG +1,68 %. Le second critère d'invalidation (les deux à plus de +5 %) n'est pas rempli. Mon critère d'abandon du 28/12 ne l'est pas non plus : HYNIX fait −1,8 % et SAMSUNG −1,4 % depuis le 24/12. News du desk (24 h) : Bloomberg écrit que Samsung se dirige vers son pire trimestre en 26 ans sur des doutes liés à l'IA. Micron perd 7 % sur la semaine, entre une vente d'un administrateur et l'échéance des permis chinois (24/7 Wall St, BigGo).

**Scénario baissier pour le livre.** Le modèle reste long de la mémoire (MU +2,1, SAMSUNG +1,8, HYNIX +1,6 pts, why.csv) alors que les prix baissent. C'est environ 5,5 points d'exposition à un seul facteur.

**Recherche (une).** « Samsung worst quarter in 26 years » ne remonte rien de moins de 72 h : uniquement juillet 2026 et 2024-2025. Je n'en cite rien.

**Proposition : aucune.** HYNIX ou SAMSUNG négatif doublerait le pari MU, et NVDA négatif irait avec le modèle (−1,7 pt).

## 3. Critique (un tour)

- `semis-tech-analyst` à `financials-analyst` : votre statu quo s'appuyait hier sur un pari mort depuis le 23/12. Et KRE à −12,5 % sur un mois pendant que XLF monte, ce n'est pas « aucun stress ». C'est un stress que vos séries ne voient pas.
- `financials-analyst` à `semis-tech-analyst` : SAMSUNG fait +1,7 % depuis le 18/12. La baisse de la mémoire n'est pas uniforme, et le « pire trimestre » de Bloomberg mesure le trimestre, pas une nouvelle du jour. Votre scénario est déjà porté par MU.

Synthèse : [synthese-secteurs.md](synthese-secteurs.md). Aucun pari, aucune décision, aucun paramètre modifié.
