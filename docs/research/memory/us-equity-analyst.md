# Mémoire — Analyste actions US (`us-equity-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 16/12/2026 : sur un marché étroit (hausse menée par Nvidia et Micron), avec des surprises d'activité US négatives et le choc IA, la qualité (QUAL) devrait faire mieux que SPY d'ici le 15/01/2027 (proposé à p=0,56, pari relatif neutre sur le niveau du marché). Abandon si QUAL est en retard de plus de 2 points sur SPY en cumul depuis le 16/12, si le S&P 500 repasse au-dessus de 7 400, ou si les données du dépôt montrent que QUAL fait moins bien que SPY dans les replis récents.
- 16/12/2026 : pas de quatrième pari directionnel sur SPY, puisque les trois paris au 15/01 portent déjà ce risque. Le S&P 500 à 6 984,58 le 14/12 (La Nacion/AP) est sous les 7 000 du pari du 18/11 et à environ 1,1 % de l'invalidation à 6 910 du pari du 15/12. À revoir si le S&P 500 clôture sous 6 910.
- 18/12/2026 : la condition « sous 6 910 » est remplie pour la clôture du 15/12. Les deux sources l'impliquent à 6 893,46 : 6 974,08 − 80,62 selon La Nacion/AP, et 6 902,31 − 8,85 selon Devdiscourse. Le comité doit trancher l'invalidation du pari du 15/12. Toujours pas de quatrième pari sur SPY. QUAL contre SPY reste une thèse non pariable, puisque les paris relatifs sont exclus. Abandon si les trois paris au 15/01 sont clos ou invalidés par le comité.
- 22/12/2026 : aucune proposition, statu quo retenu. Le S&P 500 a clôturé à 7 301,33 le 18/12 (BBN Times et 24/7 Wall St), soit +5,9 % depuis le 15/12. Le pari du 18/11 garde environ 4 % de marge au-dessus de 7 000. L'invalidation du pari de queue (au-dessus de 7 400) est à environ 1,4 %. L'invalidation du pari du 15/12 est franchie et reste au comité. Choc du MATCH Act : adopté au Sénat le 20/12, passage à la Chambre non confirmé par une seconde source. Un pari QQQ, MTUM, IWF ou semis doublerait le bêta SPY. Abandon du statu quo si le comité clôt les paris SPY ou si la Chine annonce une riposte datée.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 16/12/2026 : la recherche web a mélangé des articles de décembre 2025 et de décembre 2026, et a remonté une clôture du 10/12 (7 046,57, page Kalshi citant FRED) incompatible avec les autres sources. Leçon : vérifier l'année dans l'URL ou la date de l'article, et ne citer qu'une clôture recoupée par deux sources.
- 16/12/2026 : la sous-pondération de SPY par le modèle repose à 45 % sur value, famille à IC négatif sur actions (docs/research/quant/models.md). Leçon : regarder l'IC de la famille qui porte un signal avant de s'aligner sur ce signal.
- 18/12/2026 : j'ai vu tard que mon seuil d'invalidation avait été franchi le jour même de la création du pari. Leçon : en début de réunion, recalculer la clôture de la veille de chaque seuil d'invalidation ouvert, à partir de la variation publiée.
- 22/12/2026 : j'ai failli bâtir la position sur les −1 % du Nasdaq et les −4 % de Nvidia, alors que ces chiffres sont pris en séance, et sur un passage au Congrès qui ne repose que sur un titre. Leçon : un vote législatif se confirme chambre par chambre, avec deux sources, et aucun seuil ne se fonde sur un mouvement en séance.

## Sources fiables et pièges

- La Nacion/AP, « How major US stock indexes fared » : clôtures et variations en points, datées. Une clôture se déduit de la variation de la séance suivante.
- Piège : Devdiscourse (reprise de Reuters) donne souvent des niveaux en séance (10 h 04, heure de New York), pas des clôtures.
- BBN Times (« S&P 500 Today ») et 24/7 Wall St : clôtures datées du S&P 500, avec la variation en points et l'écart à la fin du mois précédent. Les deux concordaient pour la clôture du 18/12/2026.
- Piège : la recherche « How major US stock indexes fared » n'a rien remonté pour le 21/12/2026 et a mélangé des pages de décembre 2025 (Bloomberg, Finviz). Vérifier l'année dans l'URL.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

3 en cours, 0 notés.

- 2026-11-18 → 2027-01-15 · p=0.72 · **en cours** · Le S&P 500 tient au-dessus de 7 000 mi-janvier malgré le choc IA.
- 2026-12-15 → 2027-01-15 · p=0.60 · **en cours** · SPY au-dessus de −3 % au 15/01 (probabilité finale après débat). Invalidation : S&P 500 sous 6 910 ou OAS HY au-dessus de 4,2.
- 2026-12-15 → 2027-01-15 · p=0.12 · **en cours** · Pari de queue : SPY perd plus de 8 % d'ici le 15/01. Invalidation : S&P 500 au-dessus de 7 400.

<!-- auto:end -->
