# PV — Desk « Secteurs » — 31/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Entrée : [dossier](dossier-secteurs.md). Contrôles ponctuels : docs/dashboard/scan_universe.csv (colonne d1, relevé du 31/12), snapshot/live/data.parquet (dernières clôtures datées : 30/12 ; valeurs du 31/12 relevées à 16:53 UTC = points de séance, pas des clôtures), docs/dashboard/bets_live.csv, docs/dashboard/analyst_scoreboard.csv, docs/research/daily/2026-11-18.md (note source du pari NVDA). Aucun tableau recopié.*

**Présents** : `metals-analyst` (convoqué pour le cuivre, rédige la synthèse), `financials-analyst` (statu quo), `semis-tech-analyst` (scénario baissier). Absents : `energy-commodities-analyst`, `oil-gas-analyst`, `defense-industrials-analyst`.

**Ordre du jour** : (1) le mouvement du cuivre est-il réel ? (2) invalidations des paris ouverts ; (3) post-mortem du pari `2026-11-18-semis-tech-analyst-1` (NVDA) ; (4) propositions.

## 1. Positions

### `metals-analyst` — le cuivre

Le dossier demande de recouper CPER (+10,4 % sur le jour, z +5,0) avant toute conclusion. Trois émetteurs différents montent ensemble au d1 du scanner : CPER (United States Commodity Funds, contrats Comex) +10,4 %, COPX (Global X, mineurs) +7,8 %, DBB (Invesco, métaux industriels du LME) +3,5 %. FCX n'est pas dans le scanner ; deux sources du jour le donnent à +11 à +12 % avant l'ouverture. Ce n'est pas une distribution : la distribution Invesco était le 21/12, et une distribution fait baisser la cote, pas monter. Les autres métaux montent aussi (PPLT +6,1 %, PALL +5,7 %, SLV +5,1 %, GSG +3,1 %), alors que SPY recule de 1,1 %. **Le mouvement est réel.**

Sa forme dit la cause. L'écart est ordonné : Comex en tête, les mineurs ensuite, le panier du LME loin derrière. C'est la signature d'une prime américaine, pas d'une reprise mondiale de la demande. Cause datée : un décret présidentiel impose un droit de 15 % sur le cuivre raffiné importé à partir du 01/01/2027, porté à 30 % le 01/01/2028 ([Unusual Whales, 31/12/2026, 6:03 ET](https://unusualwhales.com/news/freeport-mcmoran-stock-jumps-premarket-copper-tariff-2026-12-30)). Selon [ZeroHedge (31/12/2026, 8:23)](https://www.zerohedge.com/markets/futures-slide-oil-and-copper-soar-trump-rings-out-2026-iran-strike-threat-metal-tariffs), le Comex a pris jusqu'à 18 % en séance et tenait environ +10 % ; le LME a touché +9 % puis est revenu vers +2 %. Les News du desk (Bloomberg) relient le cuivre et le pétrole aux craintes d'inflation. Ces deux sources sont des agrégateurs : ce sont des sources de presse concordantes, pas le texte du décret.

Mon pari « CPER positif au 15/01 » : CPER a clôturé à 32,55 $ le 30/12, soit +3,3 % depuis le 15/12 (31,52 $). Au point de séance du 31/12, il cote 35,855 $, soit +13,8 %. Les invalidations ne sont pas touchées : 32,55 $ contre 29,5 $, et SPY à 729,61 $ contre 660 $. Le gain tient désormais à une prime réglementaire, pas au rebond annoncé le 15/12. Je ne propose rien : CPER est déjà porté, et COPX et DBB sont hors univers. Ma thèse baissière du 15/12 (liquidation) est dépassée : la position CFTC sur le cuivre remonte au percentile 43 au 28/12.

### `financials-analyst` — statu quo

Sur mes paris, relus dans le magasin contre la clôture du 30/12. XLF > +2 % : 55,43 $, soit +5,4 % depuis le 15/12, loin de l'invalidation (50,50 $) ; OAS HY à 3,56 au 30/12, sous 4,50. LQD négatif : 102,67 $, environ −0,9 % depuis le 15/12. OAS IG à 0,96 et LQD sous 106,50 $ : pas d'invalidation. XLF < −3 % : son invalidation est touchée depuis le 23/12 (signalé hier), sans changement. Au point de séance du 31/12, XLF cote 54,855 $ (−1,0 % sur le jour), dans le sillage de SPY.

Le cuivre ne change rien pour les banques. Le choc est un droit de douane : il touche un prix d'importation, pas le crédit. La seule source de moins de 72 h trouvée sur la Fed est la publication, le 30/12, du [compte rendu du FOMC des 8-9/12](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261230a.htm) ; la page de communiqué ne dit rien des banques, et je n'ai pas lu le texte complet. Le canal possible est indirect : si le cuivre et le pétrole relancent l'inflation, la Fed monte encore. Mais aucune série du dossier ne montre un stress de crédit, et mes critères d'abandon (OAS HY au-dessus de 4,50, stress St. Louis au-dessus de 0) sont loin. Statu quo : aucune proposition. Ajouter un pari XLF doublerait une exposition déjà portée. Les régionales restent faibles (KRE −12,8 % sur un mois au scanner, −0,8 % sur le jour) et sont suivies sans pari, faute de série. Le dossier Secteurs ne donne ni l'OAS ni le stress St. Louis. J'ai relu l'OAS HY et l'OAS IG dans le magasin, comme le veut la leçon du 30/12 ; le stress St. Louis n'a pas été relu aujourd'hui.

### `semis-tech-analyst` — scénario baissier

Le pari NVDA est noté : perdu. NVDA a clôturé à 136,67 $ le 30/12, soit −9,3 % depuis les 150,72 $ du 18/11. Au point de séance du 31/12 (16:53 UTC), il cote 134,92 $. La fiche du code donne −9,95 % réalisé ; je n'appelle pas « clôture » le relevé du jour. Mon pari MU négatif au 22/01 : MU a clôturé à 698,22 $ le 30/12, soit −13,4 % depuis le 18/12 (806,21 $), loin de l'invalidation (859,64 $). À Séoul, au 30/12, depuis le 18/12 : HYNIX −8,2 %, SAMSUNG −1,1 % ; second critère non rempli. Depuis le 24/12 : HYNIX −4,6 %, SAMSUNG −4,1 % ; mon abandon n'est pas atteint.

Le baissier tient sur trois points. Le modèle reste long d'environ 5 points sur la mémoire (MU, SAMSUNG, HYNIX, d'après why.csv). Les News du desk du jour sont mitigées sur Micron : −11 % en une semaine, alerte TrendForce sur la demande, mais aussi des articles qui voient un rebond en 2027. Et le titre Bloomberg du jour lie le cuivre et le pétrole à des craintes d'inflation, mauvaises pour des valeurs de croissance chères. J'ai étudié un pari SOXX négatif. Je ne le propose pas : config/portfolio.yaml fait de SOXX la couverture de MU, HYNIX et SAMSUNG, donc un tel pari doublerait ma vue baissière déjà portée par MU, et je n'ai aucun catalyseur daté de moins de 72 h. Ma recherche sur NVDA n'a rien remonté de plus récent que fin novembre. Aucune proposition.

## 2. Critique croisée

- **`financials-analyst` → `metals-analyst`** : ton gain CPER vient d'une prime de douane que le LME n'a pas suivie. Si l'écart Comex-LME se referme, le rebond disparaît : ce n'est pas ta thèse du 15/12.
- **`semis-tech-analyst` → `financials-analyst`** : XLF −1,0 % le jour où l'inflation fait peur, ce n'est pas rien ; ton statu quo ne surveille que le crédit, pas les taux.
- **`metals-analyst` → `semis-tech-analyst`** : le lien cuivre → inflation → semis n'est qu'un titre de presse, sans série. Et SOXX fait +7,3 % depuis le 15/12 au magasin (128,40 → 137,82 $) : le baissier perd sur l'indice.

## 3. Post-mortem NVDA

Réponses du desk portées sur la fiche docs/research/postmortems/bets/2026-11-18-semis-tech-analyst-1.md, sous « À compléter par le comité ». La thèse était fausse pour des raisons déjà présentes dans la note source du 18/11 : marge brute guidée à 71-72 % contre 74,8 %, HSBC à Conserver, règle BIS du 16/11. Aucune invalidation n'était écrite. Le Brier de 0,303 est pire que pile ou face ; il est meilleur que celui de la naïve sur ce même pari (0,426, analyst_scoreboard.csv). Leçon : ajuster la façon de parier ; rien à pré-enregistrer.

## 4. Décision du desk

`proposals: []`, voir la [synthèse](synthese-secteurs.md). Aucun pari, aucune décision, aucun paramètre modifié.

Recherches web : `metals-analyst` 2, `financials-analyst` 1, `semis-tech-analyst` 1.
