# Dossier de réunion — Quant et risque — 16/12/2026

*Préparé par GitHub sans IA. Membres : `quant-researcher`, `signals-researcher`, `portfolio-construction-quant`, `execution-trading-analyst`, `risk-manager`, `stress-testing-analyst`. 
Ce dossier suffit pour tenir la réunion : modèle, maisons, paris, consensus, mémoire des membres, qualité des données et extraits du bulletin y sont. N'ouvrir un autre fichier que pour trancher un point précis (notes calculées : docs/research/desk/<agent>.md ; alertes : docs/research/alerts/latest.md ; dates comparables : docs/research/analogs/latest.md). Ne pas recopier les tableaux dans le PV ni la synthèse : y renvoyer.*

## Qualité des données (à lire d'abord)

Rien à signaler : toutes les clôtures du desk sont à jour.

## Ce que pense le modèle (why.csv)

| Ligne | Poids | 60/40 | Actif | Porté par | Contre |
|---|---|---|---|---|---|
| SPY | 20,6 % | 38,4 % | -17,8 pts | value 45 %, trend 25 % | — |
| AGG | 29,1 % | 40,0 % | -10,9 pts | macro 82 %, value 12 % | tendance |
| UUP | 8,0 % | 0,0 % | +8,0 pts | trend 66 %, carry 24 % | — |
| XLV | 6,0 % | 0,0 % | +6,0 pts | trend 70 %, value 29 % | — |
| SHY | 5,5 % | 0,0 % | +5,5 pts | trend 81 % | — |
| XLE | 5,4 % | 0,0 % | +5,4 pts | trend 49 %, macro 38 % | valeur |
| BNO | 4,0 % | 0,0 % | +4,0 pts | trend 58 %, macro 28 % | — |
| SLV | -3,0 % | 0,0 % | -3,0 pts | trend 64 %, value 36 % | — |

## Maisons publiées (6 derniers mois)

- Goldman Sachs Research (16/11/2026) : SPY +1, EWJ +1, VGK -1, EEM +0, MCHI +0, EWT +0, EWY +0, HYG -1, LQD -0,5, GLD +0,5, DBC +0, BNO -0,5, IEF +0,5 — https://www.goldmansachs.com/insights/articles/global-stocks-expected-to-rally-in-2027-as-earnings-growth-slows
- Morgan Stanley Research (16/11/2026) : SPY +1, VGK +1, EWJ +1, EEM +0, EWY +1, EWT +0, MCHI +0, INDA +0, AGG +0, IEF +0, LQD +0, BWX +0,5, UUP +0,5, FXY -1, GLD +1 — https://www.cnbc.com/2026/11/16/goldman-sachs-morgan-stanley-2027-outlook-markets.html
- Goldman Sachs Research (Asia equity strategy) (15/11/2026) : EWY +1, EWJ +1, EWT +0, INDA +1, MCHI +0,5 — https://www.businesstoday.in/markets/story/earnings-growth-to-drive-19-asian-equity-rally-in-2027-despite-ai-volatility-risks-goldman-sachs-567505-2026-11-15
- HSBC Global Research (US semiconductors) (14/11/2026) : NVDA +0 — https://247wallst.com/investing/2026/11/14/hsbc-just-downgraded-nvidia-and-cut-its-target-to-170/
- Sell-side memory analysts (KB Securities, RBC, Hana, UBS) (13/11/2026) : HYNIX +1, SAMSUNG +1, MU +1 — https://www.vlsi.kr/en/daily-silicon-2026-11-14-en/
- UBS Research (US equity strategy) (13/11/2026) : SPY +0,5 — https://stocktwits.com/news-articles/markets/equity/can-the-s-and-p-500-keep-rising-in-2027-ubs-bets-on-8-900-but-bof-a-warns-of-crowded-trades/cNGDJNcR9Jn
- BofA Global Research (US equity strategy) (13/11/2026) : SPY +0 — https://stocktwits.com/news-articles/markets/equity/can-the-s-and-p-500-keep-rising-in-2027-ubs-bets-on-8-900-but-bof-a-warns-of-crowded-trades/cNGDJNcR9Jn
- Commerzbank (FX strategy) (13/11/2026) : FXE -1 — https://www.mitrade.com/insights/news/live-news/article-1-2253380-20261113
- Goldman Sachs Research (Korea memory) (10/11/2026) : HYNIX +1, SAMSUNG +1 — https://www.mt.co.kr/en/stock/2026/11/10/2026111015285893769
- UBS Investment Bank (European equity strategy) (10/11/2026) : VGK +0,5 — https://capital.com/en-eu/news/live-markets-europe-s-earnings-engine-has-room-to-run
- ING (FX strategy) (10/11/2026) : UUP +0 — https://www.fxstreet.com/news/us-dollar-supported-near-term-softer-later-ing-202611101056
- U.S. Energy Information Administration (10/11/2026) : BNO -0,5 — https://www.ogj.com/general-interest/economics-markets/news/55418180/eia-sees-brent-near-100-bbl-through-yearend-2026-as-middle-east-supply-constraints-persist
- BlackRock Investment Institute (09/11/2026) : SPY +0, EEM +1, SHY +1, TLT -0,5 — https://www.blackrock.com/corporate/insights/blackrock-investment-institute/global-weekly-commentary
- Merrill (Bank of America) CIO (09/11/2026) : SPY +0,5, QUAL +1, AGG -0,5 — https://olui2.fs.ml.com/publish/content/application/pdf/gwmol/me-cio-weekly-letter.pdf
- Citi Research (global equity strategy) (09/11/2026) : SPY +0, XLV +0,5 — https://www.thestandard.com.hk/finance/article/347976/Citigroup-downgrades-US-equities-to-neutral-on-AI-concerns
- Amundi Investment Institute (05/11/2026) : SPY +1, EWJ +1, VGK +0, EEM +0,5 — https://research-center.amundi.com/article/global-investment-views-november-2026
- ING (FX strategy) (04/11/2026) : FXF +0 — https://www.fxstreet.com/news/swiss-franc-franc-supported-by-hawkish-snb-risk-ing-202611040935
- ING (rates strategy) (04/11/2026) : IEF -0,5 — https://www.fxstreet.com/analysis/us-rates-and-a-triple-whammy-of-obstacles-to-overcome-202611041129
- HSBC Global Research (20/10/2026) : EWT +1, MCHI +1, EWZ +1, INDA -1 — https://uk.investing.com/news/stock-market-news/8-emerging-markets-to-consider-in-2027-hsbc-4904131
- J.P. Morgan Asset Management (19/10/2026) : AGG +0,5, IEF +0,5, EEM -0,5, DBMF +0,5, GLD +0 — https://am.jpmorgan.com/us/en/asset-management/institutional/about-us/media/press-releases/jp-morgan-releases-2027-long-term-capital-market-assumptions/

## Contrôle de consensus

Dernière séance (2026-12-15) : 12 paris, 10 défensifs, 2 offensifs. **Alerte : 80 % ou plus du même côté.** La synthèse dit en une ligne si le desk penche pareil et pourquoi ce n'est pas un biais commun.

## News du desk (24 h, classées par impact)

- -0,95 · MarketWatch · Nvidia’s stock has officially shed 50% in less than 50 trading days: ‘We think it will be hard for a while’ (NVIDIA) — https://www.marketwatch.com/story/nvidias-stock-has-officially-shed-50-in-less-than-50-trading-days-we-think-it-will-be-hard-for-a-while-781ee437?mod=mw_rss_topstories
- -0,85 · Bloomberg (via Google News) · Copper Rebounds From One-Year Low on Risks to Chinese Imports - Bloomberg.com (Copper and metals, China) — https://news.google.com/rss/articles/CBMisgFBVV95cUxQTFVIeVQxU2kzbDdZOWhWcVdiRmJmVWdSYTJhR25CSWIxeFduRjFuUzBuSE9aWFVVcXk5OTNHV3ViTFN0djVXYWpDdFJxOFc4MzBfMUpMZkJWbnROczE2d0dUNUkwaGU2QXdJT252NFdQMnFTRHhHaktGbUhmb3FURWcyd1Y1cFFNVHVlTFdtLUlSc0Z5amI2VnRkaHBRSG40eVVrTlFKRFp4Qzg0aTRjenZ3?oc=5
- -0,90 · Bloomberg (via Google News) · Alleged Nvidia Chip Smuggler Resigns Following US Charges - Bloomberg (NVIDIA, Semiconductors) — https://news.google.com/rss/articles/CBMitgFBVV95cUxQWkl2ZGgtUjFWX1JEdXpoQW5uN1JQLWNNNlkxSTc2X09SLUNwS3VuaVBCek9ZU3VHV0FUb2tHeDE0RjVJVURSeGxJbS1ZcVd0ZVdRODRjZFdPbmZWMXMtc3hvYXp0bDlBclpsNGJ6WW9hVmtIYkczTElDUnYwTWM5YXBpOF9UR21LNFhCWWVBV0hyYnRhT1pPMlFXSlR5U2tNZkdDNXpabFdwTGJfOHN0Y29yVng4dw?oc=5
- +0,89 · China (Google News) · TSMC A Stronger Buy After AI Selloff, Goldman Sachs Says, As Chip Stocks Rally On US-China Cooperation Hopes - Stocktwits (TSMC, Semiconductors, China) — https://news.google.com/rss/articles/CBMi_wFBVV95cUxNcGpLOW1xX1NrUGNLTzE1WVZNY2dRamVwck1jUFlNMEQ2ZUJHWDR3RkhYMmpFMHBKWjVkWkxiV0ZuWUs1ck9XLTB6Tm5NdW5iLW9sZGRWWDY1MTUzZzlBTjNkdGxlRTBhWUk2LUtTQ3Q2UTNLelJEZGVKeEJlTGdrOUF0cVRNd0FFcUZZRWE3ME1tUmlkWkVnZGRBMjNUZXp0NmdHbktXWGR3cE5MN3dycWlhMmRzZEQ5ZGljcmduZnRqU1l0dFpXYTJSZXhlOEJVTW01S3llMzRRcFlObnBTN0xMM3RBam5rdXRTS1VDc3hpOW92UlI4SWdZUGU5bGM?oc=5
- -0,93 · Reuters (via Google News) · Stocks fall with energy shares, US Treasury yields dip - Reuters (Oil and energy) — https://news.google.com/rss/articles/CBMigwFBVV95cUxQWnVEZ2YwcUxkRXYyYks4U09MWFNxMnhObWtHSk9rNUtlLU5lbjFJRVdYSTcyMkpOOG1pX1hFYXlHekhNeXZFQ3UxMG80akNFRWFSMTNTZ3AtdDhLNUpBaVFMZF8xM1h3dGxsQi04aE1SU0ozQjhlT1hyRzlGcGN1UnlRSQ?oc=5
- -0,95 · Memory chips (Google News) · Micron Results: Analysts Cut Price Targets Ahead Of Q1 Report As Memory Boom Faces Durability Test - Yahoo Finance (Micron) — https://news.google.com/rss/articles/CBMinwFBVV95cUxPZXR3RHZYZGRxOWQ2Ty1BS29NQ181MUhUbElJYVZyWF9LdzRWT1oxVm5aOTR3MTMyUzBDNkVfajB5LXBIZkh0Q0ctbV9URVNMLTNRZkFoVGtBRGY2a1QyUkM1ZzNBMVEwUWRyNzMyVExlQ1ZXMU54ZVlJbFc4LWZHUmhtZzdfbjdtQjljYXNEdlUwd1pMaGFDa0dpaUo1N00?oc=5
- +0,89 · Memory chips (Google News) · Server DRAM and SSD prices to rise following HBM… Samsung Electronics and SK hynix poised for 'super boom' in 2026 - 머니투데이 (SK Hynix, Samsung, Memory chips, Inflation) — https://news.google.com/rss/articles/CBMicEFVX3lxTE5sWENQaXprVmFaazY3Q2xGbTVpQzBoMTZjR0NscUV4V3p3Tm1DU1FBZl9qY2ZoSkt4SVRRNHlrQ2N2T2I4cHhlUElLVjQzOTVpd1ZMcGlSSncyb2o3Zk9KMFQ0WTlieVc3YTRUcEZWY3o?oc=5
- -0,95 · Memory chips (Google News) · South Korea's Samsung Electronics Freezes Salaries for 600 DX Division Executives as Two Straight Quarters of Losses Spur Push for Return to Profit - BigGo Finance (Samsung) — https://news.google.com/rss/articles/CBMidkFVX3lxTE1hSXctVWU0SHprbU9qanl1UzVUSnpoalZyWFRVZjRtaE5BME5WckxPTDBxcjljZ1gxU2x3S1V6YjFGeHRXMl8xVEl5TXhKMzM5WHpKcUZ4bFduSkNaTHBWSVZzMGlXYXllc3FXSGVqTWxrUXpMbGc?oc=5

## Paris en cours du desk

- `risk-manager` · échéance 2026-12-18 · p=0.45 · contre · naïve 0.41 · AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines).
- `risk-manager` · échéance 2027-01-15 · p=0.37 · contre · naïve 0.15 · SPY perd plus de 3 % d'ici le 15/01 (probabilité finale après débat). Invalidation : S&P 500 au-dessus de 7 300.
- `risk-manager` · échéance 2027-01-22 · p=0.30 · contre · naïve 0.08 · HYG perd plus de 2 % d'ici le 22/01. Invalidation : OAS HY sous 3,20.
- `stress-testing-analyst` · échéance 2027-02-17 · p=0.30 · contre · naïve 0.14 · SK Hynix perd encore plus de 15 % d'ici mi-février (retournement mémoire et règle d'export).
- `quant-researcher` · échéance 2027-02-17 · p=0.52 · contre · naïve 0.64 · DBMF, le fonds de managed futures achetable qui bat notre version sans biais du survivant depuis 2019, finit positif d'ici mi-février.

Paris à échéance sous 3 jours (fiches dans docs/research/postmortems/upcoming/) : 2026-11-18-risk-manager-1.

## Mémoire des membres (partie rédigée)

### `quant-researcher`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

#### Erreurs passées et leçons

_(date, erreur, leçon)_

#### Sources fiables et pièges

### `signals-researcher`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

#### Erreurs passées et leçons

_(date, erreur, leçon)_

#### Sources fiables et pièges

### `portfolio-construction-quant`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

#### Erreurs passées et leçons

_(date, erreur, leçon)_

#### Sources fiables et pièges

### `execution-trading-analyst`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

#### Erreurs passées et leçons

_(date, erreur, leçon)_

#### Sources fiables et pièges

### `risk-manager`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 : la poche semis (4,8 % net, 9,7 % brut) porte 26,6 % du risque ex ante ; MU seul 17 %. Abandon si sa part de risque tombe sous 15 % ou si le stress « retournement mémoire » repasse au niveau du 60/40.
- 15/12/2026 : statu quo (rôle imposé) — fin d'année calme malgré la hausse de la Fed du 09/12. Abandon si l'OAS HY dépasse 4,20 ou si le VIX dépasse 30.

#### Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026, pari AGG < 0 % au 18/12 (p=0,45) : AGG à +1,23 % à trois séances de l'échéance. La Fed a bien monté (borne haute 4,25 %), mais le 10 ans a baissé (5,07 % à 4,88 %). La prémisse « corrélation actions-obligations positive sur 52 semaines » était fausse (−0,04 au 18/11). Leçons : vérifier la prémisse dans le dépôt ; parier sur les taux longs, pas sur la Fed ; un écart de 4 pts à la probabilité naïve n'est pas une opinion ; toujours écrire une invalidation.

#### Sources fiables et pièges

- 15/12/2026 : le scanner affiche EWY −13,9 % et EWT −11 % pendant que SOX fait +1,5 % et MU +4,5 % : erreur de cotation probable. Recouper toujours un ETF pays avec ses grandes lignes et le SOX avant de le lire comme un signal. Hynix et Samsung ont un jour de retard dans data.parquet.

### `stress-testing-analyst`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 (rôle baissier imposé) : le crédit (OAS HY 3,85, +62 pb en un mois) et la mémoire coréenne sont les deux canaux de contagion vers le livre ; le stress crédit est à −13,7 %, pour une limite de −15 %. Abandon si l'OAS HY repasse sous 3,60 et le VIX sous 20.
- Pari SK Hynix −15 % d'ici le 17/02 : à +6,9 % depuis le 18/11, contre moi.

#### Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026 : j'ai cité un article coréen de juin pour donner du poids à une séance du 15/12 que rien ne confirme. Leçon : une analogie historique ne remplace pas la vérification du jour. Le percentile ICE (3 ans) exagère le stress du crédit : le comparer au Baa-Treasury sur 20 ans (8e percentile).

#### Sources fiables et pièges

- 15/12/2026 : aucune source web trouvée sur la séance KOSPI ou Taiex du 15/12 ; les résultats de recherche mélangent les dates. Pour les marchés asiatiques, viser Korea Exchange, Yonhap ou TWSE plutôt qu'une recherche générale.


## Extraits du bulletin macro

## 3. Crédit (points de base), volatilité et stress (points)

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Spread crédit IG (OAS) | 1,01 | 14/12 | +2 pb | +5 pb | +12 pb |
| Spread haut rendement (OAS) | 3,85 | 14/12 | +5 pb | +22 pb | +62 pb |
| VIX | 24,65 | 16/12 | +0,04 pt | +2,82 pt | +1,74 pt |
| VIX 3 mois | 25,06 | 14/12 | +0,84 pt | +1,26 pt | +5,00 pt |
| MOVE (volatilité des taux) | 92,36 | 14/12 | +4,77 pt | -1,89 pt | -6,07 pt |
| Conditions financières (Chicago Fed) | -0,42 | 04/12 | +0,00 pt | +0,03 pt | +0,10 pt |
| Stress financier (St. Louis Fed) | -0,45 | 04/12 | -0,31 pt | +0,07 pt | +0,43 pt |

## 4 bis. Conditions financières et spreads, replacés dans leur propre histoire

Percentile : part des observations de la fenêtre inférieures ou égales au dernier point (100 = plus haut de la fenêtre). Écart z : écart à la moyenne de la fenêtre en écarts-types. Fenêtre de 20 ans, ou toute l'histoire disponible si elle est plus courte (OAS ICE BofA : 3 ans sur FRED). Une position statistique, pas une prévision.

| Indicateur | Dernier | Date | Percentile | Écart z | Min. / max. | Depuis |
|---|---|---|---|---|---|---|
| Conditions financières (Chicago Fed, NFCI) | -0,42 | 04/12/2026 | 59 | -0,2 | -0,79 / 3,09 | 2006 |
| Stress financier (St. Louis Fed) | -0,45 | 04/12/2026 | 38 | -0,4 | -1,13 / 9,68 | 2006 |
| Impulsion des conditions financières sur la croissance (Fed, FCI-G 1 an) | -0,05 | 01/10/2026 | 72 | +0,3 | -1,61 / 2,08 | 2006 |
| Prime de risque obligataire excédentaire (Gilchrist-Zakrajšek) | -0,07 | 01/11/2026 | 53 | -0,2 | -0,95 / 3,42 | 2006 |
| Spread de crédit GZ | 1,08 | 01/11/2026 | 12 | -0,9 | 0,83 / 7,84 | 2006 |
| Probabilité de récession 12 mois (modèle EBP) | 17 % | 01/11/2026 | 53 | -0,3 | 2 % / 100 % | 2006 |
| Baa moins Treasury 10 ans | 1,62 | 14/12/2026 | 10 | -1,1 | 1,36 / 6,16 | 2006 |
| Spread IG (OAS ICE BofA) | 1,01 | 14/12/2026 | 92 | +1,5 | 0,73 / 1,21 | 2023 |
| Spread haut rendement (OAS ICE BofA) | 3,85 | 14/12/2026 | 98 | +2,5 | 2,59 / 4,61 | 2023 |
| Pente 10 ans - 3 mois | 0,45 | 15/12/2026 | 27 | -0,6 | -1,89 / 3,83 | 2006 |
| Pente 10 ans - 2 ans | 0,17 | 15/12/2026 | 19 | -0,9 | -1,08 / 2,91 | 2006 |
| Prime de terme 10 ans (ACM) | 0,54 | 14/12/2026 | 59 | +0,1 | -1,67 / 3,56 | 2006 |
| Inflation anticipée 5 ans dans 5 ans | 2,11 | 15/12/2026 | 30 | -0,3 | 0,43 / 3,05 | 2006 |
| Taux réel 10 ans | 2,78 | 14/12/2026 | 99 | +1,9 | -1,19 / 3,15 | 2006 |
| Taux hypothécaire 30 ans | 7,23 | 10/12/2026 | 99 | +1,9 | 2,65 / 7,79 | 2006 |
| VIX | 24,65 | 16/12/2026 | 81 | +0,6 | 9,14 / 82,69 | 2006 |
| MOVE | 92,36 | 14/12/2026 | 65 | +0,2 | 36,62 / 264,60 | 2006 |
| Italie - Allemagne 10 ans (BTP-Bund) | 1,20 | 01/11/2026 | 31 | -0,5 | 0,21 / 5,19 | 2006 |
| France - Allemagne 10 ans (OAT-Bund) | 1,52 | 01/11/2026 | 100 | +3,9 | 0,03 / 1,54 | 2006 |
| Espagne - Allemagne 10 ans | 0,59 | 01/11/2026 | 18 | -0,7 | 0,04 / 5,55 | 2006 |
| États-Unis - Allemagne 10 ans | 1,64 | 01/11/2026 | 61 | +0,5 | -0,80 / 2,75 | 2006 |
| États-Unis - Japon 10 ans | 2,24 | 01/12/2026 | 61 | +0,2 | 0,53 / 3,93 | 2006 |
| Haut rendement - IG (OAS) | 2,84 | 01/12/2026 | 97 | +2,5 | 1,83 / 2,85 | 2023 |

