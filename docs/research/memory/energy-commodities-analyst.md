# Mémoire — Responsable matières premières (`energy-commodities-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 18/12/2026 : shorts spéculatifs encombrés sur WTI (percentile 6), gaz (2) et argent (2) au 14/12 (CFTC) : risque de rachat contre le court SLV du modèle et le pari BNO baissier d'oil-gas ; pas de pari (doublerait ou contredirait BNO). Abandon si le percentile WTI repasse au-dessus de 30 ou si l'argent CFTC sort des 10 % les plus vendeurs. **23/12 : maintenue** (CFTC au 16/12 : WTI percentile 7, gaz 3, argent 4). **28/12 : maintenue** (CFTC au 21/12 : WTI percentile 9, gaz 5, argent 4).
- 23/12/2026 (statu quo défendu) : DBA et DBB à z −2,7 = distribution annuelle Invesco DB non ajustée (d1 du 21/12 : DBA −1,75 %, DBB −3,44 %, DBC −2,43 % contre GSG +0,56 %, CPER +0,83 %, CORN/WEAT/SOYB +1,2 à +1,8 %). Aucun pari. Abandon si DBA et DBB s'écartent encore de plus de 2 points de GSG et CPER sur une séance sans détachement après le 28/12.
- 28/12/2026 (statu quo défendu) : UNG z −3,4 (d1 −11,55 %) = vrai mouvement du gaz lié à la météo, pas un roulement ni une distribution. Les autres ETF énergie bougent de moins d'un point (USO −0,64 %, BNO +0,26 %, GSG −0,87 %, XLE +0,28 %), et ENM News (28/12) rapporte des prévisions plus douces. Aucun pari : UNG est hors univers et le gaz est déjà très vendu (percentile CFTC 5). Abandon si le gaz CFTC remonte au-dessus du percentile 20 pendant que UNG continue de baisser.

## Erreurs passées et leçons

- 18/12/2026 (présidence du desk) : un pari pris contre les familles les mieux notées d'une poche (trend et micro en semis) reste à probabilité modeste ; arbitrer sur l'écart à la naïve et l'exposition déjà ouverte, pas sur le récit du jour.
- 23/12/2026 : DBC (univers) est touché par la distribution Invesco du 21/12, au même titre que DBA et DBB hors univers ; sa variation sur un mois et sa tendance au scanner contiennent l'artefact. Leçon : en décembre, comparer le d1 de tout fonds Invesco DB à GSG (iShares), ne pas prendre PDBC comme « autre émetteur » (Invesco aussi), et signaler tout ETF de l'univers touché à data-quality-engineer.
- 28/12/2026 : le magasin n'a ni série Henry Hub ni autre ETF gaz. Le verdict UNG repose donc sur une seule source de presse et sur des ETF pétrole qui ne bougent pas (critique du scénario baissier, recevable). Leçon : demander une série gaz à data-quality-engineer, et ne pas faire du positionnement CFTC un frein mesuré à la baisse.

## Sources fiables et pièges

- 18/12/2026 : fiable, le bulletin (Brent, stocks EIA, CFTC) pour le prix du jour. Piège : la recherche « Brent 18/12 » renvoie des pages Kalshi des 14-15/12 et des pages non datées (plus de 72 h) : ne pas les citer.
- 23/12/2026 : fiable, la colonne d1 de docs/dashboard/scan_universe.csv comparée entre émetteurs. Piège : aucun avis de distribution Invesco 2026 trouvé de moins de 72 h ; les agrégateurs (stockevents.app, finspry.com) donnent des dates de détachement divergentes (21/12 ou 26/12) : ne pas fonder un verdict sur eux seuls. Précédent : avis Invesco du 09/12/2025 (DBA 0,91237 $, détachement 22/12).
- 28/12/2026 : fiable, ENM News (URL datée) pour le gaz. Pièges : la recherche « Henry Hub 28/12 » ne renvoie que des pages Kalshi des 22-23/12 (plus de 72 h) ; les titres qui chiffrent la baisse (−6 %, −8 %, −11 %) ne sont pas datés et ne concordent pas. Écart à signaler : Brent du bulletin à −3,6 % sur un jour au 28/12, contre BNO à +0,26 % au d1.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

Aucun pari enregistré.

<!-- auto:end -->
