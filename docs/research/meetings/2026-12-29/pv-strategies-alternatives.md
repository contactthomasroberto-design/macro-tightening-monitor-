# PV — Réunion de desk « Stratégies alternatives » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement.*

- **Présent :** `volatility-tail-strategist` (seul). Absents : `cta-trend-strategist`, `multi-strategy-analyst`.
- **Entrée :** `dossier-strategies-alternatives.md` du 29/12 (les tableaux y sont ; ce PV y renvoie sans les recopier).
- **Autre fichier ouvert, pour un seul point :** `snapshot/live/data.parquet` (séries KMLM et DBMF, rendement de la séance du 22/12).
- **Contre-thèses imposées :** rédigées par le membre présent, faute de contradicteur.

## Point préalable : KMLM est-il rétro-ajusté de sa distribution du 22/12 ?

Non. Dans le magasin, KMLM passe de 29,56 $ le 21/12 à 28,24 $ le 22/12, soit **−4,47 %**, alors que DBMF passe de 31,99 $ à 31,98 $, soit **−0,03 %**. La distribution de l'émetteur, 1,449543 $ (mémoire du 28/12, document KraneShares), représente environ 4,9 % de la clôture du 21/12. Sans elle, la séance de KMLM serait légèrement positive, comme celle de ses voisins. La série reste donc non ajustée sept séances après le détachement. **Le gel de KMLM décidé le 28/12 reste en place** ; sa levée dépend de ce rendement du 22/12.

## Position de `volatility-tail-strategist`

Le régime reste calme et ne s'est pas retourné depuis le 28/12. Le VIX est à 15,67 le 29/12 (+0,24 pt sur la séance, −8,14 pts sur un mois, 36e percentile sur 20 ans). Le VIX 3 mois est daté du 28/12 (18,25) : les dates diffèrent, donc pas de rapport calculé. L'OAS HY est à 3,52 au 28/12, en baisse de 25 pb sur un mois, mais toujours au 91e percentile sur trois ans. Le stress de St. Louis est à −0,24 au 18/12, près de sa médiane.

Mes paris : « SPY au-dessus de −4 % » et « VIXM négatif au 15/01 » sont du bon côté. VIXM fait −8,5 % sur un mois et VIXY −20,3 % (scanner) : le contango travaille. Leurs invalidations (VIX au-dessus de 30) sont loin. Le pari « VIX > 20 » reste invalidé selon ses deux conditions, signalé, non modifié. La clôture du VIX du 24/12 que j'avais déduite le 28/12 (14,82) est confirmée par 247 Wall St (25/12, plus de 72 h, retenu pour ce seul point) : https://247wallst.com/investing/2026/12/25/the-vix-just-fell-59-in-five-weeks-the-biggest-five-week-drop-on-weekly-closes-since-1990/.

Le MOVE, seule volatilité en hausse le 28/12, se calme : 89,09 le 29/12 (+0,40 pt sur la séance, +2,16 pts sur la semaine, 61e percentile). Le signal d'une séance ne s'est pas prolongé. Point de données : le 28/12, j'avais noté 90,29. Or 89,09 moins 0,40 donne 88,69 pour la veille. La série a été révisée ou les dates sont décalées ; je ne tranche pas.

La concentration du livre sur le calme demeure : les trois paris VIXM, le SPY au-dessus de −4 % et le MNA positif gagnent tous si rien ne se passe. Un pari de volatilité haussier contredirait trois paris du livre. Un pari SPY ou HYG baissier doublerait le facteur déjà porté. Aucune proposition.

Recherche web (1 sur 2) : « Cboe volatility insights week of 12/28/2026 ». La dernière note hebdomadaire Cboe reste celle du 14/12 (titre seul), sans note de moins de 72 h.

## Contre-thèse imposée 1 — scénario baissier

Le VIX à 15,67 a perdu 8 points en un mois. C'est la plus forte baisse sur cinq semaines depuis 1990 selon 247 Wall St : une détente aussi brutale précède souvent un rebond. L'OAS HY reste au 91e percentile sur trois ans, le taux réel 10 ans au 99e, et le MOVE ne revient pas sous 89. Les News du desk empilent les chocs : frappes à Cuba, métaux en baisse, Micron qui recule encore. La protection n'a jamais été aussi bon marché, alors que les cinq paris du desk perdent ensemble au premier choc.

## Contre-thèse imposée 2 — statu quo

Rien ne bouge en clôture. Le VIX gagne 0,24 pt, l'OAS HY se resserre encore et le MOVE retombe après sa séance du 28/12. Le stress financier et le NFCI sont proches de leur médiane. Les paris en cours sont du bon côté avec des invalidations lointaines. Acheter de la protection maintenant doublerait ou contredirait le livre et coûterait du portage pour une menace sans date. KMLM est un problème de données, déjà gelé : il n'appelle aucune décision d'investissement tant que la série n'est pas corrigée.

## Tour de critique (auto-critique, membre seul)

Le statu quo l'emporte encore, mais le livre passe encore une séance sans couverture, alors que la protection reste bon marché. La règle anti-doublon fige le livre : le point va au comité, pas dans un pari forcé. La contre-thèse baissière cite la « plus forte baisse depuis 1990 » d'une source de plus de 72 h, et une baisse record ne dit pas la date d'un rebond. Sur KMLM, le recoupement avec DBMF et le montant de l'émetteur sont concordants. Il manque seulement la preuve dans le code de collecte, qui revient à l'équipe données.
