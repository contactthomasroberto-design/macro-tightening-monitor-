# PV — Desk « Secteurs » — 28/12/2026 (fonds modèle, portefeuille sur papier, aucune recommandation d'investissement)

*Présents : `energy-commodities-analyst` (convoqué pour l'alerte UNG z −3,4 ; le plus ancien, rédige la synthèse ; rôle imposé : statu quo) et `semis-tech-analyst` (pari NVDA à échéance le 31/12 ; rôle imposé : scénario baissier). Entrée unique : dossier-secteurs.md du 28/12. Autres fichiers ouverts, chacun pour un point précis : docs/dashboard/scan_universe.csv (colonne d1 du 28/12, verdict UNG) et docs/dashboard/bets_live.csv (le pari NVDA a-t-il une invalidation écrite ?). Les tableaux ne sont pas recopiés : voir le dossier, sections « Scanner », « Paris en cours » et « Extraits du bulletin ».*

## 0. Point préalable : UNG, vrai mouvement du gaz ou artefact ?

Règle du 23/12 : avant de lire une alerte sur un ETF, le comparer à un jumeau d'un autre émetteur ou au sous-jacent. Constat : **scan_universe.csv ne contient ni série Henry Hub ni autre ETF gaz** (pas de BOIL, UNL ni FCG). La comparaison directe est donc impossible dans le dépôt. Ce que le fichier permet de vérifier, colonne d1 du 28/12 :

- UNG −11,55 %, contre USO −0,64 %, BNO +0,26 %, GSG −0,87 %, DBC −0,95 %, XLE +0,28 %. La baisse est propre au gaz : ce n'est pas un choc sur tout le complexe énergie ni un artefact d'émetteur. UNG est un fonds USCF, pas un fonds Invesco DB, donc il n'est pas concerné par la distribution du 21/12.
- Sur la semaine, UNG fait −11,9 % : presque tout le mouvement tient dans la séance du jour.
- Distribution : UNG est un fonds de contrats à terme qui ne verse pas de distribution annuelle comparable à celle d'Invesco DB ; aucune trace d'un détachement n'apparaît dans le dossier. Roulement : UNG roule ses contrats avant l'expiration du mois de livraison. Un roulement ne crée pas de saut de valeur liquidative sur une séance : il coûte un peu chaque jour en contango.
- Source externe datée : ENM News du 28/12 rapporte une forte baisse des contrats à terme sur le gaz après un glissement des modèles météo vers plus de douceur pendant le week-end de fêtes, sans donner de chiffre (https://enmnews.com/2026/12/28/warmer-forecasts-slam-natural-gas-prices). Les autres titres trouvés (« −11 % », « −8 % », « −6 % ») ne sont pas datés dans la page de résultats : non cités.

**Verdict : vrai mouvement du gaz, causé par la météo**, pas un roulement ni une distribution. Réserve : faute de série Henry Hub dans le magasin, la preuve repose sur une source de presse et sur l'absence de mouvement des autres ETF énergie.

Point annexe pour data-quality-engineer : le bulletin donne le Brent à −3,6 % sur un jour au 28/12, alors que BNO fait +0,26 % et USO −0,64 % au d1 du même jour. Probable décalage de date entre les deux sources ; non tranché ici.

## 1. Positions

### `energy-commodities-analyst` (statu quo)

L'alerte UNG est réelle mais ne demande rien au desk. Elle n'est pas un artefact (section 0) : le gaz est le seul segment à chuter, d'environ 11,6 % en une séance, alors que les ETF pétrole et les paniers larges bougent de moins d'un point. La cause rapportée est la météo : ENM News (28/12, lien en section 0) décrit des prévisions plus douces pendant le week-end. Le fond va dans le même sens. Le stock de gaz est à 3 655 milliards de pieds cubes au 18/12, 6,3 % au-dessus de la moyenne cinq ans (EIA, bulletin) : l'offre ne manque pas.

Pourquoi ne rien faire. Premièrement, UNG est hors univers : le modèle n'a aucun poids sur le gaz, donc aucun risque du livre n'est touché directement. Deuxièmement, le gaz est la position spéculative la plus vendue du tableau CFTC : −14,2 % de l'intérêt ouvert, percentile 5 sur trois ans au 21/12. Ma thèse du 18/12 sur les shorts encombrés tient (WTI percentile 9, argent 4). Après une baisse de cette taille, le risque est des deux côtés : un retour du froid suffirait à provoquer un rachat. Un pari baissier sur le gaz arriverait après le mouvement, à contre-courant d'un positionnement déjà extrême. Un pari haussier serait un pari sur la météo sans source. Aucun des deux ne dépasse 0,5 de façon défendable. Troisièmement, la série UNG n'est pas une cible notée de l'univers ; et un pari énergie passant par BNO ou XLE doublerait le pari BNO d'oil-gas-analyst ou la position XLE du modèle (+5,6 pts).

Mes deux recherches web : la première (Henry Hub au 28/12) n'a renvoyé que des pages Kalshi des 22-23/12, à plus de 72 h, non citées. La seconde a donné ENM News du 28/12. Statu quo : aucune proposition. Abandon du statu quo si le gaz CFTC remonte au-dessus du percentile 20 alors que UNG continue de baisser : ce serait alors un mouvement de fond et non un rachat de shorts manqué.

### `semis-tech-analyst` (scénario baissier)

Le scénario baissier sur les semi-conducteurs se renforce, mais il est déjà porté. Les News du desk (24 h) sont unanimes : Reuters rapporte trois fois que Wall Street recule sur le projet de loi sur les puces destinées à la Chine et sur les frappes à Cuba, avec les fabricants de puces en baisse ; Bloomberg décrit le même choc sur les actions émergentes. Côté Nvidia, CNBC (27/12, 23 h 04 heure de New York) rapporte que Singapour inculpe Megaspeed, ancien client de Nvidia, pour 162 M$ de produits criminels présumés (https://www.cnbc.com/2026/12/28/singapore-megaspeed-charges-nvidia-servers.html). L'article ne donne aucun mouvement de cours. Il ajoute un risque de conformité à l'export à un titre déjà pénalisé par le projet de loi.

Mon pari NVDA (au-dessus du cours du 17/11 au 31/12, p 0,55) est à −7,22 % (fiche). Il faut environ +7,8 % en trois séances pour le gagner : je le tiens pour perdu à une probabilité de l'ordre de 0,08 (fiche complétée). Le modèle va déjà dans mon sens sur Nvidia (−1,7 pt, trend 73 %) : ajouter un pari baissier NVDA doublerait une exposition déjà portée. Sur MU, mon pari baissier au 22/01 est ouvert : je ne le double pas.

Ce qui reste exposé, c'est le long mémoire du modèle : MU +2,2 pts, SAMSUNG +1,7, HYNIX +1,5, soutenus par trend. Le scénario baissier est que le projet de loi frappe toute la chaîne. Mais HYNIX et SAMSUNG n'ont pas de clôture depuis le 24/12 (qualité des données) : un pari serait invérifiable en séance. XLK (+6,8 % sur un mois) est hors univers. Je n'ai donc pas de pari recevable à plus de 0,5 dans le sens de ma vue. Ma seconde recherche web (Megaspeed) n'a rien ajouté de daté de moins de 72 h : les articles sur la chute de Nvidia du 22/12 ont plus de 72 h et ne sont pas cités. Aucune proposition ; désaccord de lecture consigné sur le long mémoire.

## 2. Critique croisée

**energy-commodities-analyst sur la position baissière.** Le scénario baissier ne s'appuie que sur des titres d'actualité : aucune clôture de HYNIX ni de SAMSUNG depuis le 24/12, et le dossier ne chiffre pas la baisse de NVDA du jour. XLK gagne encore +6,8 % sur un mois. « La chaîne entière touchée » reste une hypothèse.

**semis-tech-analyst sur le statu quo.** Le verdict UNG repose sur une seule source datée, qui ne chiffre rien, et sur l'absence de Henry Hub dans le magasin. Il faut demander la série. Un percentile CFTC de 5 n'a pas empêché la chute du jour : invoquer le rachat de shorts comme frein, c'est un récit, pas une mesure.

## 3. Sources (moins de 72 h)

- ENM News, 28/12/2026 : https://enmnews.com/2026/12/28/warmer-forecasts-slam-natural-gas-prices
- CNBC, 27/12/2026 (23 h 04, heure de New York) : https://www.cnbc.com/2026/12/28/singapore-megaspeed-charges-nvidia-servers.html
- News du desk et bulletin (EIA, CFTC) : liens dans dossier-secteurs.md.
- Recherches web : deux par membre (plafond atteint).
