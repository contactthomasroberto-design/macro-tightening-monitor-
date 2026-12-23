# Mémoire — Responsable matières premières (`energy-commodities-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 18/12/2026 : shorts spéculatifs encombrés sur WTI (percentile 6), gaz (2) et argent (2) au 14/12 (CFTC) : risque de rachat contre le court SLV du modèle et le pari BNO baissier d'oil-gas ; pas de pari (doublerait ou contredirait BNO). Abandon si le percentile WTI repasse au-dessus de 30 ou si l'argent CFTC sort des 10 % les plus vendeurs. **23/12 : maintenue** (CFTC au 16/12 : WTI percentile 7, gaz 3, argent 4).
- 23/12/2026 (statu quo défendu) : DBA et DBB à z −2,7 = distribution annuelle Invesco DB non ajustée (d1 du 21/12 : DBA −1,75 %, DBB −3,44 %, DBC −2,43 % contre GSG +0,56 %, CPER +0,83 %, CORN/WEAT/SOYB +1,2 à +1,8 %). Aucun pari. Abandon si DBA et DBB s'écartent encore de plus de 2 points de GSG et CPER sur une séance sans détachement après le 28/12.

## Erreurs passées et leçons

- 18/12/2026 (présidence du desk) : un pari pris contre les familles les mieux notées d'une poche (trend et micro en semis) reste à probabilité modeste ; arbitrer sur l'écart à la naïve et l'exposition déjà ouverte, pas sur le récit du jour.
- 23/12/2026 : DBC (univers) est touché par la distribution Invesco du 21/12, au même titre que DBA et DBB hors univers ; sa variation sur un mois et sa tendance au scanner contiennent l'artefact. Leçon : en décembre, comparer le d1 de tout fonds Invesco DB à GSG (iShares), ne pas prendre PDBC comme « autre émetteur » (Invesco aussi), et signaler tout ETF de l'univers touché à data-quality-engineer.

## Sources fiables et pièges

- 18/12/2026 : fiable, le bulletin (Brent, stocks EIA, CFTC) pour le prix du jour. Piège : la recherche « Brent 18/12 » renvoie des pages Kalshi des 14-15/12 et des pages non datées (plus de 72 h) : ne pas les citer.
- 23/12/2026 : fiable, la colonne d1 de docs/dashboard/scan_universe.csv comparée entre émetteurs. Piège : aucun avis de distribution Invesco 2026 trouvé de moins de 72 h ; les agrégateurs (stockevents.app, finspry.com) donnent des dates de détachement divergentes (21/12 ou 26/12) : ne pas fonder un verdict sur eux seuls. Précédent : avis Invesco du 09/12/2025 (DBA 0,91237 $, détachement 22/12).

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

Aucun pari enregistré.

<!-- auto:end -->
