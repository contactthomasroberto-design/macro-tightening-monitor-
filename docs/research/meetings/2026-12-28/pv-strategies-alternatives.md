# PV — Réunion de desk « Stratégies alternatives » — 28/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement.*

- **Présent :** `volatility-tail-strategist` (seul). Absents : `cta-trend-strategist`, `multi-strategy-analyst`.
- **Entrée :** `dossier-strategies-alternatives.md` (les tableaux y sont ; ce PV y renvoie sans les recopier).
- **Contre-thèses imposées :** rédigées par le membre présent, faute de contradicteur.

## Données

Le dossier dit « clôtures à jour ». Le scanner (`docs/dashboard/scan_universe.csv`) est bien daté du 28/12, mais le VIX (28/12) et le VIX 3 mois (24/12) ne sont pas de la même date : pas de rapport VIX/VIX3M calculé.

**KMLM : la séance du 22/12 apparaît toujours NON ajustée de la distribution.** Le recoupement est fait sur la seule ligne KMLM du scanner, ouvert pour ce seul point. Sur une semaine, KMLM fait −4,70 %, contre −0,05 % pour DBMF et +0,09 % pour WTMF. La distribution définitive publiée par l'émetteur est de **1,449543 $** (revenu ordinaire, date ex 22/12, paiement 23/12, document « As of December 22, 2026 »), et non l'estimation de 1,08409 $ de novembre. Elle représente environ 4,9 % de la clôture du 21/12 (29,56 $, cache local). Si la série était ajustée, KMLM serait à peu près stable sur la semaine. Sa tendance (−0,50 au scanner) lit donc un prix faussé. KMLM est une ligne détenue.

## Position de `volatility-tail-strategist`

Le régime est calme et s'est encore détendu depuis le 23/12. Le VIX est à 15,91 le 28/12 (38e percentile sur 20 ans), sous mon seuil de 17 pour la deuxième clôture de suite : la veille ressort à 14,82 d'après la variation sur un jour. L'OAS HY est à 3,53 le 24/12 (−24 pb sur un mois). Mon pari « VIX > 20 au 15/01 » était déjà invalidé par le crédit le 21/12. Il l'est maintenant aussi par sa seconde condition. Il n'est plus défendu ; je le signale au comité sans le modifier.

Mes deux autres paris (SPY au-dessus de −4 %, VIXM négatif) sont du bon côté : VIXM fait −10,9 % sur un mois et VIXY −26,1 %. Le contango travaille pour le livre. C'est justement le problème. Les trois paris VIXM négatif, le SPY au-dessus de −4 % et le MNA positif gagnent tous dans un marché calme. La concentration signalée le 23/12 n'a pas bougé.

Une seule donnée diverge : le MOVE (volatilité des taux) prend +7,56 pts sur la séance, à 90,29 (63e percentile). C'est une seule séance de fin d'année à faible liquidité, et je n'en tire pas un pari. Les titres du jour (frappes à Cuba, puces en baisse jusqu'à 4 %, réserve stratégique de pétrole au plus bas, voir les News du dossier) ne se lisent pas encore dans des clôtures de volatilité actions. Un pari VIX ou SPY baissier doublerait le facteur SPY/HYG et le pari VIX > 20 invalidé. Un pari VIXM haussier contredirait trois paris du livre. Aucune proposition.

Sources de moins de 72 h : 247 Wall St, 25/12/2026, « The VIX Just Fell 59% in Five Weeks… » (titre seul, non utilisé pour un chiffre), https://247wallst.com/investing/2026/12/25/the-vix-just-fell-59-in-five-weeks-the-biggest-five-week-drop-on-weekly-closes-since-1990/. Document de l'émetteur, daté du 22/12 et donc au-delà des 72 h, retenu pour trancher le seul point KMLM : https://kraneshares.com/resources/2026_12_30_kraneshares_cap_gain.pdf. Aucune note Cboe récente n'est remontée.

## Contre-thèse imposée 1 — scénario baissier

Le calme est un plancher, pas un équilibre. Le VIX à 15,91 a perdu 10,89 pts en un mois : la détente est consommée. La protection est bon marché quand les catalyseurs s'empilent : frappes à Cuba, puces jusqu'à −4 %, réserve stratégique de pétrole au plus bas, attaques de pétroliers. Le MOVE bondit de 7,56 pts et les taux réels sont au 99e percentile. L'OAS HY, au 92e percentile sur 3 ans, ne se détend plus que lentement. Un choc de fin d'année dans un marché peu liquide frapperait d'un coup les cinq paris du desk, tous gagnants seulement si rien ne se passe.

## Contre-thèse imposée 2 — statu quo

Rien n'impose d'agir. Le VIX est sous sa médiane historique, l'OAS HY recule de 18 pb en une semaine, et le stress financier et le NFCI sont proches de leur médiane. Les titres alarmants du jour n'ont fait bouger ni la volatilité actions ni le crédit en clôture. Le MOVE ne reflète qu'une séance de fin d'année. Les paris en cours sont du bon côté, et en ajouter un pour « équilibrer » doublerait une exposition ou paierait du portage pour rien. KMLM pèse 0,29 % du livre : l'erreur de prix est un problème de données à corriger, pas une décision d'investissement.

## Tour de critique (auto-critique, membre seul)

Ma lecture « pas de pari » applique la leçon du 23/12 (ne pas forcer), mais elle laisse le livre sans couverture alors que la protection est au moins aussi bon marché qu'il y a cinq jours. La contre-thèse baissière garde un point : le MOVE est la première mesure de volatilité qui monte depuis la mi-décembre. Une seule séance ne suffit pas, il faut la suivre. Sur KMLM, le recoupement avec les fonds voisins reste une inférence : elle est forte, mais ce n'est pas la preuve d'un champ d'ajustement absent dans le code de collecte. Je ne lis pas ce code : la vérification revient à l'équipe données. Enfin, le second motif d'invalidation du pari VIX > 20 repose sur une clôture de la veille (14,82) déduite de la variation sur un jour, pas lue directement.
