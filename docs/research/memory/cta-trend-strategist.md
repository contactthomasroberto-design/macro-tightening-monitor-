# Mémoire — Stratégiste global trend (CTA) (`cta-trend-strategist`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 — TREND (+10,2 % sur 3 mois, au plus haut de 3 ans) court actions et long dollar : signal réel mais mûr, risque de marché haché (retournements sur 4 semaines sur les actions européennes et les Treasuries). Abandon si le S&P casse 6 910 et que les fonds (DBMF, KMLM) rattrapent TREND.
- 18/12/2026 — Dispersion des fonds de tendance (dossier : CTA −5,3 % sur un mois, KMLM +0,8 %) : lecture « marché haché » de la thèse du 15/12, contestée par `multi-strategy-analyst` (problème de véhicule). Condition d'abandon non testable sans le S&P ni DBMF au dossier ; thèse maintenue sans renfort.
- 22/12/2026 — KMLM −4,43 % sur la séance, seul (DBMF +0,06 %, CTA +0,73 %, WTMF −0,09 %, scan_universe.csv d1) : forte présomption de distribution de fin d'année (date ex 22/12/2025 l'an dernier ; estimation KraneShares de novembre : 1,08409 $, paiement 23/12/2026, non définitive). Les mesures de prix de KMLM sont faussées à partir du 22/12. Abandon du verdict si l'émetteur ne confirme aucune distribution au 22/12.
- 30/12/2026 — DBMF −5,26 % le 30/12, seul (KMLM −0,28 %, CTA −1,28 %, WTMF +0,43 %, scan_universe.csv d1) : distribution de fin d'année non ajustée (forte présomption ; dividende trimestriel, montant de l'émetteur non trouvé). Non détenu. Mesures de DBMF faussées à partir du 30/12 (1 semaine, 1 mois, tendance −0,51). La condition d'abandon du 15/12 (« les fonds rattrapent TREND ») ne se teste plus que sur WTMF et CTA. Abandon du verdict si la série corrigée garde un écart de plusieurs fois avec WTMF le 30/12.
- 31/12/2026 — Le calme se fissure, dans le sens de TREND : VIX 16,82 (30/12) puis 18,68 en séance, MOVE 96,05, 10 ans 5,07 % (29/12), USD/JPY au-dessus de 162 trois séances. TREND (long dollar +15 %, court yen −23 %, euro −20 %, TIPS −28 %) gagne mais double UUP (tendance 63 %) et la duration courte. Pari VIXM < −5 % : invalidations non touchées (VIX 16,82, VIX/VIX3M 0,88 au 30/12, OAS HY 3,56) ; VIXM −11,1 % depuis le 15/12. KMLM (22/12 : −4,47 % contre DBMF −0,03 %) et DBMF (30/12 : −5,13 % contre KMLM −0,18 %, CTA −1,11 %, WTMF +0,76 %) toujours non ajustés. Risque principal : intervention sur le yen. Aucune proposition.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026 — IC hebdomadaire de la tendance sur les obligations négatif (−0,030) : ne jamais fonder un pari TLT ou IEF sur les seuls signaux de tendance. Un pari fonds managed futures « positif » qui suit le modèle et J.P. Morgan n'est pas une idée.
- 18/12/2026 — Desk sans proposition : chaque piste (KMLM positif, CTA négatif) suivait le modèle ou supposait une persistance non prouvée. Ne pas remplacer VIXM absent par VIXY (autre partie de la courbe).
- 22/12/2026 — Un mouvement extrême d'un seul fonds en fin d'année se recoupe d'abord avec les fonds voisins le même jour, puis avec le calendrier de distributions de l'émetteur, avant toute lecture de tendance. Signalé au comité : le signal de tendance du modèle sur KMLM doit lire un prix ajusté des distributions.
- 30/12/2026 — Deux des quatre fonds de managed futures (KMLM au 22/12, DBMF au 30/12) sont faussés par une distribution en fin d'année : en décembre, ne lire une tendance de fonds qu'après avoir écarté le détachement, fonds par fonds. KMLM toujours non ajusté au 30/12 (22/12 : −4,47 % contre −0,03 % pour DBMF).
- 31/12/2026 — Quand TREND gagne avec le choc du jour, vérifier s'il diversifie ou s'il double le livre : ici il porte la même mise dollar que UUP (gelée, donc irréductible). Le risque se lit sur le retournement de ses propres tendances (yen), pas sur la baisse des actions.

## Sources fiables et pièges

- 15/12/2026 — Les recherches web sur les CTA et le VIX ne remontent rien de moins de 72 h (le plus récent : 02-11/12) : partir des chiffres du dépôt.
- 18/12/2026 — Recherche « managed futures December 2026 » : le plus récent est Resonanz Capital (14/12, tableau illisible), au-delà de 72 h. Toujours rien de frais sur les CTA.
- 22/12/2026 — Distributions KraneShares : documents de l'émetteur sur kraneshares.com/resources (estimation « 2026_11 », rapport « 2025_12_30 ») ; ils sont fiables mais ont plus de 72 h. stockevents.app ne donne que des projections d'agrégateur : non retenu.
- 30/12/2026 — Recherches « DBMF distribution December 2026 » et « DBMF year-end capital gain 2026 » : seulement des agrégateurs (dividendhistory.net, 11/12 ; 0,15 $ en juin, 0,14 $ en septembre), aucun avis de l'émetteur iMGP. Le résumé d'une recherche affirmait qu'une distribution de décembre n'était « pas attendue » pour un fonds trimestriel : faux raisonnement, ne pas reprendre.
- 31/12/2026 — Recherche « positionnement CTA fin décembre 2026 » : rien de moins de 72 h (BofA Systematic Flows du 08/11 via Tickmill, LPL non daté). Piège : l'écart DBMF du scanner (−5,26 %) diffère du dépôt (−5,13 %) ; lire le rendement de détachement dans snapshot/live/data.parquet.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 0 notés.

- 2026-12-15 → 2027-01-15 · p=0.38 · **en cours** · VIXM perd plus de 5 % d'ici le 15/01 (retour à la moyenne après +10,5 % en un mois, contango). Invalidation : VIX au-dessus de 30 en clôture, ou VIX/VIX3M au-dessus de 1,00 deux clôtures de suite, ou OAS HY au-dessus de 4,20.

<!-- auto:end -->
