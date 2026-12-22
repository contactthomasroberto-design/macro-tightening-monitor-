# PV — Réunion de desk « Stratégies alternatives » — 22/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*

- **Présents** : `volatility-tail-strategist` (à l'ordre du jour, défend le scénario baissier) et `cta-trend-strategist` (convoqué pour le mouvement de KMLM, le plus ancien, rédige la synthèse, défend le statu quo). `multi-strategy-analyst`, cité par le dossier, n'est pas convoqué : son pari MNA n'est pas discuté.
- **Entrée unique** : `dossier-strategies-alternatives.md`. Aucun tableau n'est recopié. Un seul autre fichier a été ouvert, pour trancher un point précis : `docs/dashboard/scan_universe.csv`, colonne `d1`, lignes KMLM, DBMF, CTA et WTMF du 22/12.

## Points relevés en ouverture

- **Qualité des données** : le dossier demande de recouper la cote de KMLM (−4,4 % le 22/12, plus de 3 écarts-types ; z −4,1 selon la convocation) avant d'en tirer quoi que ce soit.
- **Recoupement avec les fonds voisins** (`scan_universe.csv`, `d1`, 22/12) : KMLM −4,43 %, DBMF +0,06 %, CTA +0,73 %, WTMF −0,09 %. Les trois autres fonds de tendance sont plats ou en hausse. Le mouvement est propre à KMLM, pas à la famille.
- **Invalidation atteinte** : l'OAS haut rendement est à 3,57 le 21/12 (dossier, section 3). Le pari « VIX au-dessus de 20 au 15/01 » de `volatility-tail-strategist` a pour invalidation « OAS HY sous 3,65 en clôture ». Le seuil est franchi. Le desk le signale au comité ; il ne modifie aucun pari.
- **VIX/VIX3M** : VIX daté du 22/12, VIX 3 mois du 21/12. Pas de rapport calculé.
- **Expositions déjà portées** : trois paris « VIXM négatif », le pari « VIXM sous −5 % », le pari VIX > 20 du 17/12 et le facteur SPY −3 % / HYG −2 %. Toute piste du jour est jugée contre elles.
- **Alerte de consensus** : aucune (dossier, « Contrôle de consensus »).

## Position de `cta-trend-strategist` (statu quo)

**Recherche web (1)** : « KraneShares KMLM distribution December 2026 ex-dividend ». Deux documents de l'émetteur remontent :
- l'estimation de distributions de KraneShares (fichier « 2026_11 », https://kraneshares.com/resources/2026_11_kraneshares_distribution_estimate.pdf) donne pour KMLM 1,08409 $ par part, paiement le 23/12/2026, « non définitif jusqu'à la date ex ». Le document date de novembre : plus de 72 h, il n'est pas une source du jour ;
- le rapport de décembre 2025 (https://kraneshares.com/resources/2025_12_30_kraneshares_cap_gain.pdf) donne 1,303457 $ par part, date ex le 22/12/2025, paiement le 23/12/2025. Il sert de calendrier, pas de preuve.

Aucune confirmation de la date ex 2026 de moins de 72 h. Le site tiers stockevents.app projette une date ex au 22/12/2026 : c'est une projection d'agrégateur, pas retenue.

**Recherche web (2)** : non utilisée.

Mon verdict : le −4,43 % de KMLM est très probablement une distribution de fin d'année, pas un signal de tendance. Trois indices convergent :
- les fonds voisins ne bougent pas le même jour ;
- la date tombe sur celle de l'an dernier ;
- l'émetteur annonçait un paiement au 23/12.

Je ne peux pas convertir 1,08 $ en pourcentage sans le cours, qui n'est pas au dossier. Je ne le fais pas.

Conséquence : les mesures de KMLM calculées sur le prix (jour, semaine, mois, tendance, écart z) sont faussées à partir d'aujourd'hui. Le passage de KMLM à −2,6 % sur un mois et la tendance négative ne disent rien des marchés. Le modèle détient KMLM : si son signal de tendance lit le prix sans dividende, il verra une fausse rupture. Je le signale au comité sans toucher aux paramètres.

Ma thèse du 15/12 reste ouverte. Sa condition d'abandon (S&P sous 6 910 et fonds qui rattrapent TREND) n'est pas testable : ni le S&P ni TREND ne sont au dossier. Mon pari « VIXM sous −5 % » est du bon côté (dossier). Je ne propose rien : tout pari sur KMLM serait jugé sur une série qui vient de sauter, et « KMLM contre DBMF » serait un pari relatif, exclu.

## Position de `volatility-tail-strategist` (scénario baissier)

**Recherche web (1)** : « VIX volatility December 22 2026 chip export curbs ». Rien de daté du 22/12 : les résultats portent sur avril 2025 et novembre 2025. Aucune source retenue.

**Recherche web (2)** : « Cboe insights "Week of 12/21/2026" volatility ». La note la plus récente reste « Week of 12/14/2026: Equity Volatility Calm as Investors Monetize Hedges » (14/12/2026, https://www.cboe.com/insights/posts/week-of-12-14-2026-equity-volatility-calm-as-investors-monetize-hedges/). Elle a plus de 72 h : elle n'est pas retenue.

Je défends le scénario baissier. Le choc du jour est réel. Les news du desk sont toutes négatives, entre −0,84 et −0,96 :
- le S&P 500 et le Nasdaq ouvrent en baisse sur un projet de loi sur les exportations de puces (Reuters) ;
- Nvidia perd 4 % (NDTV Profit) ;
- le brut dépasse 91 $ (Reuters) ;
- l'or recule avant les chiffres d'inflation américains, sur un dollar ferme (Reuters).

Le VIX reprend 0,89 point sur la séance à 17,89, au 53e percentile sur 20 ans. Le taux réel à 10 ans est au 99e percentile. Le taux hypothécaire est au 98e. L'indice de stress de St. Louis a pris 0,47 point en un mois (sections 3 et 4 bis). Une protection au 53e percentile, avec des taux réels au plus haut et un choc sectoriel sur le leadership, reste bon marché.

Je dois dire ce qui va contre moi :
- L'OAS haut rendement est passé à 3,57 le 21/12, sous mon invalidation de 3,65. Mon pari « VIX au-dessus de 20 » est invalidé selon ses propres termes. Ma leçon du 18/12 m'interdit de le défendre au-delà. Je le signale au comité pour qu'il le constate. Je ne le modifie pas.
- Le crédit, argument central de ma thèse du 17/12, se détend : −28 pb sur une semaine. Il reste au 93e percentile, mais sur une fenêtre de 3 ans seulement.
- Toute idée baissière nouvelle (SPY, HYG, VIX, TAIL) doublerait le facteur déjà porté. Un pari VIXM haussier contredirait trois paris du livre.

Je ne propose donc rien.

## Critique croisée

**`volatility-tail-strategist` sur le statu quo** : d'accord pour neutraliser KMLM, mais le desk ne doit pas conclure « rien ne se passe ». Le même jour, les fonds voisins sont plats alors que les actions de croissance décrochent : la tendance n'a pas encore réagi au choc des puces. Le verdict « distribution » repose sur un calendrier de l'an dernier et une estimation de novembre, pas sur une confirmation datée. Qu'il le dise comme une forte présomption, pas comme un fait. Et si le modèle lit un prix sans dividende, l'erreur touche toute la ligne KMLM du livre, pas une seule séance : le comité doit le savoir avant la prochaine pondération.

**`cta-trend-strategist` sur le scénario baissier** : le choc des puces est un titre d'ouverture, pas une clôture. Le VIX reste sous 20 et le MOVE a perdu 19,45 points en un mois. L'argument « crédit tendu » vient de franchir lui-même l'invalidation qui le protégeait : la thèse du 17/12 perd son pilier. Un percentile sur 3 ans (OAS) et un percentile sur 20 ans (VIX) ne se comparent pas. Et « bon marché » ne fait pas un pari : sans exposition nouvelle possible, c'est une veille, pas une idée.
