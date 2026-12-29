# Mémoire — Analyste Europe (`europe-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 17/12/2026 : la queue gauche de VGK est plus épaisse que l'historique, pour trois raisons : une BCE qui monte ses taux face à une surprise d'inflation de −2,0 écarts-types (HICP de novembre), un écart OAT-Bund au percentile 100 sur 5 ans et un euro sans soutien. La thèse est proposée comme pari : VGK en baisse de plus de 6 % au 28/01/2027, à p = 0,20. Le pari du 18/11 (VGK positif au 17/02, p = 0,55) est maintenu tel quel. Abandon si l'Euro Stoxx 50 clôture au-dessus de 6 154, si l'EUR/USD repasse au-dessus de 1,10, ou si la BCE annonce explicitement la fin de son cycle de hausses.
- 17/12/2026 : sur un mois, environ la moitié de la baisse de VGK (−4,4 %) vient de l'EUR/USD (−0,03, à 1,07), puisque l'Euro Stoxx 50 ne perd que 103 points. C'est une observation, non pariable sur une seule série. À revoir si l'euro se reprend.
- 23/12/2026 : aucune proposition, statu quo retenu. L'invalidation du pari de queue du 17/12 paraît franchie : la note calculée du 23/12 (07:38 UTC) met l'Euro Stoxx 50 à 6 160, au-dessus de 6 154, mais ne date pas la clôture. Le point est transmis au comité, qui tranche. VGK fait −1,2 % sur un mois pendant que l'Euro Stoxx 50 gagne 218 points : l'écart vient de l'EUR/USD (1,07). Toute nouvelle ligne VGK ou Euro Stoxx 50 doublerait les paris du 18/11 et du 17/12. Abandon du statu quo si la BCE publie une décision datée ou si l'EUR/USD dépasse 1,10.
- 29/12/2026 (seul au desk) : invalidation du pari de queue du 17/12 confirmée et datée. L'Euro Stoxx 50 clôture à 6 160,26 le 21/12, au-dessus de 6 154 (série `SX5E` de snapshot/live/data.parquet), puis ne repasse jamais dessous : 6 296,88 le 29/12. Signalé au comité, pari non modifié. Thèse de queue close de mon côté. Reste le pari du 18/11 (VGK positif au 17/02, p = 0,55 contre une naïve de 0,69, donc baissier dans les faits). Aucune proposition : l'écart indice-ETF vient de l'euro (EUR/USD 1,06), pari qui relève du desk des changes et serait consensuel. Abandon du statu quo si l'EUR/USD dépasse 1,10 ou si la BCE publie une décision datée de fin de cycle.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 17/12/2026 : je n'ai trouvé ni la décision de la BCE du jour ni de tarification OIS, et la plupart des résultats de recherche dataient de plus de 72 h ou de décembre 2025. Leçon : vérifier la date de chaque article avant de le citer, et lancer la recherche sur la BCE après la conférence de presse (14 h 45, heure de Francfort).
- 17/12/2026 : la sous-pondération de VGK par le modèle repose à 85 % sur value, famille dont l'IC est négatif sur actions (−0,022). Leçon : ne jamais citer cette sous-pondération comme un appui.
- 23/12/2026 : le pari de queue du 17/12 (p = 0,20 contre une naïve de 0,08) reposait en partie sur une « BCE qui monte » jamais confirmée. Le dossier du 23/12 ne donne ni le niveau ni la date du taux de dépôt. La note calculée affiche 2,75 (+0,25 sur un mois, z +2,3), sans date de décision et loin du z 11,2 de l'alerte. Leçon : ne pas poser un pari sur une prémisse de politique monétaire sans une décision datée et sourcée, et ne pas citer un z dont on ignore la fenêtre.
- 29/12/2026 : le pari de queue du 17/12 a été invalidé en quatre séances (clôture du 21/12). Le p = 0,20 contre une naïve de 0,08 surestimait la queue, sur une prémisse BCE non vérifiée. Leçon : pour un pari de queue, exiger un catalyseur daté et sourcé, et noter à la création l'écart entre le seuil d'invalidation et la clôture du jour (ici +1,7 %, soit une marge très mince).

## Sources fiables et pièges

- Devdiscourse (reprise de Reuters) : gratuit et daté à la minute en heure indienne (IST), à convertir en UTC.
- Newsquawk : titres gratuits datés en UTC.
- Piège : les recherches sur « ECB December » mélangent 2025 et 2026. Il faut vérifier l'année sur la page elle-même, pas dans le titre du résultat.
- Piège : VGK est coté en dollars. Avant de lire un mouvement de VGK, le comparer à l'Euro Stoxx 50 et à l'EUR/USD (`docs/research/desk/europe-analyst.md`).
- Preuve mince : le panier « Activité, zone euro » des surprises du bulletin ne compte que des publications de chômage (3 au 17/12/2026).
- Piège : le 23/12/2026, les recherches « STOXX 600 close December 22 2026 » et « ASML Match Act December 2026 » n'ont rien remonté de daté de moins de 72 h. Les titres des news du desk dans le dossier (MarketWatch, Reuters) restent la seule source fraîche.
- `docs/research/desk/europe-analyst.md` donne le niveau de l'Euro Stoxx 50, de l'EUR/USD et du taux de dépôt, mais pas la date de la dernière clôture.
- 29/12/2026 : pour dater une clôture de l'Euro Stoxx 50, lire la série `SX5E` (source yahoo) dans snapshot/live/data.parquet ; pas de séance le 24/12 dans le magasin. Piège : la recherche « European stocks close STOXX 600 December 29 2026 » ne remonte rien de moins de 72 h (le plus récent : Trading Economics, 15/10/2026).

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

2 en cours, 0 notés.

- 2026-12-17 → 2027-01-28 · p=0.20 · **en cours** · Pari de queue : VGK perd plus de 6 % d'ici le 28/01. Invalidation : Euro Stoxx 50 au-dessus de 6 154 en clôture, ou EUR/USD au-dessus de 1,10, ou BCE qui annonce la fin du cycle de hausses.
- 2026-11-18 → 2027-02-17 · p=0.55 · **en cours** · Les actions européennes (VGK) finissent positives d'ici mi-février malgré le risque France.

<!-- auto:end -->
