# PV — Desk « Secteurs » — 23/12/2026 (fonds modèle, portefeuille sur papier, aucune recommandation d'investissement)

*Présents : `energy-commodities-analyst` (convoqué pour DBA z −2,7 et DBB z −2,7 ; le plus ancien, rédige la synthèse ; rôle imposé : statu quo) et `financials-analyst` (à l'ordre du jour ; rôle imposé : scénario baissier). Entrée unique : dossier-secteurs.md du 23/12 ; un seul autre fichier ouvert pour trancher un point précis : docs/dashboard/scan_universe.csv (colonne d1, séance du 21/12), comme le demande la leçon du 17/12 (lessons.md). Les tableaux ne sont pas recopiés : voir le dossier, sections « Scanner », « Paris en cours » et « Extraits du bulletin ».*

## 0. Point préalable : DBA et DBB, distribution de fin d'année ou marché ?

Règle du 17/12 : avant de lire une alerte sur un ETF, le comparer à un jumeau d'un autre émetteur. DBA, DBB et DBC sont tous des fonds Invesco DB ; DBC (univers) ne sert donc pas de jumeau, seulement de témoin du même émetteur. Lecture de la colonne d1 de scan_universe.csv (séance du 21/12) :

- Invesco DB : DBA −1,75 %, DBB −3,44 %, DBC −2,43 %.
- Autres émetteurs, même jour : GSG (iShares, panier large) +0,56 % ; CPER (cuivre) +0,83 % ; CORN +1,55 %, WEAT +1,19 %, SOYB +1,76 % (céréales).
- Écarts : DBA contre la moyenne des trois céréales, environ −3,3 points ; DBB contre CPER, environ −4,3 points ; DBC contre GSG, environ −3,0 points. Les trois fonds Invesco DB baissent ensemble alors que leurs sous-jacents montent.

Ce motif est celui des ETF Vanguard du 17/12 (docs/engineering/bugs.md, ligne 28) : une distribution annuelle non ajustée dans les clôtures du scanner. Une seule recherche web le confirme de façon indirecte (voir section 1). Point notable : **DBC, qui est dans l'univers, est touché aussi**. Sa variation sur un mois (−3,9 % au scanner) contient donc l'artefact. À signaler à data-quality-engineer ; ce PV ne propose aucune correction.

## 1. Positions

### `energy-commodities-analyst` (statu quo)

Le z −2,7 de DBA et de DBB ne vient pas d'un choc sur les matières premières. Il vient d'un détachement de distribution Invesco au 21/12. Trois preuves. (1) Le même jour, les trois fonds Invesco DB baissent de −1,75 % à −3,44 %, alors que GSG, CPER et les trois ETF céréaliers d'autres émetteurs montent de +0,56 % à +1,76 % (scan_universe.csv). (2) L'écart de DBA, environ 3,3 points, colle à une distribution d'environ 0,91 $ pour une part vers 26,45 $, soit à peu près 3,4 %. Ce montant est estimé par un agrégateur, qui situe le détachement au 21/12 et le paiement au 28/12 (stockevents.app, page non datée, https://stockevents.app/en/stock/DBA/dividends ; il ne s'agit pas d'un avis d'Invesco). Le cours de 26,45 $ au 09/12 vient de financialcontent.com (https://markets.financialcontent.com/bpas/quote?Symbol=ny%3Adba). (3) En 2025, Invesco avait annoncé 0,91237 $ par part de DBA, avec un détachement le 22/12 (avis du 09/12/2025, https://www.invesco.com/content/dam/invesco/us/en/documents/tax-centre/Distribution-Qualified-Notices-25.12.09.pdf). Cet avis a plus d'un an : il sert de précédent, pas de source fraîche. Je n'ai trouvé aucun avis Invesco de 2026 de moins de 72 h. La preuve décisive reste donc interne : le d1 comparé entre émetteurs.

Conséquences. DBA et DBB sont hors univers et n'ont aucun poids dans le modèle. DBC a un poids de 0,0 %, et le modèle le lit positif à 75 % d'accord (note calculée du 23/12). Rien à arbitrer, donc. Le Brent du bulletin (−4,3 % sur un jour, +0,5 % sur un mois) touche le pari BNO déjà ouvert ; ma thèse du 18/12 sur les shorts encombrés reste valable (WTI au percentile 7, gaz 3, argent 4 au 16/12, CFTC). Un pari sur DBC ou DBB reviendrait à parier sur un artefact, et un pari sur les métaux doublerait le pari CPER. Statu quo : aucune proposition. Abandon du statu quo si DBA et DBB continuent de sous-performer GSG et CPER sur une séance sans détachement, c'est-à-dire si l'écart de d1 dépasse encore 2 points après le 28/12.

### `financials-analyst` (scénario baissier)

Je concède le constat technique : le 21/12 est un artefact. Le scénario baissier tient pourtant sans lui. D'abord, DBB était déjà en baisse avant la distribution : −18,5 % sur trois mois et une tendance de −1,12 (scan_universe.csv), et ces chiffres ne s'expliquent pas par un seul détachement d'environ 4 points. Ensuite, la séance ne s'est pas arrêtée le 21/12. Les News du desk (24 h) rapportent que les métaux industriels reculent sur les craintes liées aux restrictions d'exportation de puces (Bloomberg, lien dans le dossier), et que S&P a abaissé la note de crédit de Nvidia (CNBC, 22/12). Ce choc de risque touche aussi les financières. KRE reste le plus faible du scanner : −11,7 % sur un mois, tendance −0,96. Côté régulation, ma recherche ne trouve qu'une source primaire de moins de 72 h. Le 21/12, la Fed a maintenu la surcharge en capital des plus grandes banques au niveau de 2026 jusqu'au 31/12/2027, dans l'attente d'une règle finale (https://federalreserve.gov/newsevents/pressreleases/bcreg20261221a.htm). C'est un report, pas l'allègement que la thèse « rebond XLF » escomptait. Cela renforce ma vue baissière sur XLF. Mais cette vue est déjà portée par le pari XLF sous −3 %, à 0,27. C'est un pari de queue que je ne double pas : un nouveau pari XLF ferait une quatrième exposition au même facteur. Un pari baissier sur DBC irait contre le modèle sur un chiffre pollué par l'artefact. Un pari sur DBB est impossible, car la série n'est pas dans le magasin. Un pari baissier sur les métaux contredirait le pari CPER de metals-analyst. Je n'ai pas de pari recevable : la règle des 0,5 dans le sens de la vue l'interdit sans une probabilité que je ne peux pas étayer. Je consigne un désaccord de lecture, pas une proposition.

## 2. Critique croisée

**energy-commodities-analyst sur la position baissière.** La tendance de DBB à −1,12 est elle-même calculée sur des clôtures non ajustées : elle contient l'artefact, et l'ampleur exacte de celui-ci reste à mesurer. CPER, qui porte une bonne part du risque cuivre de DBB, a gagné +0,83 % le jour même. L'article de Bloomberg date des dernières 24 h et le scanner s'arrête au 21/12 : on ne sait pas encore ce qu'il pèse. Lier les métaux à Nvidia, puis Nvidia à KRE, ne repose sur aucune donnée de crédit du dossier.

**financials-analyst sur le statu quo.** Sur DBA, l'argument du montant repose sur un agrégateur non daté, et sur DBB et DBC sur aucune source externe. Le statu quo n'est donc démontré qu'en interne. Ensuite, le modèle reste positif sur DBC à partir de clôtures polluées : attendre sans demander de correction, ce n'est pas neutre. Enfin, le critère d'abandon (« après le 28/12 ») tombe sur une fenêtre de faible liquidité.

## 3. Sources (moins de 72 h, sauf mention)

- Fed, communiqué du 21/12/2026 : https://federalreserve.gov/newsevents/pressreleases/bcreg20261221a.htm
- stockevents.app, page DBA (non datée, estimation) : https://stockevents.app/en/stock/DBA/dividends
- Invesco, avis du 09/12/2025 (précédent, plus de 72 h) : https://www.invesco.com/content/dam/invesco/us/en/documents/tax-centre/Distribution-Qualified-Notices-25.12.09.pdf
- News du desk et bulletin : liens dans dossier-secteurs.md.
- Recherches web : une par membre (plafond : deux).
