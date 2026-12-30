# PV — Réunion de desk « Stratégies alternatives » — 30/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement.*

- **Présents :** `volatility-tail-strategist` (à l'ordre du jour, défend le scénario baissier), `multi-strategy-analyst` (convoqué pour QAI et BTAL, rédige la synthèse, défend le statu quo), `cta-trend-strategist` (convoqué pour DBMF).
- **Entrée :** `dossier-strategies-alternatives.md` du 30/12. Les tableaux y sont ; ce PV y renvoie sans les recopier.
- **Autres fichiers ouverts, chacun pour un seul point :** `docs/research/lessons.md` (leçon du 28/12), `docs/dashboard/scan_universe.csv` (colonne d1 des voisins), `archive/portfolio_book.csv` (dernière date, 28/12), `snapshot/live/data.parquet` (rendement du 22/12 de KMLM contre DBMF ; niveau de MNA depuis le 16/12), `docs/research/STANDARDS.md` (format du bloc).

## Point préalable : trois lignes en alerte, recoupées avec leurs voisins (leçon du 28/12)

Rendements de la séance du 30/12, colonne d1 du scanner (daté du 30/12) :

- **DBMF −5,26 %** contre KMLM −0,28 %, CTA −1,28 %, WTMF +0,43 %. L'écart est de 19 fois KMLM, 4 fois CTA, et WTMF monte. **Distribution de fin d'année non ajustée (forte présomption).** DBMF n'est **pas détenu** (absent du livre du 28/12).
- **QAI −2,49 %** contre MNA −0,27 % (9 fois) et SPY −0,64 % (4 fois, pour un fonds à 10 % de volatilité contre 22 % pour SPY). RPAR fait −1,61 % : il n'est pas plat, donc ce n'est pas un voisin de contrôle utilisable (il pourrait lui-même détacher). **Distribution présumée**, montant non confirmé. QAI n'est **pas détenu**.
- **BTAL −4,61 %** contre USMV −0,27 % (17 fois) et SPY −0,64 %. Le signe est faux : BTAL a une corrélation de −0,71 avec SPY et aurait dû monter sur une séance de baisse. **Distribution présumée, mais seulement en partie démontrée** (voir position de `multi-strategy-analyst`). BTAL n'est **pas détenu**.

Le magasin (`data.parquet`) donne des rendements très proches (DBMF −5,23 %, QAI −2,47 %, BTAL −4,69 %). Écart de dossier signalé : le bloc qualité des données ne cite que DBMF et QAI. BTAL n'y est pas, alors que la consigne de séance la met en alerte (z −2,6, donc sous le seuil de 3 écarts-types du dossier).

**KMLM (détenu, 0,29 % au 28/12, gelé) : toujours non rétro-ajusté.** Le 22/12, il fait −4,47 % (29,56 $ → 28,24 $) contre −0,03 % pour DBMF (31,99 $ → 31,98 $). Le gel du 28/12 reste en place. Sa séance du 30/12 (−0,28 %) est normale.

Conséquence pour toute la séance : **aucun pari sur DBMF, QAI ou BTAL**, ni sur leurs mesures à une semaine ou un mois, qui sont faussées à partir du 30/12.

## Position de `volatility-tail-strategist` (scénario baissier)

Je défends le scénario baissier, mais les chiffres ne le portent pas encore. Le VIX est à 16,30 le 30/12 (+0,75 pt sur la séance, 41e percentile sur 20 ans). Le VIX 3 mois est daté du 29/12 (18,45), donc je ne calcule pas de rapport. Le MOVE est à 89,67 (+2,78 pts sur une semaine) : c'est la seule volatilité qui remonte depuis le 28/12. L'OAS HY est à 3,51 le 29/12, soit le 91e percentile sur 3 ans, mais −17 pb sur un mois. La dynamique est en détente, même si le niveau reste élevé.

Le seul fait nouveau est daté. Selon Apexvol (« This Week in Vol », 28/12/2026, https://apexvol.com/newsletter/this-week-in-vol-december-28-2026), le straddle SPY intégrait un mouvement de 0,48 % pour la séance du 30/12, qui contient les minutes de la Fed. SPY a fait −0,64 % au scanner : la baisse a été un peu plus forte que ce qui était intégré, sans être un choc. La même source situe le VIX à 14,82 le 24/12, au plus bas depuis le 22/09, avec une volatilité à 3 mois de 18,71. C'est une protection bon marché. Le titre Reuters du dossier (« S&P 500, Nasdaq end lower as AI worries, rising yields stir caution ») va dans le même sens : la hausse des taux, avec un taux réel 10 ans au 99e percentile, est le canal du risque.

Ma probabilité d'un vrai régime baissier d'ici le 15/01, dans mon propre sens (VIX au-dessus de 20 en clôture), est d'environ 0,3. Elle est sous 0,5, donc elle ne doit pas entrer dans les poids. Elle est aussi à la frontière de la queue (p < 0,3). Un pari baissier sur SPY ou HYG contredirait trois paris du livre, dont les miens. Un pari VIX > 20 doublerait mon pari du 17/12 (invalidé, non modifié). **Aucune proposition.** Je re-signale au comité la concentration du livre sur le calme. Les distributions du jour gonflent aussi artificiellement la « baisse » apparente des alternatifs : BTAL à −4,6 % n'est pas un signal de crise.

Recherche web : une seule recherche (VIX fin décembre) et une lecture. Le reste des résultats remontait à 2025 ou à plus de 72 h.

## Position de `cta-trend-strategist` (DBMF)

DBMF n'est pas un signal de tendance aujourd'hui, c'est un détachement. Sur la même séance, les trois autres fonds de managed futures font −0,28 % (KMLM), −1,28 % (CTA) et +0,43 % (WTMF). Aucun scénario de marché ne fait perdre 5,3 % à un réplicateur à 15,6 % de volatilité pendant que WTMF monte. DBMF verse des dividendes trimestriels. Les agrégateurs listent 0,15 $ au 29/06 et 0,14 $ en septembre. Une distribution de décembre est donc attendue dans ce calendrier, éventuellement grossie d'une plus-value de fin d'année. Je n'ai trouvé aucun montant officiel de l'émetteur : deux recherches (« DBMF distribution December 2026 », « DBMF year-end capital gain distribution 2026 ») ne remontent que des agrégateurs (dividendhistory.net, mis à jour le 11/12, plus de 72 h). Je ne retiens rien d'autre.

Ce que je retiens pour le livre :
1. DBMF n'est pas détenu : la règle de gel du 28/12 ne s'applique pas.
2. Ses mesures sont faussées à partir du 30/12 (1 semaine −4,75 %, 1 mois −4,27 % au scanner, et son score de tendance de −0,51). Ma condition d'abandon du 15/12, « les fonds (DBMF, KMLM) rattrapent TREND », n'est plus testable sur aucun des deux fonds. Elle repose désormais sur WTMF et CTA. CTA est lui-même un fonds dont la baisse paraît réelle : −1,28 % sur la séance, −8,2 % sur un mois, cohérent avec sa tendance de −1,31.
3. La condition de levée du gel de KMLM, qui porte sur le rendement du 22/12, reste lisible contre DBMF, car la séance du 22/12 de DBMF n'est pas touchée.

Aucune proposition. « CTA négatif » supposerait une persistance que l'IC négatif de la tendance (leçon du 15/12) ne garantit pas. « DBMF » ou « KMLM » sont des séries faussées.

## Position de `multi-strategy-analyst` (QAI, BTAL, statu quo)

QAI : MNA, la stratégie la plus proche dans le livre (event-driven), fait −0,27 %. SPY fait −0,64 %. Avec une corrélation de 0,86 et une volatilité de 10,1 % contre 22,1 % pour SPY, le bêta implicite de QAI est d'environ 0,4. Le mouvement attendu était donc de l'ordre de −0,25 %, pas de −2,49 %. QAI distribue une fois par an. Le montant n'est pas confirmé : les agrégateurs citent 0,504 $ (environ 1,4 % du cours du 29/12) ou 1,23 $ (environ 3,5 %), deux chiffres incompatibles. Le premier laisserait un résidu d'environ −1 pt, que RPAR (−1,61 %) pourrait partager. **Distribution présumée, série faussée, aucun pari.**

BTAL : la direction tranche. Le jour où SPY baisse, un fonds anti-bêta à corrélation −0,71 perd 4,6 %. Un agrégateur (dividendvision.com) donne un détachement le 30/12/2025 de 0,358 $, ce qui ferait environ 2,7 % du cours du 29/12 (13,34 $) si le montant se répétait. Il resterait alors environ −2 pts non expliqués. L'avis AGF de décembre (journalarta.com, 23/12/2026, plus de 72 h) concerne les ETF canadiens (QBTL, inscription au 31/12) et ne cite pas BTAL : non retenu. **Distribution probable, montant inconnu, part réelle possible mais non démontrée.** Dans le doute, la série est traitée comme faussée.

Statu quo : mon pari MNA > 0 au 15/01 tient. MNA est à 36,67 $ contre 36,64 $ le 16/12 (+0,08 %), loin du seuil d'invalidation de −1,5 %. L'OAS HY est à 3,51, loin de 4,20. Le livre ne détient aucune des trois lignes. Il n'y a rien à geler et rien à parier. Recherches : deux (QAI, BTAL), sans source primaire de moins de 72 h.

## Critique croisée

- **`volatility-tail-strategist` → `multi-strategy-analyst` :** un résidu de −2 pts sur BTAL un jour de baisse, si le montant de l'an dernier se répète, voudrait dire que les valeurs à fort bêta ont battu les valeurs défensives. C'est un signal de risque, pas de calme. Ne l'enterrez pas sous « distribution ».
- **`multi-strategy-analyst` → `volatility-tail-strategist` :** votre 0,3 n'est qu'une impression. Un SPY à −0,64 % contre 0,48 % intégré, c'est moins de 1,5 fois le prix du straddle : ce n'est pas un changement de régime.
- **`cta-trend-strategist` → les deux :** RPAR à −1,6 % sans explication est le vrai point ouvert. C'est un voisin de QAI et de BTAL qui pourrait lui-même détacher. À recouper avant d'en faire un signal macro.

## Sources (datées)

- Apexvol, « This Week in Vol — December 28, 2026 », 28/12/2026 : https://apexvol.com/newsletter/this-week-in-vol-december-28-2026 (retenue, moins de 72 h).
- Non retenues (plus de 72 h ou agrégateurs) : https://dividendhistory.net/dbmf-dividend-yield (11/12) ; https://www.dividendvision.com/assets/tickers?ticker=BTAL ; https://www.dividendvision.com/assets/tickers?ticker=QAI ; https://journalarta.com/en/2026/12/23/agf-investments-sets-out-estimated-december-etf-cash-distributions/ (23/12).
