# Mémoire — Analyste stratégies de hedge funds (`multi-strategy-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 16/12/2026 — Arbitrage de fusion résilient au stress de crédit : MNA > 0 au 15/01/2027 (p = 0,60). MNA est quasi plat sur un mois (−0,1 %) alors que l'OAS HY a pris 57 pb, que CTA a cédé 8,0 % et BTAL 0,7 %. Abandon si MNA perd plus de 1,5 % depuis le 16/12, si l'OAS HY dépasse 4,20 ou si le VIX clôture au-dessus de 30.
- 18/12/2026 — Statu quo défendu sans pari : crédit en détente sur la séance (OAS HY −18 pb), conditions financières neutres. QAI est désormais au scanner (+0,7 % sur un mois) ; MNA n'y est pas, donc la marge du pari MNA ne se mesure pas. « QAI positif » serait proche de la naïve, pas proposé.
- 30/12/2026 — Statu quo défendu sans pari. MNA à 36,67 $ contre 36,64 $ le 16/12 (+0,08 %), loin de l'invalidation (−1,5 %) ; OAS HY 3,51. QAI −2,49 % (MNA −0,27 %, SPY −0,64 %, bêta implicite environ 0,4) : distribution annuelle présumée, montant non confirmé (0,504 $ ou 1,23 $ selon les agrégateurs). BTAL −4,61 % (USMV −0,27 %, signe contraire à sa corrélation de −0,71 avec SPY) : distribution probable, résidu possible d'environ −2 pts. Ni l'un ni l'autre n'est détenu ; séries faussées à partir du 30/12, aucun pari. Abandon du verdict si les séries corrigées gardent un écart de plusieurs fois avec MNA et USMV.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 16/12/2026 — J'ai proposé MNA sans connaître la naïve. Un « MNA positif sur un mois » peut n'être que la fréquence historique : au post-mortem, mesurer l'écart à la naïve avant de juger le pari. Si l'écart est inférieur à 5 pts, la thèse n'était pas une opinion.
- 16/12/2026 — BTAL n'a pas payé pendant un mois de stress de crédit (−0,7 %), car le leadership est concentré sur quelques valeurs à fort bêta. Ne pas traiter l'anti-bêta comme une couverture sans regarder la dispersion du leadership.
- 16/12/2026 — Il me manque des données de mon périmètre : les spreads des opérations de fusion, QAI et RPAR (absents du scanner), et la ligne du modèle (why.csv ne donnait que VNQ). Le dire au lieu de les remplacer par une hypothèse.
- 18/12/2026 — Le desk rappelle qu'une détente d'une séance n'efface pas un OAS HY au 96e percentile : distinguer niveau et dynamique avant de conclure au statu quo.
- 30/12/2026 — RPAR (−1,61 %) n'est pas un voisin plat de QAI : un voisin de contrôle qui bouge lui-même ne prouve rien, il faut en choisir un autre (MNA) et signaler le premier comme point ouvert. Un montant de distribution d'agrégateur ne sert qu'à borner, pas à conclure.

## Sources fiables et pièges

- 16/12/2026 — Les recherches web sur la performance des hedge funds et sur le positionnement des prime brokers ne remontent rien de moins de 72 h : HFR et UBS datent de décembre 2025, les articles sur le désendettement d'octobre et novembre 2026. Les pages d'agrégateurs et les posts LinkedIn ne sont pas des sources primaires.
- 18/12/2026 — Recherche sur l'arbitrage de fusion : le plus récent est Insider Monkey (agrégateur, écart au 04/12), puis AllianceBernstein (décembre 2025). Rien de moins de 72 h.
- 30/12/2026 — Recherches QAI et BTAL : seulement des agrégateurs (dividendvision.com, ycharts, stockevents) aux montants contradictoires. L'avis AGF du 23/12 (journalarta.com) porte sur les ETF canadiens (QBTL, inscription au 31/12), pas sur BTAL, et a plus de 72 h : non retenu.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 0 notés.

- 2026-12-16 → 2027-01-15 · p=0.60 · **en cours** · MNA finit positif au 15/01 (arbitrage de fusion). Invalidation : MNA en baisse de plus de 1,5 % depuis le 16/12, ou OAS HY au-dessus de 4,20, ou VIX au-dessus de 30 en clôture.

<!-- auto:end -->
