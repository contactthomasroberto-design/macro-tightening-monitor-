# PV — Réunion de desk « Taux, crédit et changes » — 22/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Entrée unique : `dossier-taux-credit-et-changes.md` (les tableaux y restent, ce PV y renvoie). Présents : `rates-credit-analyst` (plus ancien, rédige la synthèse, rôle imposé : statu quo) et `high-yield-credit-analyst` (rôle imposé : scénario baissier).*

## 0. Alertes d'ETF : les jumeaux d'abord (leçon du 17/12)

Comparaison sur la colonne d1 de `docs/dashboard/scan_universe.csv` (22/12) :

- **BIL** (State Street, z −7,3) : −0,34 % contre FLOT −0,00 % et SHY +0,06 % (SHV et SGOV ne sont pas dans le fichier ; FLOT est le voisin le plus proche). Sur un mois, BIL fait −0,03 % alors que son portage annuel est d'environ 3,3 % (12 mois +3,31 %) : à peu près un mois de coupon a disparu en une séance. **Le point du jour de BIL est un artefact (détachement de distribution), pas un mouvement de marché.**
- **JNK** (State Street, z −2,8) : −0,77 % contre HYG (iShares) −0,15 %, soit environ 5 fois plus : détachement.
- **SRLN** (State Street, z −2,8) : −0,56 % contre BKLN (Invesco) −0,02 %, soit plus de 20 fois plus : détachement.

Les trois alertes viennent du même émetteur le même jour, comme les alertes iShares du 18/12. Le calendrier officiel SPDR (non daté, document annuel, https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf) montre une date ex-dividende au 22/12/2026 pour d'autres fonds SPDR obligataires. Il ne cite pas ces trois tickers dans l'extrait lu : c'est **compatible, pas confirmé**. Il ne sert pas de chiffre d'appui. Aucune thèse ne se construit sur ces trois cotes. BIL est détenu (0,03 % du livre) : le point est signalé à `data-quality-engineer` pour qu'il ne pollue ni la tendance ni la volatilité de la ligne. KMLM relève du desk alternatives.

## 1. Position de `rates-credit-analyst` (statu quo)

Le dossier ne montre aucune raison de changer le livre. Le crédit se resserre au lieu de casser. OAS HY à 3,57 au 21/12 (−8 pb sur un jour, −28 pb sur la semaine), OAS IG à 0,96, donc HY − IG à 2,61 calculé sur les deux valeurs du 21/12. La ligne HY − IG de la section 4 bis est datée du 01/12, mais sa valeur est identique : un libellé de date à corriger. Les mesures larges sur 20 ans restent basses : Baa − 10 ans à 1,57 (18/12, percentile 7). Le stress St. Louis est à −0,22, mais il date du 11/12 (hebdomadaire) et je ne l'oppose pas à un OAS quotidien. VIX 17,89 et MOVE 86,86 (22/12) ont baissé sur la semaine.

Mon livre : trois paris ouverts, tous sur le même facteur crédit et front court. La règle que je me suis fixée le 17/12 tient : aucun nouveau pari sur ce facteur tant qu'aucun d'eux n'est noté ou invalidé. Le pari « OAS HY sous 4,20 » garde 63 pb de marge et son invalidation (HY − IG > 3,00) 39 pb. Le pari SHY est à 24 pb de son invalidation (DGS2 à 4,81 contre 5,05, taux du 18/12 : deux séances de retard sur le DXY du 22/12, piège connu). **Le point chaud est le pari LQD négatif : son invalidation « OAS IG sous 0,90 » n'est plus qu'à 6 pb**, alors que le 10 ans (4,98 au 18/12) s'est éloigné de 4,70. La duration est portée par la décision IEF du 15/12 et je n'y ajoute rien. Le taux réel 10 ans à 2,84 (percentile 99, 18/12) reste l'appui du portage court.

Recherches web (2) : aucun taux ni aucun spread de moins de 72 h. Le 10 ans AP du 18/12 a quatre jours, et le calendrier SPDR cité au point 0 n'est pas daté. Aucun chiffre web n'est retenu. Seules les news du dossier (24 h) servent : données d'inflation attendues (Reuters), « 5 % Treasury yields » qui pèsent sur les petites capitalisations (IBTimes).

## 2. Position de `high-yield-credit-analyst` (scénario baissier)

La meilleure lecture baissière tient au calendrier. Un resserrement de 28 pb en une semaine, de 3,71 (17/12) à 3,57 (21/12), arrive en fin d'année, dans une liquidité mince et une semaine de Noël. C'est un mouvement de faible volume, pas une revalorisation des fondamentaux. Trois indices vont dans l'autre sens, mais aucun n'est quotidien. Le stress St. Louis a pris 0,47 pt en un mois, mais il est arrêté au 11/12. L'EBP est à −0,07, avec une probabilité de récession de 17 %, et date du 01/11 (mensuel). Je ne les oppose pas à l'OAS du 21/12 : ils disent seulement que la tendance de fond n'est pas au resserrement. Le taux réel au percentile 99 et des 30 ans à 5,37 renchérissent le refinancement des émetteurs les plus fragiles. Le percentile 93 de l'OAS HY ne porte que sur 3 ans, et je ne le lis pas comme un extrême.

Les maisons sont de mon côté : Goldman Sachs (16/11) HYG −1 et LQD −0,5. Le modèle est contre : HY positif (macro +0,6, carry +0,4). Mais l'IC macro sur le crédit est de 0,019 sur toute l'histoire (t 0,99), et de 0,136 sur 52 semaines (t 1,6, non significatif) dans `docs/research/quant/models.md`.

Pas de véhicule pour autant. Tout pari baissier sur l'OAS HY, HYG, JNK ou les prêts doublerait le pari OAS de `rates-credit-analyst`. Ce pari (p 0,60) est déjà sous sa fréquence historique, donc déjà baissier dans son intention. JNK et SRLN ne montrent aucun stress : c'est un détachement (point 0). Recherches web (2) : CCC, distressed, prêts. Les sources (Serrari 15/12, Goodwin 17/12, Advisor Perspectives 04/12) ont toutes plus de 72 h et aucune n'est retenue.

## 3. Critique croisée

**`high-yield-credit-analyst` à `rates-credit-analyst`** : Ton pari « OAS HY sous 4,20 » à 0,60 est baissier par rapport à l'histoire, mais il est formulé dans le sens haussier avec une probabilité supérieure à 0,5. Dans les poids, il entre donc comme une vue **favorable** au crédit. Le livre ne porte aucune vue baissière correctement orientée. Ensuite, le portage SHY repose à 81 % sur la tendance, alors que l'IC de la tendance obligataire est négatif sur toute l'histoire (−0,030, t −1,8). Enfin, ton pari LQD est à 6 pb de son invalidation par le crédit : un statu quo qui s'invalide de lui-même n'en est plus un.

**`rates-credit-analyst` à `high-yield-credit-analyst`** : Ton scénario n'a aucun déclencheur daté de moins de 72 h. Tes trois appuis sont hebdomadaires ou mensuels, et tes sources sont toutes périmées. Le point sur le sens du pari OAS dans les poids est juste, mais le corriger revient à modifier un pari, ce que ce desk ne fait pas. Ce sera une question pour le comité, pas une proposition. Le point SHY et tendance est noté : la thèse tient sur le taux réel, pas sur la tendance. Elle reste à surveiller.

## 4. Issue

Aucune proposition (voir la synthèse). Pas d'alerte de consensus (séance du 18/12 : 2 paris défensifs, 0 offensif).
