# Dossier de réunion — Quant et risque — 18/12/2026

*Préparé par GitHub sans IA. Membres : `quant-researcher`, `signals-researcher`, `portfolio-construction-quant`, `execution-trading-analyst`, `risk-manager`, `stress-testing-analyst`. 
Ce dossier suffit pour tenir la réunion : modèle, maisons, paris, consensus, mémoire des membres, qualité des données et extraits du bulletin y sont. N'ouvrir un autre fichier que pour trancher un point précis (notes calculées : docs/research/desk/<agent>.md ; alertes : docs/research/alerts/latest.md ; dates comparables : docs/research/analogs/latest.md). Ne pas recopier les tableaux dans le PV ni la synthèse : y renvoyer.*

## Qualité des données (à lire d'abord)

Rien à signaler : toutes les clôtures du desk sont à jour.

## Ce que pense le modèle (why.csv)

| Ligne | Poids | 60/40 | Actif | Porté par | Contre |
|---|---|---|---|---|---|
| SPY | 20,4 % | 38,4 % | -18,0 pts | value 45 %, trend 26 % | — |
| AGG | 28,4 % | 40,0 % | -11,6 pts | macro 82 %, value 12 % | tendance |
| UUP | 8,0 % | 0,0 % | +8,0 pts | trend 66 %, carry 24 % | — |
| SHY | 6,3 % | 0,0 % | +6,3 pts | trend 81 % | — |
| XLV | 5,9 % | 0,0 % | +5,9 pts | trend 71 %, value 29 % | — |
| XLE | 5,5 % | 0,0 % | +5,5 pts | trend 49 %, macro 38 % | valeur |
| BNO | 4,2 % | 0,0 % | +4,2 pts | trend 57 %, macro 27 % | — |
| SLV | -3,0 % | 0,0 % | -3,0 pts | trend 63 %, value 37 % | — |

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

Dernière séance (2026-12-17) : 1 paris, 1 défensifs, 0 offensifs. Pas d'alerte.

## News du desk (24 h, classées par impact)

- -0,88 · Bloomberg (via Google News) · US Stock Futures Slip as Micron’s Outlook Cools AI Fervor - Bloomberg.com (Micron) — https://news.google.com/rss/articles/CBMisgFBVV95cUxQUjNILVVMTGVRQkRYaV9pcHRlMndjMlEtUEduRlpNMUJwdDd3TlUwQVBkZGhsSEdCcGxhMjZLZjJLUVZEdXItRlRiNHJEY2dZV05hRkhpZ1l2bnZMb0x4a1JVZzBsUnQ0YmxOME5BSHdrRlE2N2R2bmRKQVl6RDQtaTVsZVlrb19RRHc0eU9URGpSOVBGNVRZd3NVUWN1bGxJN05WS3J4ek5Cc3BfSXBkdS13?oc=5
- -0,88 · Bloomberg (via Google News) · US Futures Fall on Micron, Bitcoin Resumes Slide: Markets Wrap - Bloomberg (Micron) — https://news.google.com/rss/articles/CBMilAFBVV95cUxOTlByQXJJMFA5akZNRFMtdTQ4WGhFRW84anJuYmE4UmowbjZrb0R1bi1xN0RuVG1Na0tYcU5SUHhjRjdVaXRxSUxkZEVjVllnWVRmQnVuczhwM1dXNWtmZUduWTFpVXNWNGpndDB2UlZydGRCWTFPLS11Q196c3RnQ1pJeG1aMVBJdTd1cHY1NFVlREI5?oc=5
- +0,88 · Reuters (via Google News) · Stock indexes up more than 1%; yen briefly strengthens after BoJ hike - Reuters (BoJ, Yen) — https://news.google.com/rss/articles/CBMigwFBVV95cUxPSW1rQW01YVFydjN3WE9fZHBiNGhCSE5qbXRLbDEtU0trYjFNU0pFM2xmSWY2U2xPQ1Iwd2N0Uk5qNWdnaHdkNzlXcmxuU2JTYUpuM1JsdklEbC1UcUVwUWhocGp4Nmc5am1uUG1vbVhvQW5ER0x0UWRIbmw0ZENqNzI4RQ?oc=5
- +0,92 · Memory chips (Google News) · News | Micron boosts upstate New York expansion plans to $125 billion - CoStar (Micron) — https://news.google.com/rss/articles/CBMipgFBVV95cUxPR2VsWlZFSnV0anVtSDZBRF9hY19HTTQteUppaFd4RXlOMW9pcUNJTWhVNXY4SFZjU1M0Y1lTZnl2c1FEZHNBOVdIUXBJNHpRZHI1eFotTDNfVDkzSFRoQjhHem00YUxjTlRfV2ZtZ05KMTVFa3lqcVBQcUJiRktMeFJKemdYOU14WXhyZ19rV1lBVjVoaWhYVXM1YWp1ZHVfd29tN2Jn?oc=5
- +0,90 · Memory chips (Google News) · Micron hits an eye-watering 86.7% gross margin after a 621% jump driven by increased memory pricing — company is already sold out for 2027 and half of 2028 - Tom's Hardware (Micron) — https://news.google.com/rss/articles/CBMiuwJBVV95cUxObVpsVWhmaW9tbHFCYjVhbDNyWjBXZG5CUEtSb1JfMEh4Xy1RVTVKRDdjYkZGVHlDZkhNOEMwNHBlbktYeFVDUy1nQlN6ZGtOYlBEM19yMEdTUEVUcGdkVUJpNUEyekJuaGl4Y2I0czQ4OEVBUm9LNzA2cGpqalhsdzFLU1R0elh4MFU4VGpKbHhLalJQaXA2aXdnY2tiblZzdlppaUo4dDVKRjdKa1JzdG5jT2xzNURaZlQwYm1iY21qR0E2MHdTZHhHclFXM25wWUxFbWw4dGdQbjBDQlRpZWF3Q1ZjcHdUOGxGOWJKNVZ6elp1WFpLRUVZSE9iNVktaE5ZOXRWVWdzaEctN29aZjJIRTl5UGJWM192SUt1d2tMNEhSLWstMXBtVl96aE5US1dGUXZPLXEtNUU?oc=5
- -0,93 · Memory chips (Google News) · Micron’s Sequential Growth Went 74%, 31%, 17%, Then a 7% Guide. The Slowdown, Not Demand, Sank the Stock - Yahoo Finance (Micron) — https://news.google.com/rss/articles/CBMingFBVV95cUxOa1IxdW96ZWNPZDFnMGtCSk5TQUJZMzc5VnRDd1dNMFRZUUI5MWprckpoSW9RYmtiUS1nRktBWDQ0d2hzNzdvbjl3ZjhFMGZCeF9lbndKZjVSWVpTbVlKMDk1NXdmWkFyZjZGX3ZYMWtpaEdzNVFoSEp0NUhIQWFXcHRBUjY1c2xLQy0xVGxsY3BVbHA2ZElXV0JVWDFkUQ?oc=5
- +0,94 · Memory chips (Google News) · Micron Technology Delivers Strong Revenue Growth in Q1 2027 - AlphaStreet (Micron) — https://news.google.com/rss/articles/CBMikwFBVV95cUxQTV9UdC0tdUJ1a3NxNTA0anVVRVR6RmZZQ0VtQlR1OW1NOGxhS195bFNDXzB3eHIyWWRITjZsZDdkNHB4VjFfZmZla0xPaGpkN2hpcXZTMHVOTkgzdzV0ekVXY3g3Yy1Hc3ZLVjZ4YWEwRHJrZDRLVEdKZHhMZFgtYS05TkY2UlZjNkpqYUJBT21NdjDSAZMBQVVfeXFMUE1fVHQtLXVCdWtzcTUwNGp1VUVUekZmWUNFbUJUdTltTThsYUtfeWxTQ18wd3hyMllkSE42bGQ3ZDRweFYxX2ZmZWtMT2hqZDdoaXF2UzB1Tk5IM3c1dHpFV2N4N2MtR3N2S1Y2eGFhMERya2Q0S1RHSmR4TGRYLWEtOU5GNlJWYzZKamFCQU9tTXYw?oc=5
- -0,95 · US stocks (Google News) · Micron stock slumps as Wall Street says some guidance was 'underwhelming' - Yahoo Finance (Micron, US stocks) — https://news.google.com/rss/articles/CBMi0AFBVV95cUxQYUtkWnRsQVRESUdLWG5ma2R0NVhZTWtKU1YxYTZnVEJ6Nzk5ZUxFbUczVU5nSDBnc3hENGdYT3oxdExadndmTUdJN2RSZnd0RVZhalBCT3lsVzVMS05xUl9jQXJRNEhfTzBJbk5VbjJfT0VuOXk4eUh4RHBZRm5hSlhhRm5TV29DWFhUT2NxeG80eVh1WGtwaXlZVXdDMXIwRnJMUElBcXJObV81dDBjTlNOay1FVWFZMXZVa2s4ZFF3SktyOGVfSmJ2SlctdFdQ?oc=5

## Paris en cours du desk

- `risk-manager` · échéance 2027-01-15 · p=0.37 · contre · naïve 0.15 · SPY perd plus de 3 % d'ici le 15/01 (probabilité finale après débat). Invalidation : S&P 500 au-dessus de 7 300.
- `risk-manager` · échéance 2027-01-22 · p=0.30 · contre · naïve 0.08 · HYG perd plus de 2 % d'ici le 22/01. Invalidation : OAS HY sous 3,20.
- `risk-manager` · échéance 2027-01-22 · p=0.55 · contre · naïve 0.42 · AGG gagne plus de 0,5 % d'ici le 22/01 (portage et statu quo). Invalidation : 10 ans US au-dessus de 5,07 % en clôture.
- `stress-testing-analyst` · échéance 2027-02-17 · p=0.30 · contre · naïve 0.14 · SK Hynix perd encore plus de 15 % d'ici mi-février (retournement mémoire et règle d'export).
- `quant-researcher` · échéance 2027-02-17 · p=0.52 · du bon côté · naïve 0.64 · DBMF, le fonds de managed futures achetable qui bat notre version sans biais du survivant depuis 2019, finit positif d'ici mi-février.

## Mémoire des membres (partie rédigée)

### `quant-researcher`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 18/12/2026 : les paris SPY −3 %, HYG −2 % et AGG +0,5 % de `risk-manager` ne perdent pas ensemble plus que sous indépendance (rapport 1,01, 10 ans de data.parquet, fenêtres chevauchantes et sans chevauchement). SPY et HYG forment un seul pari ; AGG les couvre en partie. À revoir si un régime de corrélation actions-obligations positive s'installe (SPY-AGG 3 mois à −0,26 au 18/12).
- Questions du comité non traitées le 18/12 : VGK et EUR/USD ; QUAL contre SPY après un repli de 5 %.

#### Erreurs passées et leçons

_(date, erreur, leçon)_

#### Sources fiables et pièges

- 18/12/2026 : `check_proposals.get` lit un magasin moins frais que snapshot/live/data.parquet (AGG du 17/12 : 95,835 contre 95,81 ; pas de point du 18/12). Pour un point du jour, lire data.parquet directement.
- 18/12/2026 : data.parquet n'a pas de série SP500 ; l'invalidation « S&P 500 au-dessus de 7 300 » du pari SPY n'est pas vérifiable dans le dépôt.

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
  - 16/12/2026 : la thèse tient (OAS HY 3,91, VIX 24,96). La part de risque des semis n'était pas dans le dossier du jour, donc la thèse semis n'est pas revue.
  - 17/12/2026 : la thèse tient (OAS HY 3,89, VIX 20,83). La thèse semis n'est toujours pas revue, faute de données dans le dossier.
  - 18/12/2026 : thèse statu quo toujours valide (OAS HY 3,71, VIX 18,22).
- 16/12/2026 (proposé, pas encore enregistré) : AGG au-dessus de +0,5 % au 22/01/2027, p = 0,55. C'est un pari de portage et de statu quo, contre la sous-pondération du modèle. Abandon si le 10 ans clôture au-dessus de 5,07 %. Je dois vérifier qu'il reste cohérent avec mes paris SPY −3 % et HYG −2 %, ce qui n'est vrai que si la corrélation actions-obligations reste négative.
  - 17/12/2026 : le comité l'a rejeté comme décision le 16/12, car il doublait IEF (corrélation 0,98). Il est enregistré pour mon score seulement (2026-12-16-risk-manager-1). Au 17/12 à mi-séance, il est à −0,37 % depuis la clôture du 16/12, et il lui faut +0,87 % d'ici au 22/01. Il ne faut pas le reproposer sous une autre forme sans fait nouveau sur les taux longs.
- 17/12/2026 : mes trois paris ouverts (SPY −3 %, HYG −2 %, AGG +0,5 %) forment un seul pari risk-off si actions et obligations vont en sens contraire, ce qui était le cas le 17/12 (Bloomberg). Un rebond du marché les ferait tous perdre. J'ai demandé aux quants de mesurer la probabilité qu'ils perdent ensemble. Pas de nouveau pari défensif avant cette mesure. J'abandonne cette lecture si la mesure montre que les pertes conjointes ne dépassent pas le produit des probabilités.
- 18/12/2026 : lecture « un seul pari risk-off à trois jambes » ABANDONNÉE, selon ma règle du 17/12. Mesure des quants (data.parquet, 10 ans) : la perte conjointe de SPY −3 %, HYG −2 % et AGG +0,5 % égale le produit des fréquences (rapport 1,01). La vraie concentration est la paire SPY-HYG (gains simultanés 4,6 fois plus fréquents que sous indépendance) ; AGG la couvre en partie. Je réviserais si la corrélation SPY-AGG sur 3 mois devenait positive (−0,26 au 18/12). État au 18/12 en séance : SPY +5,5 % depuis le 15/12 (il faut −8,1 %), HYG à plat (−2,0 %), AGG −0,67 % depuis le 16/12 (+1,18 %).

#### Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026, pari AGG < 0 % au 18/12 (p=0,45) : AGG à +1,23 % à trois séances de l'échéance. La Fed a bien monté (borne haute 4,25 %), mais le 10 ans a baissé (5,07 % à 4,88 %). La prémisse « corrélation actions-obligations positive sur 52 semaines » était fausse (−0,04 au 18/11). Leçons : vérifier la prémisse dans le dépôt ; parier sur les taux longs, pas sur la Fed ; un écart de 4 pts à la probabilité naïve n'est pas une opinion ; toujours écrire une invalidation.
- 16/12/2026, même pari : AGG à +1,07 % à l'avant-veille de l'échéance, avec une probabilité d'environ 2 %. La remontée des taux du jour arrive trop tard. Leçons : un pari sans invalidation ne se ferme jamais tôt et coûte jusqu'à l'échéance. Tenir des paris baissiers sur les actions et le crédit en même temps qu'un pari haussier sur la duration suppose une hypothèse de corrélation, qu'il faut écrire et vérifier.
- 16/12/2026 : mes probabilités récentes (0,45, puis 0,55) sont proches de 0,5. Si la naïve en est proche aussi, je n'exprime pas d'opinion. Il vaut mieux choisir un seuil qui m'oblige à me démarquer.
- 17/12/2026 : j'avais noté le 10 ans à 4,88 % au 15/12, mais les données du dépôt (DGS10) donnent 4,84 % ; 4,88 % est le niveau du 11/12. Leçon : relire le niveau dans data.parquet avant de l'écrire. Pari AGG < 0 % : +0,68 % à la veille de l'échéance, probabilité d'environ 2 %, perdu sauf accident.
- 18/12/2026, pari AGG < 0 % au 18/12 : perdu (+0,37 % au point de séance). Leçon finale : la Fed n'était pas la bonne variable, le 10 ans l'était ; et une prémisse de corrélation se mesure avant le pari, pas après.

#### Sources fiables et pièges

- 15/12/2026 : le scanner affiche EWY −13,9 % et EWT −11 % pendant que SOX fait +1,5 % et MU +4,5 % : erreur de cotation probable. Recouper toujours un ETF pays avec ses grandes lignes et le SOX avant de le lire comme un signal. Hynix et Samsung ont un jour de retard dans data.parquet.
- 16/12/2026 : une recherche web générale sur les taux US du jour renvoie surtout des articles de septembre, des pages Kalshi et des résumés automatiques. Pour un niveau du jour, viser les publications du Trésor américain ou de FRED ; goldsilver.com (14/12) n'est qu'une source secondaire.
- 17/12/2026 : deux nouvelles recherches web sur les taux US du jour n'ont donné aucune source de moins de 72 h. Il vaut mieux partir des News du desk (Bloomberg, Reuters) et de data.parquet. Le point du jour dans data.parquet est relevé en séance (vers 17 h UTC) : c'est un niveau provisoire, pas une clôture.
- 18/12/2026 : deux recherches web (taux US et Micron du 18/12 ; spreads HY du 17/12), aucune source de moins de 72 h. Troisième jour de suite : ne plus chercher les niveaux du jour sur le web.

### `stress-testing-analyst`

#### Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 (rôle baissier imposé) : le crédit (OAS HY 3,85, +62 pb en un mois) et la mémoire coréenne sont les deux canaux de contagion vers le livre ; le stress crédit est à −13,7 %, pour une limite de −15 %. Abandon si l'OAS HY repasse sous 3,60 et le VIX sous 20.
  - 18/12/2026 : condition d'abandon remplie à moitié (VIX 18,22 sous 20 ; OAS HY 3,71, encore au-dessus de 3,60). Fermeture si l'OAS HY clôture sous 3,60, sinon revue au 17/02.
- Pari SK Hynix −15 % d'ici le 17/02 : à +6,9 % depuis le 18/11, contre moi.
  - 18/12/2026 : non relu (Hynix a un jour de retard dans data.parquet) ; Micron −7 à −10 % le 17/12 sur ses perspectives (News du desk).
- 18/12/2026 (rôle statu quo) : VIX −5 pt sur la semaine, stress et NFCI au milieu de leur histoire. Fréquences historiques (data.parquet, 10 ans) : SPY −8,1 % en 18 séances de l'ordre de 3 %, HYG −2 % en 22 séances de l'ordre de 8 %. Abandon si l'OAS HY repasse au-dessus de 3,91 ou le VIX au-dessus de 25.

#### Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026 : j'ai cité un article coréen de juin pour donner du poids à une séance du 15/12 que rien ne confirme. Leçon : une analogie historique ne remplace pas la vérification du jour. Le percentile ICE (3 ans) exagère le stress du crédit : le comparer au Baa-Treasury sur 20 ans (8e percentile).

#### Sources fiables et pièges

- 15/12/2026 : aucune source web trouvée sur la séance KOSPI ou Taiex du 15/12 ; les résultats de recherche mélangent les dates. Pour les marchés asiatiques, viser Korea Exchange, Yonhap ou TWSE plutôt qu'une recherche générale.
- 18/12/2026 : BIL identique le 16/12 et le 17/12 dans data.parquet (point figé probable), d'où le signal « 3 écarts-types » du 18/12. Vérifier la veille avant de lire un mouvement d'ETF monétaire.


## Extraits du bulletin macro

## 3. Crédit (points de base), volatilité et stress (points)

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Spread crédit IG (OAS) | 0,99 | 17/12 | -4 pb | +2 pb | +6 pb |
| Spread haut rendement (OAS) | 3,71 | 17/12 | -18 pb | -5 pb | +24 pb |
| VIX | 17,39 | 18/12 | -2,99 pt | -5,86 pt | -11,05 pt |
| VIX 3 mois | 22,01 | 17/12 | -2,50 pt | -3,82 pt | -2,97 pt |
| MOVE (volatilité des taux) | 87,04 | 18/12 | -0,80 pt | -0,55 pt | -11,11 pt |
| Conditions financières (Chicago Fed) | -0,43 | 11/12 | -0,00 pt | +0,01 pt | +0,09 pt |
| Stress financier (St. Louis Fed) | -0,22 | 11/12 | +0,23 pt | +0,27 pt | +0,47 pt |

## 4 bis. Conditions financières et spreads, replacés dans leur propre histoire

Percentile : part des observations de la fenêtre inférieures ou égales au dernier point (100 = plus haut de la fenêtre). Écart z : écart à la moyenne de la fenêtre en écarts-types. Fenêtre de 20 ans, ou toute l'histoire disponible si elle est plus courte (OAS ICE BofA : 3 ans sur FRED). Une position statistique, pas une prévision.

| Indicateur | Dernier | Date | Percentile | Écart z | Min. / max. | Depuis |
|---|---|---|---|---|---|---|
| Conditions financières (Chicago Fed, NFCI) | -0,43 | 11/12/2026 | 57 | -0,2 | -0,79 / 3,09 | 2006 |
| Stress financier (St. Louis Fed) | -0,22 | 11/12/2026 | 54 | -0,2 | -1,13 / 9,69 | 2006 |
| Impulsion des conditions financières sur la croissance (Fed, FCI-G 1 an) | -0,05 | 01/10/2026 | 72 | +0,3 | -1,61 / 2,08 | 2006 |
| Prime de risque obligataire excédentaire (Gilchrist-Zakrajšek) | -0,07 | 01/11/2026 | 53 | -0,2 | -0,95 / 3,42 | 2006 |
| Spread de crédit GZ | 1,08 | 01/11/2026 | 12 | -0,9 | 0,83 / 7,84 | 2006 |
| Probabilité de récession 12 mois (modèle EBP) | 17 % | 01/11/2026 | 53 | -0,3 | 2 % / 100 % | 2006 |
| Baa moins Treasury 10 ans | 1,65 | 16/12/2026 | 11 | -1,0 | 1,36 / 6,16 | 2006 |
| Spread IG (OAS ICE BofA) | 0,99 | 17/12/2026 | 90 | +1,3 | 0,73 / 1,21 | 2023 |
| Spread haut rendement (OAS ICE BofA) | 3,71 | 17/12/2026 | 96 | +2,0 | 2,59 / 4,61 | 2023 |
| Pente 10 ans - 3 mois | 0,59 | 17/12/2026 | 31 | -0,5 | -1,89 / 3,83 | 2006 |
| Pente 10 ans - 2 ans | 0,18 | 17/12/2026 | 19 | -0,9 | -1,08 / 2,91 | 2006 |
| Prime de terme 10 ans (ACM) | 0,65 | 17/12/2026 | 65 | +0,2 | -1,67 / 3,56 | 2006 |
| Inflation anticipée 5 ans dans 5 ans | 2,15 | 17/12/2026 | 35 | -0,2 | 0,43 / 3,05 | 2006 |
| Taux réel 10 ans | 2,86 | 17/12/2026 | 99 | +2,0 | -1,19 / 3,15 | 2006 |
| Taux hypothécaire 30 ans | 7,15 | 17/12/2026 | 98 | +1,8 | 2,65 / 7,79 | 2006 |
| VIX | 17,39 | 18/12/2026 | 50 | -0,3 | 9,14 / 82,69 | 2006 |
| MOVE | 87,04 | 18/12/2026 | 59 | +0,0 | 36,62 / 264,60 | 2006 |
| Italie - Allemagne 10 ans (BTP-Bund) | 1,20 | 01/11/2026 | 31 | -0,5 | 0,21 / 5,19 | 2006 |
| France - Allemagne 10 ans (OAT-Bund) | 1,52 | 01/11/2026 | 100 | +3,9 | 0,03 / 1,54 | 2006 |
| Espagne - Allemagne 10 ans | 0,59 | 01/11/2026 | 18 | -0,7 | 0,04 / 5,55 | 2006 |
| États-Unis - Allemagne 10 ans | 1,64 | 01/11/2026 | 61 | +0,5 | -0,80 / 2,75 | 2006 |
| États-Unis - Japon 10 ans | 2,29 | 01/12/2026 | 62 | +0,2 | 0,53 / 3,93 | 2006 |
| Haut rendement - IG (OAS) | 2,72 | 01/12/2026 | 97 | +2,1 | 1,83 / 2,85 | 2023 |

