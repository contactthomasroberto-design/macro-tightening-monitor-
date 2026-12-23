# PV — Macro et stratégie — 23/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Membres présents : `central-bank-watcher` (le plus concerné, rédige la synthèse, défend le statu quo) et `macro-strategist` (défend le scénario baissier). `us-economist`, inscrit au dossier, n'est pas convoqué. Entrée unique : [dossier du jour](dossier-macro-et-strategie.md). Les tableaux n'y sont pas recopiés : on renvoie à leurs sections. Synthèse : [synthese-macro-et-strategie.md](synthese-macro-et-strategie.md).*

## 0. Motif de la convocation et points tranchés d'abord

- **Motif.** Deux alertes de mouvement inhabituel (docs/research/alerts/latest.md) : EA_DFR (taux de dépôt BCE) +25 pb, écart z +11,2, et JP_CALL_D (call rate BoJ au jour le jour) +25 pb, écart z +9,1.
- **EA_DFR : décision réelle, pas une erreur.** La série passe de 2,50 à 2,75 % le **23/12/2026** (bulletin, section 2). La BCE a relevé ses taux de 25 pb le **17/12** (Anadolu, Newsquawk, liens ci-dessous). La série est datée du jour de prise d'effet, le mercredi qui suit la réunion, et non du jour de la décision. Les dossiers des 17 et 18/12 montraient encore 2,50 % : le desk avait lu « BCE inchangée », à tort.
- **JP_CALL_D : décision réelle, pas une erreur.** La série passe de 1,23 % (16/12) à **1,48 % le 21/12/2026** (bulletin, section 2 ; mémoire du 18/12 pour le 16/12). La BoJ a relevé son taux directeur à 1,50 % le **18/12**, par 7 voix contre 2 (MUFG, 21/12). La série reprend au premier jour ouvré qui suit. Le call rate se tient environ 2 pb sous la cible, avant comme après la hausse (1,23 pour 1,25 ; 1,48 pour 1,50).
- **Pourquoi des écarts z si grands.** Un taux administré ne bouge presque jamais d'un jour à l'autre. Sa variance quotidienne est quasi nulle. Une marche de 25 pb ressort donc à 9 ou 11 écarts-types. L'alerte est mécanique : elle ne signale pas une erreur de donnée.
- **Pari ouvert de `central-bank-watcher`** (« call rate au-dessus de 1,40 % fin décembre », archive/decisions.csv : cible JP_CALL_D, `level`, `above`, 1,40). Dernière clôture disponible : 1,48 % le 21/12. Le pari est du bon côté, avec 8 pb de marge. Le niveau est noté sur la série quotidienne et non sur la moyenne mensuelle JP_POLICY, qui mêlera les deux niveaux de décembre.
- **Donnée suspecte.** UUP −2,6 % le 21/12 (dossier, « Qualité des données ») : cote à recouper. Elle n'est utilisée par aucun membre.
- **Consensus.** Pas d'alerte dans le dossier.

## 1. Positions

### `central-bank-watcher` (statu quo, ≈ 360 mots)

**Recherches web (2).** (1) décision BCE du 17/12 ; (2) décision BoJ du 18/12. Les résultats sont datés des 17 et 18/12, soit cinq à six jours, au-delà de la fenêtre de 72 h. Je ne les cite que pour établir un fait passé (date et niveau de la décision), pas comme nouvelle du jour : Anadolu, 17/12, https://aa.com.tr/en/economy/ecb-raises-interest-rates-by-25-basis-points-amid-persistent-energy-shock/4162829 ; Newsquawk, 17/12, titre « Deposit Facility Rate 2.75% vs. Exp. 2.75% (Prev. 2.50%) », https://www.newsquawk.com/headlines/european-deposit-facility-rate-275-vs-exp-275-prev-250 ; Al Jazeera, 18/12, https://aljazeera.com/economy/2026/12/18/japan-hikes-interest-rates-to-highest-level-since-1995.

**Mon erreur d'abord.** Le 18/12, j'ai écrit « BCE 2,50 % » dans mon statu quo, en lisant une série qui ne pouvait pas encore montrer la hausse. Ma thèse « rien ne bouge jusqu'au 22/01 » était donc fausse pour la BCE dès son écriture.

**Le statu quo, corrigé.** Les trois banques centrales ont agi comme prévu. La Fed a monté le 9/12 (borne haute 4,25 % au 22/12). La BCE a monté le 17/12, en ligne avec l'attente (2,75 % pour 2,75 % attendu selon Newsquawk). La BoJ a monté le 18/12 à 1,50 %, ce qui était annoncé depuis le sondage Reuters de début décembre (ma mémoire). Il n'y a eu aucune surprise de banque centrale. Les marchés n'ont pas dérapé : MOVE et VIX restent au milieu de leur histoire (section 4 bis). La prochaine réunion de la BCE a lieu le 4/02, selon les résultats de recherche. Aucune n'est prévue pour la Fed avant le 22/01 : le calendrier quotidien de la section 7 est un artefact.

**Mes paris.** Pour la BoJ, la dernière clôture de JP_CALL_D est à 1,48 % (21/12), pour un seuil à 1,40 %. Seul un retour en arrière d'ici le 31/12 ferait perdre ce pari. Pour la Fed, la borne haute est à 4,25 % (22/12), pour un seuil à 4,10 %. La naïve de 0,05 du pari BoJ ne mesure aucun talent : l'événement était annoncé. Je le dirai au post-mortem.

**Proposition.** Aucune. Un pari « EA_DFR à 2,75 % fin janvier » gagnerait presque mécaniquement, sans réunion avant février. C'est le consensus, et il serait rejeté. Je ne double pas non plus mes deux paris en cours.

**Ce qui me ferait changer d'avis.** Un discours officiel qui ouvre une hausse BCE dès février, ou une intervention de la BoJ hors réunion.

### `macro-strategist` (scénario baissier, ≈ 340 mots)

**Recherches web (2).** (1) 10 ans JGB du 22/12 après la hausse : une seule source de moins de 72 h. MUFG Research, « Japan Economic & Financial Weekly », 21/12/2026, https://www.mufgresearch.com/rates/japan-economic-financial-weekly-21-december-2026/. MUFG confirme la hausse à 1,50 % (7 voix contre 2) et donne une fourchette de 2,600 à 2,800 % pour le 10 ans JGB. Selon MUFG, un yen faible, nourri par l'idée d'une BoJ réticente à monter, limiterait la baisse du 10 ans. MUFG ajoute que, si le taux terminal du cycle est attendu à 2 %, un 10 ans dans la zone des 2,5 % paraît trop bas. (2) Ma seconde recherche n'a pas été utilisée : je m'en tiens au dossier.

**Le scénario baissier.** C'est un resserrement synchronisé dans une économie qui ralentit. En une quinzaine, la Fed (9/12), la BCE (17/12) et la BoJ (18/12) ont monté. La BoE est à 4,00 % au 21/12 (section 5 ter). La BCE monte alors que l'inflation de la zone euro surprend à la baisse : l'indice de surprises est à −0,50, et le HICP de novembre ressort à −2,0 écarts-types de sa tendance (section 5 bis). C'est un risque d'erreur de politique. Aux États-Unis, l'activité surprend à la baisse (−0,18) et le taux réel 10 ans est à 2,87 % (percentile 99, 21/12). Le spread haut rendement est au percentile 93 sur la fenêtre courte depuis 2023 (section 4 bis).

**Ce que cela fait à mes paris.** C'est inconfortable : le scénario du jour est un scénario de taux en hausse, qui va contre deux de mes paris.
- IEF : l'invalidation est un DGS10 au-dessus de 5,05 %. Le DGS10 est à 5,02 % à la dernière clôture disponible (21/12), à 3 pb de l'invalidation.
- T10YIE : l'invalidation est au-dessus de 2,20 %. Le T10YIE est à 2,16 % (22/12), à 4 pb.
- JP_10Y au-dessus de 2,90 % : le JP_10Y est à 2,75 % (22/12). Ce pari va dans le sens du scénario, mais il reste 15 pb à faire en un mois.
Ces trois paris forment au fond une seule exposition : la duration mondiale.

**Proposition.** Aucune. Toute expression baissière double une exposition portée : taux longs en hausse (JP_10Y, inverse de l'IEF), actions européennes (pari VGK d'un autre desk). Le livre est déjà défensif (SPY −17,6 pts, AGG −11,6 pts, dossier, « Ce que pense le modèle »).

## 2. Critique croisée

**`central-bank-watcher` → `macro-strategist` (≈ 120 mots).** Ton « resserrement synchronisé » est un fait. Ce n'est pas une nouvelle : les trois hausses étaient attendues, et la BCE est ressortie exactement au niveau attendu. Le marché les avait intégrées. Le 10 ans JGB à 2,75 % se situe dans le haut de la fourchette de MUFG, pas au-delà. Ton pari à 2,90 % suppose que le marché révise le taux terminal, et aucune donnée du dossier ne le montre. Sur l'IEF, ton invalidation est à 3 pb : signale-le au comité au lieu de défendre la thèse.

**`macro-strategist` → `central-bank-watcher` (≈ 120 mots).** Ton statu quo a déjà perdu sa moitié européenne. Tu as écrit « BCE 2,50 % » le 18/12 parce que tu n'as pas vérifié la date de prise d'effet. Trois hausses en quinze jours ne font pas un statu quo : c'est la direction qui est stable, pas le niveau des taux. Ton pari BoJ gagnera, mais il ne prouve rien, et sa naïve à 0,05 gonflera ton score. Enfin, rien dans tes sources ne mesure ce que les marchés intègrent pour février : faute d'OIS dans le dépôt, « en ligne avec l'attente » reste un titre de presse.
