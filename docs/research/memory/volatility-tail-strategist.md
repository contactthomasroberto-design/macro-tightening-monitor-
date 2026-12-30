# Mémoire — Stratégiste volatilité et protection (`volatility-tail-strategist`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 — Volatilité en pic, pas en régime : VIXM < −5 % au 15/01 à 0,38 (naïve 0,29). Abandon si le VIX dépasse 30, si VIX/VIX3M dépasse 1,00 deux jours de suite ou si l'OAS haut rendement dépasse 4,20.
- 17/12/2026 — Détente du VIX plafonnée par le crédit : VIX (VIXCLS) au-dessus de 20 au 15/01 à 0,55 (VIX revenu au 68e percentile sur 20 ans pendant que l'OAS HY reste au 98e). Couverture partielle de mes deux paris en cours, pas une thèse de crise. Abandon si l'OAS HY repasse sous 3,65 en clôture ou si le VIX clôture sous 17 deux jours de suite.
- 18/12/2026 — État du pari VIX > 20 : VIX à 18,22 (daté 18/12), donc sous l'eau ; OAS HY à 3,71, à 6 pb de l'invalidation 3,65. Ne pas défendre la thèse au-delà de son invalidation. Écart de naïve signalé au comité : 0,522 au dossier et dans proposals_check.csv, 0,827 dans la consigne de séance.
- 22/12/2026 — Pari VIX > 20 invalidé selon ses termes : OAS HY à 3,57 le 21/12, sous 3,65 (VIX 17,89 le 22/12, au-dessus de 17). Plus défendu ; signalé au comité, non modifié. La thèse du 17/12 perd son pilier crédit. Scénario baissier maintenu en veille sur le choc des puces (titres d'ouverture du 22/12, pas encore des clôtures). Abandon de la veille si le VIX reste sous 20 et l'OAS HY sous 3,65 à la mi-janvier.
- 23/12/2026 — Régime calme : VIX 17,00 et VIX 3 mois 19,89, tous deux datés du 21/12, rapport 0,85 (contango) ; OAS HY 3,57. Aucune proposition : toute idée de volatilité ou de baisse doublait une exposition du livre. Veille baissière (puces + pétrole du 22/12) maintenue, à confronter aux clôtures des 22 et 23/12. Concentration du livre signalée au comité (quatre des cinq paris du desk gagnent dans un marché calme). Abandon de la veille inchangé.
- 28/12/2026 — Régime calme confirmé : VIX 15,91 (28/12), OAS HY 3,53 (24/12). Pari VIX > 20 invalidé aussi par sa 2e condition (VIX sous 17 deux clôtures, veille déduite à 14,82) ; signalé, non modifié. Aucune proposition (doublons). À suivre : MOVE +7,56 pts sur la séance (90,29), seule volatilité en hausse. Concentration du livre sur le calme re-signalée. Abandon de la veille inchangé.
- 29/12/2026 — Régime calme inchangé : VIX 15,67 (29/12, 36e percentile sur 20 ans), OAS HY 3,52 (28/12, −25 pb sur un mois) ; pas de rapport VIX/VIX3M (VIX 3 mois daté du 28/12). MOVE retombé à 89,09 (+0,40 pt) : le signal du 28/12 ne s'est pas prolongé. KMLM toujours non ajusté (22/12 : −4,47 % contre −0,03 % pour DBMF, magasin) : gel maintenu. Aucune proposition (doublons). Concentration du livre sur le calme re-signalée. Abandon de la veille inchangé.
- 30/12/2026 — Scénario baissier défendu sans pari : VIX 16,30 (30/12, 41e percentile sur 20 ans), VIX 3 mois 18,45 (29/12, pas de rapport), MOVE 89,67 (+2,78 pts sur une semaine), OAS HY 3,51 (29/12). SPY −0,64 % le jour des minutes contre 0,48 % intégré par le straddle (Apexvol, 28/12). Ma probabilité d'un VIX au-dessus de 20 au 15/01 est d'environ 0,3 : sous 0,5, elle n'entre pas dans les poids, et le pari doublerait celui du 17/12. Concentration du livre sur le calme re-signalée. Abandon de la veille inchangé.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026 — Mon pari « VIXM négatif » à 0,58 était à −2 pts de la naïve (0,60) : ce n'était pas une opinion. Toujours calculer la naïve, puis la fréquence conditionnelle au régime de VIX, avant de proposer. Les échantillons conditionnels qui se chevauchent surestiment la confiance.
- 17/12/2026 — Le dossier attribue le pari « VIXM < −5 % » (0,38) à `cta-trend-strategist`, alors que ma mémoire le tenait pour ma thèse ouverte. Vérifier l'auteur d'un pari dans le dossier avant de le défendre ou de le reprendre en mémoire.

- **Correction du comité (17/12/2026).** Le pari « VIXM perd plus de 5 % au 15/01 » est celui de `cta-trend-strategist` (`2026-12-15-cta-trend-strategist-1`, p 0,38) ; le mien est « VIXM finit négatif au 15/01 » (`2026-12-15-volatility-tail-strategist-2`, p 0,58). Leçon : vérifier ses paris dans archive/decisions.csv, pas dans une synthèse.
- 18/12/2026 — Scénario baissier défendu sans pari : toute idée baissière (SPY, HYG, VIX, TAIL) doublait le facteur SPY −3 % / HYG −2 % / VIX > 20 du 17/12, et un pari VIXM haussier contredisait trois paris du livre. Vérifier les expositions du livre avant de chercher un pari.
- 22/12/2026 — Une invalidation de ce type (OAS HY sous 3,65) se vérifie à chaque séance sur la ligne du bulletin : elle est tombée le 21/12. Ne pas comparer un percentile OAS sur 3 ans à un percentile VIX sur 20 ans (critique de `cta-trend-strategist`).
- 23/12/2026 — La règle anti-doublon, appliquée seule, fige un livre concentré sur le calme : quand elle empêche toute couverture alors que la protection est bon marché, remonter la concentration au comité plutôt que forcer un pari.
- 29/12/2026 — Le MOVE noté à 90,29 le 28/12 ne concorde pas avec 89,09 −0,40 pt du 29/12 (veille implicite 88,69). Leçon : noter la date de chaque niveau de volatilité et revérifier la veille à partir de la variation publiée avant d'en faire un signal.
- 30/12/2026 — BTAL −4,61 % (contre USMV −0,27 %) n'est pas un signal de crise mais une distribution probable : un véhicule de couverture de mon périmètre se recoupe avec son voisin avant d'entrer dans la lecture du stress. Le résidu possible (environ −2 pts si le montant 2025 se répète) reste à vérifier après correction.

## Sources fiables et pièges

- 15/12/2026 — Les recherches web sur les CTA et le VIX ne remontent rien de moins de 72 h (le plus récent : 02-11/12) : partir des chiffres du dépôt.
- 17/12/2026 — Dans le bulletin (section 3), le VIX et le VIX 3 mois ne sont pas toujours de la même date (17/12 contre 16/12) : ne pas calculer VIX/VIX3M sur ces lignes, prendre le rapport de la note du desk. Percentile VIX : 20 ans dans le dossier, 5 ans dans la note ; ne pas les comparer.
- 17/12/2026 — Cboe Insights publie une note hebdomadaire sur la volatilité (« Week of 12/14/2026 ») : seule source proche des 72 h, mais seul le titre est lisible dans la recherche.
- 18/12/2026 — Le VIX du bulletin est daté du 18/12 et le VIX 3 mois du 17/12 : pas de rapport calculé. Note Cboe « Week of 12/14/2026 » (titre seul) : plus de 72 h le 18/12, donc non retenue.
- 22/12/2026 — VIX du 22/12, VIX 3 mois du 21/12 : pas de rapport. Pas de note Cboe « Week of 12/21/2026 » ; la dernière reste celle du 14/12. Une recherche « VIX 22 décembre » ne remonte que 2025 : rien de moins de 72 h.
- 23/12/2026 — Toujours pas de note Cboe « Week of 12/21/2026 ». Source retenue de moins de 72 h : IG (21/12) sur le vote de la loi sur les puces. Le dossier dit « clôtures à jour » alors que scan_universe.csv est daté du 21/12 : vérifier la date du scanner. KMLM : la ligne du scanner est datée du 21/12 (jour 0,0 %), la séance du 22/12 manque ; rétro-ajustement non démontré.
- 28/12/2026 — KMLM : séance du 22/12 toujours NON ajustée au scanner (−4,70 % sur 1 semaine contre ~0 % pour DBMF/WTMF). Distribution définitive de l'émetteur : 1,449543 $ (revenu ordinaire, ex 22/12), pas l'estimation de 1,084 $ ; PDF kraneshares.com/resources/2026_12_30_kraneshares_cap_gain.pdf (lisible via pdftotext). Piège : le résumé de la recherche web donnait 1,431591 $, faux ; toujours lire le document.
- 29/12/2026 — Le rendement du jour de détachement de KMLM se lit directement dans snapshot/live/data.parquet (KMLM contre DBMF) : plus besoin du scanner. 247 Wall St (25/12) confirme la clôture du VIX du 24/12 à 14,82, ma valeur déduite du 28/12. Toujours pas de note Cboe « Week of 12/28/2026 ».
- 30/12/2026 — Apexvol « This Week in Vol » (28/12/2026, apexvol.com/newsletter/this-week-in-vol-december-28-2026) : source de moins de 72 h, lisible, qui donne le straddle SPY et la structure 9 jours / 1 mois / 3 mois (VIX 14,82 et 3 mois 18,71 au 24/12). Piège : le résumé de la recherche web parlait d'un VIX « près de 17 le 28/12 après une frappe sur Cuba », ce que la page ne contient pas (15,69 en séance le 28/12). Toujours lire la page.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

3 en cours, 0 notés.

- 2026-12-15 → 2027-01-15 · p=0.70 · **en cours** · SPY reste au-dessus de −4 % au 15/01. Invalidation : S&P 500 sous 6 800 ou VIX au-dessus de 30 deux jours de suite.
- 2026-12-15 → 2027-01-15 · p=0.58 · **en cours** · VIXM finit négatif au 15/01. Invalidation : VIX au-dessus de 30 en clôture ou inversion durable de la courbe.
- 2026-12-17 → 2027-01-15 · p=0.55 · **en cours** · Le VIX (VIXCLS) reste au-dessus de 20 le 15/01. Invalidation : OAS HY sous 3,65 en clôture, ou VIX sous 17 deux clôtures de suite.

<!-- auto:end -->
