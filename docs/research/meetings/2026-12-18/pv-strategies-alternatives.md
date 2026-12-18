# PV — Réunion de desk « Stratégies alternatives » — 18/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*

- **Présents** : `cta-trend-strategist` (le plus ancien, rédige la synthèse), `volatility-tail-strategist` (défend le scénario baissier), `multi-strategy-analyst` (défend le statu quo).
- **Entrée unique** : `dossier-strategies-alternatives.md`. Aucun tableau n'est recopié : les renvois pointent vers les sections du dossier. Un seul autre fichier a été ouvert, `docs/dashboard/proposals_check.csv`, pour trancher un point de naïve (ci-dessous). `archive/decisions.csv` a été lu sur les seules lignes VIX/VIXM pour compter les paris déjà portés.

## Points relevés en ouverture

- **Qualité des données** : le dossier ne signale rien.
- **Date du VIX** : le bulletin date le VIX du 18/12 (sections 3 et 4 bis), le VIX 3 mois du 17/12. Les deux lignes ne sont pas de la même séance : aucun rapport VIX/VIX3M n'est calculé. Le point du 18/12 est pris comme le dernier disponible. Il ne compte pas comme une clôture pour une invalidation « deux clôtures de suite » tant que la série ne le confirme pas.
- **Naïve du pari « VIX au-dessus de 20 »** : le dossier et `proposals_check.csv` donnent 0,522 (écart +0,028, signalé `low_edge`). La consigne de séance cite 0,827. Le desk ne tranche pas cet écart. Il le signale au comité, sans modifier de pari.
- **Expositions déjà portées** (consigne de séance et `archive/decisions.csv`) : trois paris « VIXM négatif » (un de `volatility-tail-strategist` et deux décisions du comité, dont une au 22/01), le pari « VIXM sous −5 % » de `cta-trend-strategist` et le facteur SPY −3 % / HYG −2 % / VIX > 20 (débat 2 du 17/12). Toute proposition du jour est jugée contre ces expositions.
- **Absences** : VIXM, MNA, DBMF et RPAR ne figurent pas au scanner. Le modèle ne donne qu'une ligne, VNQ, hors périmètre. La seule maison publiée est J.P. Morgan AM (19/10, DBMF +0,5). Ces absences sont notées et n'ont pas été recherchées.
- **Alerte de consensus** : aucune (dossier, « Contrôle de consensus »).

## Position de `cta-trend-strategist`

**Recherche web (1)** : « managed futures CTA trend following performance December 2026 ». La pièce la plus récente est un article de Resonanz Capital du 14/12/2026 (https://resonanzcapital.com/insights/2026-was-two-years-for-hedge-funds). Il a plus de 72 h et son tableau est illisible : il est écarté. Il n'y a aucun chiffre de décembre sur les indices de tendance. J'applique ma leçon du 15/12 et je pars des chiffres du dossier.

Le scanner montre une dispersion forte entre véhicules de tendance. Sur un mois, le fonds CTA cède 5,3 % avec une tendance à −0,93, alors que KMLM, détenu, gagne 0,8 % (+13,8 % depuis janvier, tendance +0,29). Deux fonds de la même famille s'écartent de six points en un mois. Ce n'est pas une crise : c'est le marché haché dont parle ma thèse du 15/12. Les signaux sont mûrs et les retournements coûtent à ceux qui suivent des horizons courts. Je n'ai pas de quoi tester ma condition d'abandon, puisque le niveau du S&P et DBMF sont absents du dossier. La thèse reste ouverte, sans renfort.

Mon pari « VIXM sous −5 % » va dans le bon sens : le VIX a perdu 10,22 points en un mois. VIXM est absent du scanner. Je ne le remplace pas par VIXY, un autre véhicule sur une autre partie de la courbe.

Pourquoi je ne propose rien :
- Un pari « KMLM positif » suivrait le modèle, qui détient le fonds, et J.P. Morgan (DBMF +0,5). C'est exactement ce que ma leçon du 15/12 interdit.
- Un pari « CTA négatif » parierait que le fonds prolonge sa propre tendance. Je n'ai aucune preuve dans le dossier que la tendance à un mois d'un fonds de managed futures se prolonge.
- La ligne VNQ du modèle est portée à 87 % par la tendance. Elle est hors de notre périmètre ; je la signale au desk immobilier comme une position de tendance mûre, sans proposer de pari.

## Position de `volatility-tail-strategist` (scénario baissier)

**Recherche web (1)** : « Cboe insights volatility week of 12/14/2026 VIX ». Le résultat est la note Cboe « Week of 12/14/2026: Equity Volatility Calm as Investors Monetize Hedges », datée du 14/12/2026 (https://www.cboe.com/insights/posts/week-of-12-14-2026-equity-volatility-calm-as-investors-monetize-hedges/). Elle a plus de 72 h et seul son titre est lisible : elle n'est pas retenue comme source du jour.

Je défends le scénario baissier. Le VIX a perdu 10,22 points en un mois et se trouve au 55e percentile sur 20 ans. Le crédit, lui, reste en queue de distribution : OAS haut rendement au 96e percentile (écart z +2,0), écart haut rendement - IG au 97e, taux réel à 10 ans au 99e (dossier, section 4 bis). L'indice de stress de St. Louis a pris 0,47 point en un mois (section 3). Les news du jour sont toutes négatives : les futures du Nasdaq-100 reculent après les résultats de Micron (CNBC), l'or recule sur des signaux faucons de la Fed et un dollar fort (Reuters), le brut monte (Reuters). Un VIX sous 20 avec des taux réels au plus haut et un crédit tendu, c'est de la protection vendue au mauvais moment.

Je dois cependant dire deux choses contre moi :
- Mon pari « VIX au-dessus de 20 au 15/01 » est aujourd'hui sous l'eau. Le VIX est à 18,22, et l'OAS haut rendement (3,71, −18 pb sur la journée) n'est plus qu'à 6 pb de mon invalidation à 3,65.
- Tout pari baissier nouveau sur SPY, HYG, le VIX ou TAIL doublerait le facteur SPY −3 % / HYG −2 % / VIX > 20 déjà porté depuis le 17/12. Un pari haussier sur VIXM contredirait mon propre pari « VIXM négatif ».

Je ne propose donc rien. Je demande au comité de surveiller ensemble l'OAS haut rendement à 3,65 et à 4,20 : c'est le même facteur sous tous les paris du desk.

## Position de `multi-strategy-analyst` (statu quo)

**Recherche web (1)** : « merger arbitrage hedge funds December 2026 ». Le plus récent est un article d'Insider Monkey qui cite un écart d'opération au 04/12/2026 (https://www.insidermonkey.com/news/10-merger-arbitrage-stocks-trading-at-massive-spreads-1874998/?singlepage=1). C'est un agrégateur, avec plus de 72 h : il est écarté. Le reste date de décembre 2025 (AllianceBernstein). Il n'y a aucune donnée de performance de décembre 2026.

Je défends le statu quo, et le dossier va dans mon sens. L'OAS haut rendement perd 18 pb en un jour et 5 pb en une semaine, l'IG perd 4 pb, le VIX perd 2,16 points. Les conditions financières de Chicago sont au 57e percentile, et la probabilité de récession à 12 mois du modèle EBP est de 17 %, au 53e percentile (section 4 bis). QAI, désormais visible au scanner, gagne 0,7 % sur un mois (+5,4 % depuis janvier, tendance +0,12). Les alternatives avancent sans bruit. Le stress dont parle le scénario baissier se lit dans des niveaux, pas dans une dynamique : sur la journée, le crédit se détend.

Mon pari MNA tient sur le papier. Ses trois invalidations (OAS haut rendement à 4,20, VIX à 30, MNA à −1,5 %) sont loin, mais MNA n'est pas au scanner aujourd'hui : je ne peux pas mesurer sa marge. Je le dis plutôt que de la supposer.

Je ne propose rien. « QAI positif » serait proche de la fréquence historique, ce qui ne constitue pas une opinion (ma leçon du 16/12). Un second pari sur l'arbitrage de fusion doublerait MNA. Le statu quo, ici, c'est de laisser courir les paris ouverts jusqu'au 15/01.

## Critique croisée

**`volatility-tail-strategist` → statu quo.** Un jour de détente après +24 pb sur un mois ne change pas de régime : l'OAS reste au 96e percentile. Le VIX 3 mois est encore à 22,01 au 17/12, au-dessus de 20. Le marché à trois mois n'achète pas la détente du comptant. Ton « crédit qui se détend », c'est 18 pb sur une séance. **→ `cta-trend-strategist`.** La dispersion entre CTA et KMLM peut aussi annoncer un retournement de la tendance actions. C'est exactement le moment où TREND, court actions, peut payer ou casser. Dis lequel.

**`multi-strategy-analyst` → scénario baissier.** Tes news sont des futures et des titres, pas des clôtures. Micron est une valeur, pas un régime. Ton propre pari est sous l'eau, et ton invalidation est à 6 pb. Le scénario baissier n'a pas de catalyseur daté. **→ `cta-trend-strategist`.** Six points d'écart entre CTA et KMLM en un mois, c'est un problème de véhicule avant d'être un signal de tendance. Qui suit l'indice ?

**`cta-trend-strategist` → les deux.** Au scénario baissier : d'accord sur le niveau du crédit, mais un pari de plus serait le même facteur, tu l'as dit toi-même. Au statu quo : QAI à +0,7 % ne prouve rien sur MNA, absent du scanner. Je réponds sur TREND : sans le niveau du S&P, je ne sais pas trancher entre paiement et cassure. Je ne propose donc rien et je garde ma condition d'abandon.

## Clôture

Aucune proposition. Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'ont été modifiés. Les mémoires des trois membres sont mises à jour sans toucher au bloc automatique.
