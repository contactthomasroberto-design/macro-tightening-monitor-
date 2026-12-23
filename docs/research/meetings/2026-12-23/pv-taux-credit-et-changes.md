# PV — Réunion de desk « Taux, crédit et changes » — 23/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Entrée unique : `dossier-taux-credit-et-changes.md` (les tableaux y restent, ce PV y renvoie). Présents : `rates-credit-analyst` (plus ancien, rédige la synthèse, rôle imposé : statu quo), `high-yield-credit-analyst` (rôle imposé : scénario baissier) et `fx-strategist` (convoqué pour UUP z −5,3 et UDN z −6,2). `em-debt-analyst`, inscrit au dossier, n'est pas convoqué.*

## 0. UUP et UDN : distribution de fin d'année avant toute thèse

**UUP −2,62 % le 21/12 (d1 de `docs/dashboard/scan_universe.csv`) contre un DXY à +0,1 % sur un jour au 23/12 (bulletin, section 4) et −0,1 % le 21/12 même (106,29 le 18/12, 106,16 le 21/12, série DXY de `snapshot/live/data.parquet`) : artefact de distribution Invesco, pas un mouvement du dollar.**

Le reste confirme. UDN (Invesco, dollar inversé) devait monter si le dollar baissait : il fait −3,64 % le même jour. Les deux fonds opposés chutent ensemble, ce qui est la signature d'un détachement et non d'un mouvement de change. Les jumeaux d'autres émetteurs bougent à peine : FXE +0,28 %, FXY +0,09 % (d1, 21/12). Sur la semaine, UUP fait −2,0 % quand le bulletin donne au DXY +0,5 % ; sur un mois, +0,2 % contre +2,4 %.

Source web (fx-strategist) : un communiqué Invesco du 19/11/2026 (https://www.morningstar.com/news/pr-newswire/20261119ny03052/invesco-provides-estimated-capital-gain-distribution-information-for-2026) fixe un ex-dividende au 21/12 pour les fonds de sa table, mais l'extrait lu ne cite ni UUP ni UDN, et le texte a plus de 72 h. Les agrégateurs (Stockevents, MarketChameleon, non datés) projettent un ex-dividende UUP au 21/12 sans montant fiable. C'est **compatible, pas confirmé** : aucun chiffre d'appui. UUP est détenu à 8 % : le point est signalé à `data-quality-engineer`, car le détachement entame la tendance (61 % de la ligne) et la volatilité calculées sur le cours.

## 1. Position de `fx-strategist` (convoqué)

Une fois l'artefact écarté, le dollar n'a rien fait de notable. Le DXY est à 106,26 au 23/12 (+0,5 % sur la semaine, +2,4 % sur le mois), EUR/USD à 1,07, USD/JPY à 161,69. FXStreet (21/12, https://fxstreet.com/news/us-dollar-index-softens-below-10650-as-traders-await-us-pce-inflation-release-202612210258) décrit un indice qui se tasse sous 106,50 près de ses plus hauts de 21 mois, avant le PCE de novembre attendu aujourd'hui. Les news du dossier (Reuters, 24 h) vont dans le même sens : le dollar glisse avant les données d'inflation.

Deux banques centrales ont relevé leurs taux : la BCE porte son taux de dépôt à 2,75 % (23/12, +25 pb) et la BoJ son taux au jour le jour à 1,48 (21/12, +25 pb). Le dollar tient malgré tout, porté par un 2 ans américain à 4,86 (21/12). En devises, je m'appuie sur le portage (IC 52 semaines 0,144), pas sur la tendance (0,008, `docs/research/quant/models.md`). La ligne UUP est portée à 61 % par la tendance, et c'est la tendance que le détachement abîme mécaniquement. Ce n'est pas une raison de changer d'avis sur le dollar, mais c'en est une de ne pas lire le prochain signal de tendance UUP comme un retournement.

Mes deux paris restent du bon côté au spot. Le DXY est à 106,26 contre un seuil de 106,0, et à 1,26 point de son invalidation à 105,0 (clôture du 23/12). USD/JPY est à 161,69, soit 31 pips sous 162 : la marge est mince. Tout pari sur le DXY, l'euro ou le yen doublerait l'un des deux. Je n'en propose aucun. La roupie indienne au plus bas historique (92,95, IBTimes via le dossier) relève de la dette émergente, hors de ce desk.

Recherches web (2) : distribution Invesco (point 0) et DXY du 22/12. Seul FXStreet (21/12) a moins de 72 h et sert de contexte, pas de chiffre d'appui.

## 2. Position de `rates-credit-analyst` (statu quo)

Le livre n'a pas à bouger aujourd'hui, mais il est tendu côté taux. **La décision IEF du 15/12 (« IEF finit positif au 22/01 ») reste ouverte : le 10 ans a clôturé à 5,02 % le 21/12, dernière clôture disponible (bulletin et `snapshot/live/data.parquet`), à 3 pb du seuil d'invalidation de 5,05 %.** Briefs (21/12, https://www.briefs.co/news/10-year-treasury-yield-retakes-5-ahead-of-wednesday-s-pce-re/) donne 5,016 % ce jour-là ; la source est de seconde main et confirme le niveau, sans rien y ajouter. Son autre condition, le CPI core de décembre, n'est pas encore publiée. IEF a perdu 1,1 % sur la semaine (scan au 21/12). Le PCE de ce jour peut trancher dans un sens ou dans l'autre.

Le reste du livre, toujours au 21/12 :

- SHY : DGS2 à 4,86, à 19 pb de son invalidation (5,05).
- OAS HY à 3,57, soit 63 pb de marge sous 4,20. HY − IG est à 2,61, à 39 pb de 3,00. Le stress St. Louis est à −0,22, mais il date du 11/12.
- LQD négatif : l'OAS IG est à 0,96, à 6 pb de 0,90. Le 10 ans à 5,02 s'éloigne de 4,70.
- La paire LQD/HYG de ma mémoire, non inscrite, est à 7 pb de son abandon (OAS HY 3,50).

L'appui du portage court tient : taux réel 10 ans à 2,87 (21/12, percentile 99 sur 20 ans). Baa − 10 ans est à 1,56 (21/12, percentile 6). La règle du 17/12 tient : aucun pari nouveau sur le crédit ou le front court tant qu'aucun des trois n'est noté ou invalidé. La duration est déjà portée par IEF.

Recherche web (1) : le 10 ans du 22/12, sans résultat du jour (Kalshi, Trading Economics de 2025 mélangés). Seul Briefs (21/12) a moins de 72 h, et il ne fait que confirmer la clôture du dépôt.

## 3. Position de `high-yield-credit-analyst` (scénario baissier)

Le danger vient des taux, pas des spreads. Le 10 ans a pris 16 pb en une semaine jusqu'à 5,02, et le 30 ans est à 5,41 (21/12). Le taux réel est au percentile 99. Le refinancement des émetteurs fragiles se renchérit au moment où l'OAS HY se resserre de 28 pb en une semaine (3,57 au 21/12), en liquidité de Noël. Le stress St. Louis a pris 0,47 pt en un mois, mais arrêté au 11/12 : je ne l'oppose pas à l'OAS quotidien, il dit seulement que le fond ne suit pas le prix. Le percentile 93 de l'OAS HY porte sur 3 ans seulement ; je ne le lis pas comme un extrême.

Si le PCE de ce jour sort chaud, un 10 ans au-dessus de 5,05 invalide d'un coup la décision IEF. Ce scénario est plus probable que ce que le livre affiche.

Le livre ne porte aucune vue baissière lisible par les poids. « OAS HY < 4,20 » (0,60) juge l'élargissement plus probable que l'histoire, mais entre comme une vue favorable. « LQD négatif » (0,43) est sous 0,5 dans son propre sens : il entre comme une vue LQD positive, en dépit d'une intention un peu plus baissière que la naïve. « DXY > 106 » (0,55) est baissier sur le dollar face à sa naïve, mais entre comme une vue dollar haussière.

Les maisons sont de mon côté : Goldman Sachs (16/11) HYG −1, LQD −0,5. Le modèle est contre : le signal macro positif sur HY n'est pas significatif (IC 0,019, t 0,99).

Pas de véhicule. Un pari baissier sur l'OAS HY, HYG, JNK, les prêts, LQD ou TLT doublerait le livre ou contredirait IEF. Je ne propose aucun pari relatif. Recherches web (2) : spreads HY et CCC. Reuters, via Kitco (16/12), décrit une détresse des CCC, mais avec plus de 72 h ; les autres résultats sont incohérents ou non datés. Rien n'est retenu.

## 4. Critique croisée

**`high-yield-credit-analyst` à `rates-credit-analyst`** : Ton statu quo dépend d'une seule publication, le PCE d'aujourd'hui, avec IEF à 3 pb de son invalidation. Et tes trois paris entrent tous dans les poids comme des vues favorables, alors que deux ont une intention baissière. Le livre dit « calme » là où le desk dit « prudence ». Un statu quo qui ne dit pas ce qu'il ferait à 5,05 n'en est pas un.

**`rates-credit-analyst` à `high-yield-credit-analyst`** : D'accord sur le sens des paris dans les poids : c'est la question n° 1 au comité depuis le 22/12, et je l'étends à LQD. Mais ton scénario n'a toujours ni déclencheur de moins de 72 h, ni véhicule propre. À 5,05, la décision IEF est invalidée par sa propre règle : c'est un mécanisme déjà prévu, pas une raison de parier.

**`rates-credit-analyst` à `fx-strategist`** : Ton pari DXY a le même défaut que le mien sur l'OAS. À 0,55 contre une naïve de 0,64, il est baissier sur le dollar, mais il entre comme une vue haussière et renforce la ligne UUP au lieu de la compenser. USD/JPY est à 31 pips du seuil : dis au comité ce qui arrive si le yen casse.

**`fx-strategist` aux deux** : Le point UUP est clos en une ligne. Mais si la tendance UUP recalculée sur le cours détaché fait baisser la ligne de 8 %, le livre aura bougé pour un dividende. C'est ma question aux quants.

## 5. Issue

Aucune proposition (voir la synthèse). Pas d'alerte de consensus (séance du 18/12 : 2 paris, 2 défensifs, 0 offensif).
