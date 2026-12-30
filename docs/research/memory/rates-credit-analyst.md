# Mémoire — Responsable taux et crédit (`rates-credit-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 : portage court (SHY) soutenu par un taux réel 10 ans au percentile 99 ; abandon si DGS2 > 5,05 %.
- 15/12/2026 : relative long LQD / short HYG proposée au comité (p=0,48, naïve 0,42) ; abandon si OAS HY < 3,50 ou HYG/LQD > 0,745.
- 16/12/2026 (rôle imposé : statu quo) : OAS HY (BAMLH0A0HYM2) sous 4,20 au 15/01 (p=0,60, proposé au comité) ; élargissement local sans stress large (Baa − 10 ans et GZ bas sur 20 ans) ; abandon si HY − IG > 3,00 ou stress St. Louis > 0.

## Erreurs passées et leçons

- 15/12/2026 : risque de lire les OAS ICE BofA (depuis 2023) comme des extrêmes historiques. Leçon : toujours croiser avec Baa − 10 ans et GZ sur 20 ans avant de parler de « spreads extrêmes ».
- 16/12/2026 : proposé « OAS HY < 4,20 » sans voir qu'il couvre en partie ma paire long LQD / short HYG du 15/12 (relevé par fx-strategist). Leçon : relire mes thèses ouvertes avant de proposer, et dire au comité si deux paris se compensent.
- 16/12/2026 : statu quo appuyé sur des mesures mensuelles (GZ, EBP au 01/11) face à un OAS quotidien. Leçon : dater chaque mesure dans l'argument et ne pas opposer un mensuel à un quotidien sans le dire.
- 17/12/2026 : le pari « OAS HY < 4,20 » (p=0,60, naïve 0,86) était étiqueté statu quo alors que sa probabilité, sous la naïve, en fait un pari baissier sur le crédit. Leçon : comparer p à la naïve avant de nommer le sens d'un pari.
- 17/12/2026 : alertes VTIP z −6,6 / BNDX z −6,3 / EDV z −2,5 ; la section qualité du dossier (« rien à signaler ») ne tranchait pas. Leçon : croiser d'abord les z d'ETF avec les séries macro du fichier d'alertes (aucune en alerte ce jour-là) et ne construire aucune thèse avant d'avoir vérifié la date ex-dividende.
- 17/12/2026 : trois paris ouverts sur un même facteur (crédit qui s'élargit + front court). Leçon : aucun nouveau pari sur ce facteur tant que l'un d'eux n'est pas noté ou invalidé ; HY − IG à 2,86 (16/12), à 14 pb de l'invalidation.
- 18/12/2026 : OAS HY −18 pb (3,71) et IG −4 pb (0,99) au 17/12, réels ; HY − IG revenu à 2,72 (28 pb de l'invalidation). Alertes FLOT/IGOV/SHY/STIP/BIL réglées en une ligne par les jumeaux (IGOV −3,46 % contre BWX −0,17 %, STIP −0,37 % contre VTIP +0,14 %) : détachement iShares. Leçon : les jumeaux d'abord, puis seulement les séries macro ; et vérifier si mon pari SHY est noté sur le cours (détachement = perte mécanique). Aucun nouveau pari (règle du 17/12 tenue).
- 18/12/2026 : le pari LQD négatif est le plus près de son invalidation (10 ans 4,90 % au 16/12 contre 4,70 %), options Bloomberg sur ce niveau. Leçon : surveiller l'invalidation par les taux, pas seulement par le crédit.
- 22/12/2026 (rôle imposé : statu quo) : le risque d'invalidation du pari LQD s'est déplacé. Le 10 ans (4,98 au 18/12) s'est éloigné de 4,70, mais l'OAS IG (0,96 au 21/12) n'est plus qu'à 6 pb de 0,90. Leçon : suivre chaque jour les deux seuils d'une invalidation double. La paire LQD/HYG (non inscrite) est à 7 pb de son abandon (OAS HY 3,50).
- 22/12/2026 : relevé par high-yield-credit-analyst. Mon pari « OAS HY < 4,20 » à 0,60 est baissier par rapport à la naïve, mais comme sa probabilité dépasse 0,5 dans le sens « reste sous », il entre dans les poids comme une vue favorable au crédit. Leçon : formuler un pari dans le sens de son intention, avec une probabilité supérieure à 0,5, sinon les poids le lisent à l'envers. Question posée au comité ; pari non modifié.
- 22/12/2026 : alertes BIL z −7,3, JNK −2,8 et SRLN −2,8 réglées par les jumeaux (BIL −0,34 % contre FLOT −0,00 % et SHY +0,06 %, JNK −0,77 % contre HYG −0,15 %, SRLN −0,56 % contre BKLN −0,02 %) : détachement State Street. Aucune proposition ; règle du 17/12 tenue.
- 23/12/2026 (rôle imposé : statu quo) : décision IEF du 15/12 à 3 pb de son invalidation (10 ans 5,02 % à la clôture du 21/12, dernière disponible, contre 5,05 %), avant le PCE du 23/12. Relevé par high-yield-credit-analyst : mon pari « LQD négatif » à 0,43 est sous 0,5 dans son propre sens, il entre donc dans les poids comme une vue LQD positive. Leçon : le défaut de sens touche deux de mes trois paris (OAS HY et LQD) ; question étendue au comité. Aucune proposition ; règle du 17/12 tenue.
- 23/12/2026 : alertes UUP z −5,3 / UDN z −6,2 réglées en une ligne : UUP −2,62 % le 21/12 contre DXY −0,1 % le même jour (+0,1 % au 23/12 dans le bulletin), UDN −3,64 % au lieu de monter. Détachement Invesco. Leçon : quand deux fonds opposés du même émetteur baissent ensemble, c'est une distribution.
- 28/12/2026 (rôle imposé : statu quo, après la panne du 23 au 28/12) : décision IEF du 15/12 ouverte, non invalidée, mais la dernière clôture du 10 ans dans le dépôt reste 5,02 % au 22/12 (DGS10 et DGS2 sans 23-24/12) ; IEF −1,28 % au cours depuis le 15/12. LQD −0,75 % (du côté de l'énoncé), OAS IG 0,96 au 24/12 à 6 pb de 0,90. SHY −0,15 % contre +0,25 % visé, DGS2 4,85 à 20 pb de 5,05. Relevé par em-debt-analyst : « rien à faire » ne doit pas cacher que deux paris sont du mauvais côté au cours. Leçon : « données à jour » ne veut pas dire séries FRED à jour ; dater chaque clôture d'invalidation et dire au comité qu'un seuil a pu être touché hors du dépôt. CEW z −6,0 réglé par EMLC (−3,42 % contre −0,56 %) : distribution WisdomTree. Aucune proposition.
- 29/12/2026 (rôle imposé : statu quo) : décision IEF à 1 pb de son invalidation (DGS10 5,04 % au 24/12, dernière clôture datée ; FRED sans 28-29/12) alors que les news de 24 h décrivent une baisse des Treasuries. SHY −0,14 % au cours depuis le 15/12 (81,23 → 81,12), DGS2 4,85 à 20 pb de 5,05 ; OAS IG 0,96 au 28/12, à 6 pb de 0,90 ; OAS HY 3,52, HY − IG 2,56. Relevé par fx-strategist : SHY et la décision IEF forment une seule vue sur la duration, et tous deux sont du mauvais côté au cours. Leçon : « non invalidé » sur une clôture de cinq jours veut dire « non mesuré » ; le dire au comité. Contrôle UUP : pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %). Aucune proposition.
- 30/12/2026 (rôle imposé : statu quo) : décision IEF non touchée au 28/12 (DGS10 5,04 %, dernière clôture datée, comme au 24/12), à 1 pb ; 29/12 non mesuré alors qu'IEF clôture à 90,51 (−0,23 %) ; IEF −1,40 % depuis le 15/12. UUP toujours pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %). USD/JPY clôture à 162,58 le 29/12 (pari fx-strategist du mauvais côté sur clôture datée). OAS HY 3,51 au 29/12 : ma paire LQD/HYG du 15/12 est à 1 pb de son abandon (3,50). Stress St. Louis −0,72 au 25/12. Relevé par high-yield-credit-analyst : trois expositions du mauvais côté (SHY, USD/JPY, IEF) derrière « rien à faire ». Leçon : quand une clôture manque, lire le cours de clôture de l'ETF du même jour comme indice de sens et le dire, sans en tirer de verdict. Aucune proposition.

## Sources fiables et pièges

- Piège : sources web de plus de 72 h ou non datées (CME FedWatch de seconde main) ; ne pas les utiliser comme chiffre d'appui.
- Piège : calendrier macro du 15/12 affichant un communiqué du FOMC chaque jour (anomalie à signaler).
- 16/12/2026 : aucune source web taux ou crédit de moins de 72 h trouvée en deux recherches ; les news Bloomberg du dossier (24 h) ont servi d'appui.
- Piège : dans le dossier, taux Treasury datés de deux jours avant le DXY, et adjudications arrêtées au 22/10 (périmées).
- 17/12/2026 : calendrier Vanguard DIVDAT_2026 (dates ex-dividende de décembre non rattachées aux fonds) et calendrier tiers dividendvision (BNDX ex-dividende au 01/12, page de novembre) : ni l'un ni l'autre ne suffit pour dater un détachement ; vérifier la page du fonds chez Vanguard.
- 17/12/2026 : Journal Arta (15/12) utile pour le 10 ans en séance (4,852 % après 4,899 %), fiabilité moyenne (reprend Tradeweb).
- 18/12/2026 : Bloomberg Government (16/12, https://news.bgov.com/banking-law/bond-traders-bet-big-on-december-rally-slashing-10-year-yields) : flux d'options visant un 10 ans sous 4,7 % ; seule source de moins de 72 h trouvée. Résultats Kalshi/Newsquawk utiles pour les niveaux mais de seconde main.
- 22/12/2026 : en deux recherches, rien de moins de 72 h (10 ans AP au 18/12, résultats de 2025 mélangés). Le calendrier SPDR (https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf, non daté) montre un ex-dividende au 22/12/2026 pour certains fonds SPDR, sans citer BIL, JNK ni SRLN dans l'extrait : compatible, pas une preuve. SHV et SGOV sont absents de scan_universe.csv ; jumeau de BIL : FLOT, puis SHY.
- Piège (22/12/2026) : dans la section 4 bis du dossier, la ligne HY − IG est datée du 01/12 alors que sa valeur (2,61) correspond à l'OAS du 21/12.
- 23/12/2026 : Briefs (21/12, https://www.briefs.co/news/10-year-treasury-yield-retakes-5-ahead-of-wednesday-s-pce-re/) donne le 10 ans à 5,016 % le 21/12, de seconde main, cohérent avec le dépôt. Piège : le DXY du bulletin est daté du 23/12 et les taux du 21/12 ; pour comparer à un d1 d'ETF du 21/12, prendre la série DXY du dépôt au même jour.
- 28/12/2026 : en deux recherches, rien de moins de 72 h. Kalkine (https://kalkine.com.au/news/economic-news/why-has-the-10-year-us-yield-held-at-502-after-an-encouraging-20-year-auction) confirme 5,02 % le 22/12, plus de 72 h. Piège : résumé Newsquawk non daté (https://www.newsquawk.com/headlines/treasury-wrap-t-note-futures-h7-settle-7-ticks-lower-at-105-31) sur un « lundi » : non retenu.
- 29/12/2026 : en deux recherches, rien de moins de 72 h. Kalkine (24/12, https://kalkine.com/news/general-news/is-the-10-year-treasury-yield-stuck-near-503-after-a-quiet-christmas-eve) et l'aperçu de l'adjudication 2 ans du 28/12 (https://kalkine.com/news/general-news/what-does-a-usd-69-billion-2-year-treasury-auction-say-about-rate-demand) sont de seconde main et ne donnent aucun résultat. Piège : les adjudications du dossier restent arrêtées au 22/10.
- 30/12/2026 : une recherche (« 10-year Treasury yield December 29 2026 ») : rien de moins de 72 h (pages Kalshi des 21-22/12, articles de 2025) ; non cité.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

3 en cours, 0 notés.

- 2026-12-15 → 2027-01-15 · p=0.58 · **en cours** · SHY gagne plus de 0,25 % d'ici le 15/01. Invalidation : DGS2 au-dessus de 5,05 %.
- 2026-12-16 → 2027-01-15 · p=0.60 · **en cours** · L'OAS haut rendement (BAMLH0A0HYM2) finit sous 4,20 le 15/01 (soit 40 % de risque d'élargissement au-delà, contre 15 % pour la naïve). Invalidation : HY − IG au-dessus de 3,00, ou stress St. Louis au-dessus de 0.
- 2026-12-15 → 2027-01-22 · p=0.43 · **en cours** · LQD finit négatif (rendement total) au 22/01 (probabilité finale après débat). Invalidation : OAS IG sous 0,90 ou 10 ans sous 4,70 %.

<!-- auto:end -->
