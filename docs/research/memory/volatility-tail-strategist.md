# Mémoire — Stratégiste volatilité et protection (`volatility-tail-strategist`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 — Volatilité en pic, pas en régime : VIXM < −5 % au 15/01 à 0,38 (naïve 0,29). Abandon si le VIX dépasse 30, si VIX/VIX3M dépasse 1,00 deux jours de suite ou si l'OAS haut rendement dépasse 4,20.
- 17/12/2026 — Détente du VIX plafonnée par le crédit : VIX (VIXCLS) au-dessus de 20 au 15/01 à 0,55 (VIX revenu au 68e percentile sur 20 ans pendant que l'OAS HY reste au 98e). Couverture partielle de mes deux paris en cours, pas une thèse de crise. Abandon si l'OAS HY repasse sous 3,65 en clôture ou si le VIX clôture sous 17 deux jours de suite.
- 18/12/2026 — État du pari VIX > 20 : VIX à 18,22 (daté 18/12), donc sous l'eau ; OAS HY à 3,71, à 6 pb de l'invalidation 3,65. Ne pas défendre la thèse au-delà de son invalidation. Écart de naïve signalé au comité : 0,522 au dossier et dans proposals_check.csv, 0,827 dans la consigne de séance.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026 — Mon pari « VIXM négatif » à 0,58 était à −2 pts de la naïve (0,60) : ce n'était pas une opinion. Toujours calculer la naïve, puis la fréquence conditionnelle au régime de VIX, avant de proposer. Les échantillons conditionnels qui se chevauchent surestiment la confiance.
- 17/12/2026 — Le dossier attribue le pari « VIXM < −5 % » (0,38) à `cta-trend-strategist`, alors que ma mémoire le tenait pour ma thèse ouverte. Vérifier l'auteur d'un pari dans le dossier avant de le défendre ou de le reprendre en mémoire.

- **Correction du comité (17/12/2026).** Le pari « VIXM perd plus de 5 % au 15/01 » est celui de `cta-trend-strategist` (`2026-12-15-cta-trend-strategist-1`, p 0,38) ; le mien est « VIXM finit négatif au 15/01 » (`2026-12-15-volatility-tail-strategist-2`, p 0,58). Leçon : vérifier ses paris dans archive/decisions.csv, pas dans une synthèse.
- 18/12/2026 — Scénario baissier défendu sans pari : toute idée baissière (SPY, HYG, VIX, TAIL) doublait le facteur SPY −3 % / HYG −2 % / VIX > 20 du 17/12, et un pari VIXM haussier contredisait trois paris du livre. Vérifier les expositions du livre avant de chercher un pari.

## Sources fiables et pièges

- 15/12/2026 — Les recherches web sur les CTA et le VIX ne remontent rien de moins de 72 h (le plus récent : 02-11/12) : partir des chiffres du dépôt.
- 17/12/2026 — Dans le bulletin (section 3), le VIX et le VIX 3 mois ne sont pas toujours de la même date (17/12 contre 16/12) : ne pas calculer VIX/VIX3M sur ces lignes, prendre le rapport de la note du desk. Percentile VIX : 20 ans dans le dossier, 5 ans dans la note ; ne pas les comparer.
- 17/12/2026 — Cboe Insights publie une note hebdomadaire sur la volatilité (« Week of 12/14/2026 ») : seule source proche des 72 h, mais seul le titre est lisible dans la recherche.
- 18/12/2026 — Le VIX du bulletin est daté du 18/12 et le VIX 3 mois du 17/12 : pas de rapport calculé. Note Cboe « Week of 12/14/2026 » (titre seul) : plus de 72 h le 18/12, donc non retenue.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

3 en cours, 0 notés.

- 2026-12-15 → 2027-01-15 · p=0.70 · **en cours** · SPY reste au-dessus de −4 % au 15/01. Invalidation : S&P 500 sous 6 800 ou VIX au-dessus de 30 deux jours de suite.
- 2026-12-15 → 2027-01-15 · p=0.58 · **en cours** · VIXM finit négatif au 15/01. Invalidation : VIX au-dessus de 30 en clôture ou inversion durable de la courbe.
- 2026-12-17 → 2027-01-15 · p=0.55 · **en cours** · Le VIX (VIXCLS) reste au-dessus de 20 le 15/01. Invalidation : OAS HY sous 3,65 en clôture, ou VIX sous 17 deux clôtures de suite.

<!-- auto:end -->
