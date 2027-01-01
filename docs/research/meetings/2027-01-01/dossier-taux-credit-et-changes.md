# Dossier de réunion — Taux, crédit et changes — 01/01/2027

*Préparé par GitHub sans IA. Membres : `rates-credit-analyst`, `high-yield-credit-analyst`, `em-debt-analyst`, `fx-strategist`. 
Ce dossier suffit pour tenir la réunion : modèle, maisons, paris, consensus, mémoire des membres, qualité des données et extraits du bulletin y sont. N'ouvrir un autre fichier que pour trancher un point précis (notes calculées : docs/research/desk/<agent>.md ; alertes : docs/research/alerts/latest.md ; dates comparables : docs/research/analogs/latest.md). Ne pas recopier les tableaux dans le PV ni la synthèse : y renvoyer.*

## Qualité des données (à lire d'abord)

- BIL : +0,0 % le 2026-12-31 (plus de 3 écarts-types) : **cote à recouper** (titres, devise, ETF voisins) avant d'en tirer quoi que ce soit.

## Ce que pense le modèle (why.csv)

| Ligne | Poids | 60/40 | Actif | Porté par | Contre |
|---|---|---|---|---|---|
| AGG | 28,4 % | 40,0 % | -11,6 pts | macro 80 %, value 13 % | tendance, portage |
| UUP | 8,2 % | 0,0 % | +8,2 pts | trend 63 %, carry 26 % | valeur |
| SHY | 5,1 % | 0,0 % | +5,1 pts | trend 80 % | — |

## Maisons publiées (6 derniers mois)

- Goldman Sachs Research (16/11/2026) : HYG -1, LQD -0,5, IEF +0,5 — https://www.goldmansachs.com/insights/articles/global-stocks-expected-to-rally-in-2027-as-earnings-growth-slows
- Morgan Stanley Research (16/11/2026) : AGG +0, IEF +0, LQD +0, BWX +0,5, UUP +0,5, FXY -1 — https://www.cnbc.com/2026/11/16/goldman-sachs-morgan-stanley-2027-outlook-markets.html
- Commerzbank (FX strategy) (13/11/2026) : FXE -1 — https://www.mitrade.com/insights/news/live-news/article-1-2253380-20261113
- ING (FX strategy) (10/11/2026) : UUP +0 — https://www.fxstreet.com/news/us-dollar-supported-near-term-softer-later-ing-202611101056
- BlackRock Investment Institute (09/11/2026) : SHY +1, TLT -0,5 — https://www.blackrock.com/corporate/insights/blackrock-investment-institute/global-weekly-commentary
- Merrill (Bank of America) CIO (09/11/2026) : AGG -0,5 — https://olui2.fs.ml.com/publish/content/application/pdf/gwmol/me-cio-weekly-letter.pdf
- ING (FX strategy) (04/11/2026) : FXF +0 — https://www.fxstreet.com/news/swiss-franc-franc-supported-by-hawkish-snb-risk-ing-202611040935
- ING (rates strategy) (04/11/2026) : IEF -0,5 — https://www.fxstreet.com/analysis/us-rates-and-a-triple-whammy-of-obstacles-to-overcome-202611041129
- J.P. Morgan Asset Management (19/10/2026) : AGG +0,5, IEF +0,5 — https://am.jpmorgan.com/us/en/asset-management/institutional/about-us/media/press-releases/jp-morgan-releases-2027-long-term-capital-market-assumptions/

## Contrôle de consensus

Dernière séance (2026-12-18) : 2 paris, 2 défensifs, 0 offensifs. Pas d'alerte.

## News du desk (24 h, classées par impact)

- -0,95 · Credit (Google News) · I Bonds Now Pay 5.51% and One of These 2 High-Yield Dividend Stocks Has Already Cut Its Payout by 36% - 24/7 Wall St. (Credit) — https://news.google.com/rss/articles/CBMi2wFBVV95cUxOTUlEYTFIZzRSVjkxWjNQaU1JTGVLamNmVnU4TzBMWmdmdmx4dms5WTU3YnZJWmJWWFNJcHdZY3A5bGtvUGQ4Mk5iT0gzU1ltRXJhOFViOWsxTVZIT0trb1lnT1lzSndBLWVfRmJ1eURnRnFvOXRIejZyUTRDN3ptZF9KQWtHNy1ub2xNWGFpRElZdWZBLWU1ZkZkTXV6RUp1aXB1b1B1Y09Pek91M00tMkpzSl9Ta1RrUWtzOTBXaVhNWWJfc0QzdUNYdk5nREFvLUJoSEQtNl9hc1U?oc=5
- -0,95 · Currencies (Google News) · Rupee ends 2026 about 4% lower against dollar - Goa Chronicle (Dollar) — https://news.google.com/rss/articles/CBMiekFVX3lxTFBVdHJNS1ZhckNHNHJDelROa2hWNXJwd0lQUWVZa2NpRFd1R25Ua1BWaXFVMzljQ2Y2M2NsUnVmcDhlalZNOHR2TEZVcmRPNlRUMnVkS1pPa3FYMGRDT2JuRzk2eHlBR2xkV2VWc0lkZFBnS25kVGtYYjJR?oc=5
- -0,97 · Currencies (Google News) · Ghana cedi ends 2026 down 11.8% against US dollar - Modern Ghana (Dollar) — https://news.google.com/rss/articles/CBMimAFBVV95cUxOR3lIcW5uVkIzS1dPcW5wOWdhSkV4Um9GMHRpUS1WOVZIZHNDYm9VZEppYUMzV2NyZnpPTzQyN0UyUUdsM20xOVVsYzc4M3ZFUVNxekZmeUNsN3lyMzFjNkF1WVJJUTdBZ2YzYkVuYlJpQU9TVGdhUkRnZVFqT1dxWTBDYkQ1eTIwVFN5aWd1dTQ2MFc5YUZYd9IBlwFBVV95cUxNOHh4cXZYU0JIcWQwaXJPTVAtQk5UQlNjNThPZUNFeUw4RVRJOThxaXk1alV3NWNRS2FZamhUY0VwZy1lVEoyVDd5b3FUZ0hxbFB4VnhWT3RBazdkV09jQ2JtaDJ1aHZ1bVZaLVN3SkNJLTF3enF1VU1feVcyTy1CeTBTaXRlYlRXaEQ4VE95UGhBemdDWWpz?oc=5
- +0,89 · Currencies (Google News) · Mauritian Rupee Strengthens Against Dollar And Euro, But Sustainability Of Recovery Remains Uncertain - Trendsnafrica (Dollar, Euro) — https://news.google.com/rss/articles/CBMixgFBVV95cUxQSUM2enFRTFVFc3ZtQzBlSXRibUJmQ3puNGJFSVR3Ym1CQ2V6b29udVNkOXQtNXpCZkdLQlhVLTE5d3FDRHVUSFp5VEVkOVliTVBpYVdDU013cDRaWkE3V0c5bk5hOHFOR3RTTmNLSkRZMTY3Q1Z3dWtYMi0za1h5cTE5ZXFJbWpfTXpJM096ZkZBclJFeUVxZ2FSYWVucE9YaXdXRF9FMVV1V245N1l2TE5JT2lheGJOZENaeHlVckxQdDhVTmfSAc4BQVVfeXFMT3JXQmNVbktLSmYwVmU2RVZVaUt4LTNBaFk0NW8zdm5jOFdJYlQ3clUzRHVkZlhEWThsRHNTUmNTVVlnXzJkQnBsdVNOOEhpUnNpTkFvbDlZa3lnOEg5Z3ItY2lLemFIcHBDYVY2dDlkdExyTWFjazBaeUowZ3prTEF1Q3R6a0x0WWlOVjg0bXBQY2RDcVlMeUMyMVoybXNVeHNjZng0b00wMzg1c1h4VzBNYmg1NGIxY1Z2QWxLSlRvUW91WEJXX0NMUUkzb2c?oc=5
- +0,92 · Emerging markets (Google News) · Strong U.S. Dollar vs. Gold and Silver vs. Bitcoin - Longbridge (Dollar, Gold and silver) — https://news.google.com/rss/articles/CBMiUkFVX3lxTE9VQ0hxWjFNeGY0MUYzcXA2SFc3dVZ3amtuenZCXzJ1X2hTQTZseFo4aEpxX1hWWUpDdlQ2M09HZ19uTFVNVFo3RWxlckdnejc5MVE?oc=5
- +0,78 · Bloomberg (via Google News) · Dollar Extends Rally to Reach Highest Level Since March 2025 - Bloomberg.com (Dollar) — https://news.google.com/rss/articles/CBMisAFBVV95cUxOdVM0dS1DTTBWMEtjTlItSWtDSm5ZOEdGU0hSZ1VySXBFNlc0X1Q3RzBSVlg0aFVJQzV0VEZNS0pvMEF1Y1U0Z2EwV3Y4UzJYU3NldGdLcDZ3QUZUdGVnbHl4ZUJhZV96alZ2R2FVX3Z0eFNLRGpwcDRSRURpTV9BMnhvMkpaMnBScjJpeWthWVJxX3QzajNJT2RkelJxeGdUcjhNVmZqWThRLWF1S1V6Sg?oc=5
- -0,79 · Gold and metals (Google News) · Interest Rates, the Dollar, and Fear Drive Gold Prices – Even Pros Can’t Forecast Them - Money Crashers (Inflation, Dollar, Gold and silver) — https://news.google.com/rss/articles/CBMiXkFVX3lxTE55OUd3N3dYUUxESjZTRmZZTDBzc3FTaEJUT0QyNzBKdG5GNmZ0bXNVY1NHSDlyNXp1X3N0Wmh1amtJbUZyV1BVOVBGZG9oZjBjQTUzRTFySWZMTDhFS3c?oc=5
- -0,90 · Oil and commodities (Google News) · Rupee starts 2027 on the defensive, slips on oil and dollar worries - Reuters (Oil and energy, Dollar) — https://news.google.com/rss/articles/CBMitAFBVV95cUxPVFlLbzBYa2V1a25GSjNMR21EeXdaVHRkMkFnQnRfYTdWd1Z4YmZlWGlFWUtLemF4QXNrTFg2dmh5U08wNHljejd4eUw4aGhHRjBlQTRTZW94SlFqRGR4WUFqT0FKRmI1Z3FRRm0tcENQVUg2VF9HQ3c1a1JGX1ZCMlNGa1ltQlI2aDh3QTFiZ3kwV3BuZUdrSUg3dlJiLTFnZHFjNVlzdVZ2VUdzaE13akQ3ek8?oc=5

## Paris en cours du desk

- `fx-strategist` · échéance 2027-01-15 · p=0.65 · contre · naïve 0.69 · USD/JPY reste sous 162 mi-janvier (BoJ et risque d'intervention).
- `rates-credit-analyst` · échéance 2027-01-15 · p=0.58 · contre · naïve 0.36 · SHY gagne plus de 0,25 % d'ici le 15/01. Invalidation : DGS2 au-dessus de 5,05 %.
- `fx-strategist` · échéance 2027-01-15 · p=0.55 · du bon côté · naïve 0.64 · Le DXY reste au-dessus de 106,0 le 15/01. Invalidation : DXY sous 105,0 en clôture, ou intervention japonaise confirmée.
- `rates-credit-analyst` · échéance 2027-01-15 · p=0.60 · du bon côté · naïve 0.85 · L'OAS haut rendement (BAMLH0A0HYM2) finit sous 4,20 le 15/01 (soit 40 % de risque d'élargissement au-delà, contre 15 % pour la naïve). Invalidation : HY − IG au-dessus de 3,00, ou stress St. Louis au-dessus de 0.
- `rates-credit-analyst` · échéance 2027-01-22 · p=0.43 · du bon côté · naïve 0.40 · LQD finit négatif (rendement total) au 22/01 (probabilité finale après débat). Invalidation : OAS IG sous 0,90 ou 10 ans sous 4,70 %.

## Scanner : instruments du desk (classés par 1 mois)

| Code | Classe | Statut | Jour | 1 mois | Depuis le 1er janv. | Tendance |
|---|---|---|---|---|---|---|
| UDN | Devises | hors univers | -0,4 % | -6,4 % | -11,0 % | -2,45 |
| EDV | Obligations d'État | hors univers | -2,2 % | -4,9 % | -12,0 % | -0,55 |
| FXF | Devises | univers | -0,6 % | -3,3 % | -10,0 % | -1,30 |
| FXE | Devises | univers | -0,5 % | -2,9 % | -9,5 % | -1,57 |
| IGOV | Obligations d'État | hors univers | -0,9 % | -2,7 % | -8,1 % | -0,96 |
| FXB | Devises | hors univers | -0,3 % | -2,6 % | -4,1 % | -1,01 |
| SHY | Obligations d'État | détenu | -0,3 % | +0,1 % | +1,3 % | +0,62 |
| SRLN | Crédit | hors univers | +0,0 % | +0,2 % | +3,7 % | +0,70 |
| BKLN | Crédit | hors univers | -0,2 % | +0,3 % | +3,7 % | +0,84 |
| FLOT | Crédit | hors univers | +0,0 % | +0,3 % | +4,2 % | +1,82 |
| BIL | Obligations d'État | univers | +0,0 % | +0,4 % | +3,7 % | +10,63 |
| UUP | Devises | détenu | +0,5 % | +0,7 % | +11,4 % | +1,10 |

## Mémoire des membres (partie rédigée)

### `rates-credit-analyst`

#### Thèses ouvertes

- 15/12/2026 : portage court (SHY) soutenu par un taux réel 10 ans au percentile 99 ; abandon si DGS2 > 5,05 %.
- 15/12/2026 : relative long LQD / short HYG proposée au comité (p=0,48, naïve 0,42) ; abandon si OAS HY < 3,50 ou HYG/LQD > 0,745.
- 16/12/2026 (rôle imposé : statu quo) : OAS HY (BAMLH0A0HYM2) sous 4,20 au 15/01 (p=0,60, proposé au comité) ; élargissement local sans stress large (Baa − 10 ans et GZ bas sur 20 ans) ; abandon si HY − IG > 3,00 ou stress St. Louis > 0.
- 31/12/2026 (rôle imposé : statu quo) : décision IEF du 15/12 **invalidée** (DGS10 5,07 % à la clôture du 29/12, au-dessus de 5,05 %) ; signalée au comité, non modifiée. SHY du mauvais côté (−0,10 % au 30/12, DGS2 4,85 au 29/12, à 20 pb de 5,05). LQD −0,90 % au cours depuis le 15/12, OAS IG 0,96 (30/12) à 6 pb de 0,90. OAS HY 3,56 (30/12), HY − IG 2,60, stress −0,72 (25/12) : non touchés. UUP toujours non rétro-ajusté (21/12 : −2,62 % contre DXY −0,12 %). BIL z +2,7 = volatilité minuscule. Statu quo du crédit maintenu, celui de la duration abandonné. Aucune proposition.

#### Erreurs passées et leçons

- 15/12/2026 : risque de lire les OAS ICE BofA (depuis 2023) comme des extrêmes historiques. Leçon : toujours croiser avec Baa − 10 ans et GZ sur 20 ans avant de parler de « spreads extrêmes ».
- 16/12/2026 : proposé « OAS HY < 4,20 » sans voir qu'il couvre en partie ma paire long LQD / short HYG du 15/12 (relevé par fx-strategist). Leçon : relire mes thèses ouvertes avant de proposer, et dire au comité si deux paris se compensent.
- 16/12/2026 : statu quo appuyé sur des mesures mensuelles (GZ, EBP au 01/11) face à un OAS quotidien. Leçon : dater chaque mesure dans l'argument et ne pas opposer un mensuel à un quotidien sans le dire.
- 17/12/2026 : le pari « OAS HY < 4,20 » (p=0,60, naïve 0,86) était étiqueté statu quo alors que sa probabilité, sous la naïve, en fait un pari baissier sur le crédit. Leçon : comparer p à la naïve avant de nommer le sens d'un pari.
- 17/12/2026 : alertes VTIP z −6,6 / BNDX z −6,3 / EDV z −2,5 ; la section qualité du dossier (« rien à signaler ») ne tranchait pas. Leçon : croiser d'abord les z d'ETF avec les séries macro du fichier d'alertes (aucune en alerte ce jour-là) et ne construire aucune thèse avant d'avoir vérifié la date ex-dividende.
- 17/12/2026 : trois paris ouverts sur un même facteur (crédit qui s'élargit + front court). Leçon : aucun nouveau pari sur ce facteur tant que l'un d'eux n'est pas noté ou invalidé ; HY − IG à 2,86 (16/12), à 14 pb de l'invalidation.
- 18/12/2026 : OAS HY −18 pb (3,71) et IG −4 pb (0,99) au 17/12, réels ; HY − IG revenu à 2,72 (28 pb de l'invalidation). Alertes FLOT/IGOV/SHY/STIP/BIL réglées en une ligne par les jumeaux (IGOV −3,46 % contre BWX −0,17 %, STIP −0,37 % contre VTIP +0,14 %) : détachement iShares. Leçon : les jumeaux d'abord, puis seulement les séries macro ; et vérifier si mon pari SHY est noté sur le cours (détachement = perte mécanique). Aucun nouveau pari (règle du 17/12 tenue).
- 18/12/2026 : le pari LQD négatif est le plus près de son invalidation (10 ans 4,90 % au 16/12 contre 4,70 %), options Bloomberg sur ce niveau. Leçon : surveiller l'invalidation par les taux, pas seulement par le crédit.
- 22/12/2026 (rôle imposé : statu quo) : le risque d'invalidation du pari LQD s'est déplacé. Le 10 ans (4,98 au 18/12) s'est éloigné de 4,70, mais l'OAS IG (0,96 au 21/12) n'est plus qu'à 6 pb de 0,90. Leçon : suivre chaque jour les deux seuils d'une invalidation double. La paire LQD/HYG (non inscrite) est à 7 pb de son abandon (OAS HY 3,50).
- 22/12/2026 : relevé par high-yield-credit-analyst. Mon pari « OAS HY < 4,20 » à 0,60 est baissier par rapport à la naïve, mais comme sa probabilité dépasse 0,5 dans le sens « reste sous », il entre dans les poids comme une vue favorable au crédit. Leçon : formuler un pari dans le sens de son intention, avec une probabilité supérieure à 0,5, sinon les poids le lisent à l'envers. Question posée au comité ; pari non modifié.
- 22/12/2026 : alertes BIL z −7,3, JNK −2,8 et SRLN −2,8 réglées par les jumeaux (BIL −0,34 % contre FLOT −0,00 % et SHY +0,06 %, JNK −0,77 % contre HYG −0,15 %, SRLN −0,56 % contre BKLN −0,02 %) : détachement State Street. Aucune proposition ; règle du 17/12 tenue.
- 23/12/2026 (rôle imposé : statu quo) : décision IEF du 15/12 à 3 pb de son invalidation (10 ans 5,02 % à la clôture du 21/12, dernière disponible, contre 5,05 %), avant le PCE du 23/12. Relevé par high-yield-credit-analyst : mon pari « LQD négatif » à 0,43 est sous 0,5 dans son propre sens, il entre donc dans les poids comme une vue LQD positive. Leçon : le défaut de sens touche deux de mes trois paris (OAS HY et LQD) ; question étendue au comité. Aucune proposition ; règle du 17/12 tenue.
- 23/12/2026 : alertes UUP z −5,3 / UDN z −6,2 réglées en une ligne : UUP −2,62 % le 21/12 contre DXY −0,1 % le même jour (+0,1 % au 23/12 dans le bulletin), UDN −3,64 % au lieu de monter. Détachement Invesco. Leçon : quand deux fonds opposés du même émetteur baissent ensemble, c'est une distribution.
- 28/12/2026 (rôle imposé : statu quo, après la panne du 23 au 28/12) : décision IEF du 15/12 ouverte, non invalidée, mais la dernière clôture du 10 ans dans le dépôt reste 5,02 % au 22/12 (DGS10 et DGS2 sans 23-24/12) ; IEF −1,28 % au cours depuis le 15/12. LQD −0,75 % (du côté de l'énoncé), OAS IG 0,96 au 24/12 à 6 pb de 0,90. SHY −0,15 % contre +0,25 % visé, DGS2 4,85 à 20 pb de 5,05. Relevé par em-debt-analyst : « rien à faire » ne doit pas cacher que deux paris sont du mauvais côté au cours. Leçon : « données à jour » ne veut pas dire séries FRED à jour ; dater chaque clôture d'invalidation et dire au comité qu'un seuil a pu être touché hors du dépôt. CEW z −6,0 réglé par EMLC (−3,42 % contre −0,56 %) : distribution WisdomTree. Aucune proposition.
- 29/12/2026 (rôle imposé : statu quo) : décision IEF à 1 pb de son invalidation (DGS10 5,04 % au 24/12, dernière clôture datée ; FRED sans 28-29/12) alors que les news de 24 h décrivent une baisse des Treasuries. SHY −0,14 % au cours depuis le 15/12 (81,23 → 81,12), DGS2 4,85 à 20 pb de 5,05 ; OAS IG 0,96 au 28/12, à 6 pb de 0,90 ; OAS HY 3,52, HY − IG 2,56. Relevé par fx-strategist : SHY et la décision IEF forment une seule vue sur la duration, et tous deux sont du mauvais côté au cours. Leçon : « non invalidé » sur une clôture de cinq jours veut dire « non mesuré » ; le dire au comité. Contrôle UUP : pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %). Aucune proposition.
- 30/12/2026 (rôle imposé : statu quo) : décision IEF non touchée au 28/12 (DGS10 5,04 %, dernière clôture datée, comme au 24/12), à 1 pb ; 29/12 non mesuré alors qu'IEF clôture à 90,51 (−0,23 %) ; IEF −1,40 % depuis le 15/12. UUP toujours pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %). USD/JPY clôture à 162,58 le 29/12 (pari fx-strategist du mauvais côté sur clôture datée). OAS HY 3,51 au 29/12 : ma paire LQD/HYG du 15/12 est à 1 pb de son abandon (3,50). Stress St. Louis −0,72 au 25/12. Relevé par high-yield-credit-analyst : trois expositions du mauvais côté (SHY, USD/JPY, IEF) derrière « rien à faire ». Leçon : quand une clôture manque, lire le cours de clôture de l'ETF du même jour comme indice de sens et le dire, sans en tirer de verdict. Aucune proposition.
- 31/12/2026 : mes leçons des 22-23/12 (« un pari sous 0,5 entre à l'envers dans les poids ») reposaient sur l'ancienne règle. Sous H64 (direction × 2 × (p − naïve)), « OAS HY < 4,20 » à 0,60 contre 0,85 entre comme une vue d'élargissement, conforme à mon intention ; « LQD négatif » à 0,43 contre 0,40 n'a que 3 points d'écart et n'est pas une opinion. Leçon : juger un pari par son écart à la naïve, pas par sa position autour de 0,5.

#### Sources fiables et pièges

- Piège : sources web de plus de 72 h ou non datées (CME FedWatch de seconde main) ; ne pas les utiliser comme chiffre d'appui.
- Piège : calendrier macro du 15/12 affichant un communiqué du FOMC chaque jour (anomalie à signaler).
- 16/12/2026 : aucune source web taux ou crédit de moins de 72 h trouvée en deux recherches ; les news Bloomberg du dossier (24 h) ont servi d'appui.
- Piège : dans le dossier, taux Treasury datés de deux jours avant le DXY, et adjudications arrêtées au 22/10 (périmées).
- 17/12/2026 : calendrier Vanguard DIVDAT_2026 (dates ex-dividende de décembre non rattachées aux fonds) et calendrier tiers dividendvision (BNDX ex-dividende au 01/12, page de novembre) : ni l'un ni l'autre ne suffit pour dater un détachement ; vérifier la page du fonds chez Vanguard.
- 17/12/2026 : Journal Arta (15/12) utile pour le 10 ans en séance (4,852 % après 4,899 %), fiabilité moyenne (reprend Tradeweb).
- 18/12/2026 : Bloomberg Government (16/12, https://news.bgov.com/banking-law/bond-traders-bet-big-on-december-rally-slashing-10-year-yields) : flux d'options visant un 10 ans sous 4,7 % ; seule source de moins de 72 h trouvée. Résultats Kalshi/Newsquawk utiles pour les niveaux mais de seconde main.
- 22/12/2026 : en deux recherches, rien de moins de 72 h (10 ans AP au 18/12, résultats de 2025 mélangés). Le calendrier SPDR (https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf, non daté) montre un ex-dividende au 22/12/2026 pour certains fonds SPDR, sans citer BIL, JNK ni SRLN dans l'extrait : compatible, pas une preuve. SHV et SGOV sont absents de scan_universe.csv ; jumeau de BIL : FLOT, puis SHY.
- Piège (22/12/2026) : dans la section 4 bis du dossier, la ligne HY − IG est datée du 01/12 alors que sa valeur (2,61) correspond à l'OAS du 21/12.
- 23/12/2026 : Briefs (21/12, https://www.briefs.co/news/10-year-treasury-yield-retakes-5-ahead-of-wednesday-s-pce-re/) donne le 10 ans à 5,016 % le 21/12, de seconde main, cohérent avec le dépôt. Piège : le DXY du bulletin est daté du 23/12 et les taux du 21/12 ; pour comparer à un d1 d'ETF du 21/12, prendre la série DXY du dépôt au même jour.
- 28/12/2026 : en deux recherches, rien de moins de 72 h. Kalkine (https://kalkine.com.au/news/economic-news/why-has-the-10-year-us-yield-held-at-502-after-an-encouraging-20-year-auction) confirme 5,02 % le 22/12, plus de 72 h. Piège : résumé Newsquawk non daté (https://www.newsquawk.com/headlines/treasury-wrap-t-note-futures-h7-settle-7-ticks-lower-at-105-31) sur un « lundi » : non retenu.
- 29/12/2026 : en deux recherches, rien de moins de 72 h. Kalkine (24/12, https://kalkine.com/news/general-news/is-the-10-year-treasury-yield-stuck-near-503-after-a-quiet-christmas-eve) et l'aperçu de l'adjudication 2 ans du 28/12 (https://kalkine.com/news/general-news/what-does-a-usd-69-billion-2-year-treasury-auction-say-about-rate-demand) sont de seconde main et ne donnent aucun résultat. Piège : les adjudications du dossier restent arrêtées au 22/10.
- 30/12/2026 : une recherche (« 10-year Treasury yield December 29 2026 ») : rien de moins de 72 h (pages Kalshi des 21-22/12, articles de 2025) ; non cité.
- 31/12/2026 : une recherche (10 ans au 30/12) : pas de clôture du 30/12 ; Stockanalysis (29/12, https://stockanalysis.com/news/10-year-treasury-yield-highest-year-end/), 5,054 % en début de séance, de seconde main, concordant avec FRED.

### `high-yield-credit-analyst`

#### Thèses ouvertes

- 15/12/2026 (rôle imposé : statu quo) : le portage amortit l'élargissement (HYG −0,6 % pour +62 pb en un mois) ; abandon si OAS HY > 4,20 ou HY − IG > 3,00.

#### Erreurs passées et leçons

- 15/12/2026 : base conditionnelle « après +50 pb en un mois » calculée sur 36 points depuis 2023 seulement. Leçon : une naïve conditionnelle sur une seule phase de marché ne vaut pas preuve ; « HYG > 0 » à 0,70 contre 0,665 n'est pas une idée.
- 18/12/2026 (rôle imposé : baissier) : scénario d'élargissement défendu face à −18 pb d'OAS HY en une séance (fin d'année, liquidité mince, semaine −5 pb, mois +24 pb), mais aucun pari possible sans doubler les trois paris crédit/front court de rates-credit-analyst. J'ai aussi opposé l'EBP au 01/11 à un OAS du 17/12. Leçon : dater et qualifier mensuel contre quotidien ; vérifier le livre avant de chercher un véhicule baissier.
- 22/12/2026 (rôle imposé : baissier) : défendu que les −28 pb d'OAS HY sur la semaine (3,57 au 21/12) sont un resserrement de fin d'année sur volumes minces, contre un stress St. Louis à +0,47 pt sur un mois (au 11/12). Je n'avais aucun déclencheur de moins de 72 h, donc aucun pari, car tout véhicule baissier doublait le livre. Point retenu : le pari « OAS HY < 4,20 » (0,60) entre dans les poids comme une vue favorable, faute d'être formulé dans le sens baissier avec une probabilité supérieure à 0,5. Leçon : contrôler le sens d'un pari dans les poids, pas seulement sa probabilité face à la naïve.
- 22/12/2026 : alertes JNK z −2,8 et SRLN z −2,8 = détachement State Street (JNK −0,77 % contre HYG −0,15 %, SRLN −0,56 % contre BKLN −0,02 %). Leçon du 18/12 confirmée dans l'autre sens : l'émetteur qui détache change, la méthode des jumeaux reste la même.
- 23/12/2026 (rôle imposé : baissier) : défendu que le risque vient des taux (10 ans +16 pb en une semaine à 5,02 au 21/12, taux réel 2,87 au percentile 99) et non des spreads (OAS HY 3,57). Toujours aucun véhicule qui ne double le livre ou ne contredise IEF, ni déclencheur de moins de 72 h. Point retenu : aucun des trois paris à intention baissière (OAS HY 0,60, LQD négatif 0,43, DXY > 106 à 0,55) n'entre dans les poids dans son sens. Leçon : vérifier le sens dans les poids pour tout le livre, pas pour un seul pari.
- 30/12/2026 (rôle imposé : baissier) : risque par les taux (10 ans 5,04 % au 28/12, 29/12 non mesuré, réel 2,87 % percentile 99, MOVE 89,67 +2,78 pt sur la semaine) sur un spread qui ne paie plus le risque (OAS HY 3,51 au 29/12, Baa − 10 ans percentile 7 sur 20 ans au 24/12). Concédé : stress St. Louis −0,72 au 25/12 (en baisse), aucune vue au-dessus de 0,5 dans son propre sens, aucun véhicule qui ne double LQD, l'OAS HY ou IEF. Relevé par rates-credit-analyst : ce canal est déjà dans le livre (invalidation IEF). Leçon : un spread serré n'est pas une probabilité d'élargissement ; sans déclencheur daté, consigner le scénario sans le chiffrer. Aucune proposition.

#### Sources fiables et pièges

- Fiables : mesures larges du dépôt (stress St. Louis, NFCI, EBP) pour distinguer queue CCC et crise d'indice.
- Piège : percentiles d'OAS HY sur 3 ans seulement.
- Piège (18/12/2026) : articles sur la détresse des CCC (Zawya/Reuters, Bloomberg Government, cryptobriefing) datés de septembre-novembre ou non datés ; aucune source spreads de moins de 72 h en deux recherches. Ne pas s'en servir comme chiffre d'appui.
- Piège (18/12/2026) : HYG −0,27 % contre JNK +0,36 % le même jour = détachement iShares, pas un signal de crédit.
- Piège (22/12/2026) : en deux recherches (CCC/spreads, prêts), aucune source de moins de 72 h. Serrari (15/12, chiffres incohérents entre eux), Goodwin Debt Download (17/12), Advisor Perspectives (04/12) : à ne pas utiliser comme chiffre d'appui.
- Fiable (22/12/2026) : `docs/research/quant/models.md`, IC macro crédit de 0,019 sur toute l'histoire (t 0,99) et de 0,136 sur 52 semaines (t 1,6). Le signal macro positif du modèle sur HY n'est pas significatif.
- Piège (23/12/2026) : en deux recherches (spreads HY du 22/12, CCC), rien de moins de 72 h ; Reuters via Kitco (16/12, https://www.kitco.com/news/off-the-wire/2026-12-16/riskiest-us-junk-bonds-signal-mounting-distress-fuel-broader-credit) sur la détresse des CCC a plus de 72 h ; non retenu comme chiffre d'appui.
- Piège (30/12/2026) : une recherche (spreads HY au 29/12) ; rien de moins de 72 h. Bloomberg Government (24/12, https://news.bgov.com/crypto/deep-junk-bond-spreads-at-recession-levels-seen-as-a-false-alarm) a 6 jours ; Zawya, Serrari, Cryptobriefing non datés ou plus anciens : non retenus.

### `em-debt-analyst`

#### Thèses ouvertes

- 28/12/2026 (rôle imposé : baissier) : dollar fort (DXY 106,46 au 28/12), taux réel 10 ans au percentile 99 (2,86 au 22/12) et hausses Fed, BCE, BoJ sur le mois poussent à sortir de l'émergent local (EMLC −0,2 pt/an dans la note calculée). Aucun pari : EMLC négatif double le DXY et UUP, EMB négatif double l'OAS HY et IEF, EMB/EMLC est relatif. Abandon si EMLC monte avec un DXY ferme ; à reprendre si EMLC décroche du DXY hors détachement.

#### Erreurs passées et leçons

- 28/12/2026 (convoqué pour CEW z −6,0) : CEW −3,42 % sur le jour contre EMLC −0,56 % (6,2 fois) et EMB −0,16 % (d1 de scan_universe.csv) ; −2,9 % sur la semaine contre +0,07 %. Distribution de fin d'année WisdomTree, pas un mouvement de change. Leçon (celle du 17/12) : comparer d'abord à EMLC ; un écart de plusieurs fois est une distribution. Le 1 mois et la tendance de CEW portent désormais le détachement.
- 28/12/2026 : relevé par rates-credit-analyst. Ma thèse baissière ne se distingue pas d'un pari dollar tant qu'EMLC suit le DXY (EMLC −0,1 %, EMB +0,1 % sur un mois). Leçon : avant de proposer sur l'émergent local, montrer un écart à l'indice dollar, sinon c'est doubler DXY et UUP.

#### Sources fiables et pièges

- Piège (28/12/2026) : Stockevents (non daté, https://stockevents.app/en/stock/CEW/dividends) projette un ex-dividende CEW au 28/12/2026 de 0,47 $ (comme le 26/12/2025) : compatible, pas une preuve ; vérifier la page WisdomTree du fonds.
- Piège (28/12/2026) : recherche « devises émergentes 28/12 » : rien de moins de 72 h (tableau Reuters du 17/12, articles de mai et d'octobre). Les news du dossier (24 h, roupie au plus bas d'un mois) restent le seul appui frais.
- Fiable : `docs/research/desk/em-debt-analyst.md` (note calculée) et `docs/research/quant/models.md` (IC 52 semaines du portage devises 0,154, t 1,49 ; tendance −0,012).

### `fx-strategist`

#### Thèses ouvertes

- 15/12/2026 (rôle imposé : baissier) : dollar fort et yen à 162 comme catalyseurs d'élargissement des spreads ; abandon si USD/JPY < 158 sans intervention avec OAS HY < 3,60.
- 16/12/2026 (rôle imposé : baissier) : DXY au-dessus de 106,0 au 15/01 (p=0,55, proposé au comité), dollar porté par l'euro (BCE 17/12) plus que par les taux ; abandon si DXY < 105,0 en clôture ou intervention japonaise confirmée.
- 18/12/2026 (rôle imposé : statu quo) : pari USD/JPY < 162 réexaminé après la BoJ (hausse à 1,5 % selon les news du dossier) : 161,65, de nouveau du bon côté au spot ; gardé tel quel. Statu quo appuyé sur le portage (écart 2 ans É.-U. − Japon 2,89). Abandon si USD/JPY repasse durablement au-dessus de 162 sans intervention.
- 29/12/2026 (rôle imposé : baissier) : dollar refuge (frappes sur Cuba, news du dossier de 24 h), yen au plus bas depuis juillet et taux longs en hausse ; DXY 106,66, USD/JPY 162,72 au 29/12. Aucun véhicule sans doubler DXY, USD/JPY ou UUP (gelé). Abandon si DXY < 105,0 en clôture ou intervention japonaise confirmée.
- 31/12/2026 (rôle imposé : baissier) : thèse USD/JPY < 162 **abandonnée** selon mon critère du 18/12 (au-dessus de 162 durablement, sans intervention) : 162,58 le 29/12, 162,74 le 30/12, 162,87 en séance le 31/12. Pari `2026-11-18-fx-strategist-1` non modifié, signalé. DXY 107,00 (30/12) : pari DXY > 106,0 du bon côté, invalidation 105,0 loin. Dollar refuge, réel 2,89 % (percentile 99), MOVE 96,05 : déjà porté par UUP (gelé). Aucune proposition.

#### Erreurs passées et leçons

- 15/12/2026 : défendu un rebond brutal du yen alors que mon pari USD/JPY < 162 (p=0,65) est sous sa naïve (0,69). Leçon : vérifier la cohérence avec mes paris ouverts avant d'argumenter ; en juillet-août 2026 l'intervention n'a pas fait bouger l'OAS HY (2,60-2,87).
- 16/12/2026 : USD/JPY à 162,17, mon pari < 162 est du mauvais côté au spot. Leçon appliquée : thèse dollar passée par l'euro pour rester cohérent ; réexaminer le pari après la BoJ du 18/12, pas avant.
- 16/12/2026 : appui sur la tendance du modèle (UUP, tendance 66 %) alors que l'IC 52 semaines de la tendance devises est de 0,008 (quant/models.md). Leçon : en devises, s'appuyer sur le portage (IC 52 semaines 0,144), pas sur la tendance.
- 18/12/2026 : mon pari DXY > 106,0 (p=0,55, naïve 0,64) est baissier sur le dollar et compense en partie la ligne UUP du livre (8 %). Leçon : ne jamais l'étiqueter « statu quo » ; le dire au comité quand un pari compense une ligne du modèle.
- 23/12/2026 (convoqué pour UUP z −5,3 / UDN z −6,2) : artefact de distribution Invesco. UUP −2,62 % le 21/12 contre DXY −0,1 % le même jour (série du dépôt) et +0,1 % au 23/12 (bulletin) ; UDN −3,64 % au lieu de monter ; FXE +0,28 %, FXY +0,09 %. Leçon : le détachement abîme la tendance UUP (61 % de la ligne), à ne pas lire comme un retournement ; question posée aux quants.
- 23/12/2026 : relevé par rates-credit-analyst. Mon pari DXY > 106,0 à 0,55 (naïve 0,64) a une intention baissière sur le dollar, mais entre dans les poids comme une vue haussière qui renforce UUP au lieu de la compenser (corrige ma note du 18/12). USD/JPY à 161,69 (23/12), à 31 pips du seuil de 162. Aucune proposition : tout pari dollar, euro ou yen doublerait le livre.
- 29/12/2026 : mon pari USD/JPY < 162 (p=0,65, naïve 0,69) est du mauvais côté au point du 29/12 (162,72, peut-être intrajournalier) et du bon côté de 9 pips à la clôture du 28/12 (161,91). Relevé par rates-credit-analyst : la règle veut une clôture datée, et ma thèse dit « durablement au-dessus de 162 » : une séance ne suffit pas. L'écart de taux (portage, IC 52 semaines 0,144) joue contre mon pari. Leçon : un pari de niveau sans invalidation propre ne se surveille que par sa thèse ; écrire un seuil d'invalidation chiffré dès la proposition. Contrôle UUP : pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %), gel maintenu.
- 31/12/2026 : ma correction du 23/12 (« DXY > 106,0 entre comme une vue haussière ») suivait l'ancienne règle. Sous H64, à 0,55 contre une naïve de 0,64, il entre comme une vue baissière sur le dollar et compense en partie UUP, comme je l'écrivais le 18/12. USD/JPY < 162 (0,65 contre 0,69) n'a que 4 points d'écart : pas une opinion. Leçon : relire la règle du modèle dans le code ou docs/MODEL_CHANGELOG.md avant de corriger une note.

#### Sources fiables et pièges

- Piège : chiffres d'intervention contradictoires selon les sources (163 ou 164 en juillet) ; rien de vérifiable à moins de 72 h le 15/12.
- Fiable : MUFG Research, JPY Weekly (14/12/2026) pour les déclarations officielles japonaises ; ne donne aucun niveau d'intervention.
- Piège : analyse mql5 (blog, 14/12/2026) utile pour les niveaux (plus haut annuel DXY 105,76 du 10/12) mais de fiabilité moyenne ; à croiser.
- Piège (18/12/2026) : en deux recherches, aucune source de moins de 72 h sur la décision BoJ ni la réaction du yen (résultats antérieurs à la réunion, blogs crypto) ; seules les news du dossier (24 h) confirment la hausse. Taux BoJ du bulletin (1,23, 16/12) antérieur à la décision.
- 23/12/2026 : communiqué Invesco (19/11/2026, https://www.morningstar.com/news/pr-newswire/20261119ny03052/invesco-provides-estimated-capital-gain-distribution-information-for-2026) : ex-dividende au 21/12 pour les fonds de sa table, sans UUP ni UDN dans l'extrait ; plus de 72 h, compatible, pas une preuve. Agrégateurs (Stockevents, MarketChameleon, Finspry) non datés et contradictoires : piège. FXStreet (21/12, https://fxstreet.com/news/us-dollar-index-softens-below-10650-as-traders-await-us-pce-inflation-release-202612210258) : DXY sous 106,50 avant le PCE ; contexte utile.
- 29/12/2026 : en deux recherches, rien de moins de 72 h sur le yen ou l'intervention. Al Jazeera (16/12, https://www.aljazeera.com/economy/2026/12/16/japans-yen-continues-slide-nearing-low-that-triggered-intervention) et NPR (03/08, https://npr.org/2026/08/03/g-s1-136866/us-dollar-japanese-yen-market-interventions) servent de contexte : intervention conjointe fin juillet au-dessus de 163. Piège : articles Katayama « près de 161,60 » non datés (investinglive) ; non retenus.
- 31/12/2026 : une recherche (intervention sur le yen, fin décembre) : rien de moins de 72 h ; la plus récente est Babypips (04/12, https://www.babypips.com/news/headline-japan-us-send-warning-usd-jpy-nears-160-2026-12-04). Non citée comme appui.


## Extraits du bulletin macro

## 2. Taux et banques centrales (variations en points de base)

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Fed, borne haute | 4,25 | 01/01 | +0 pb | +0 pb | +0 pb |
| SOFR | 4,20 | 30/12 | -1 pb | +3 pb | +17 pb |
| Treasury 2 ans | 4,83 | 30/12 | -2 pb | -2 pb | +9 pb |
| Treasury 10 ans | 5,06 | 30/12 | -1 pb | +4 pb | +13 pb |
| Treasury 30 ans | 5,47 | 30/12 | +1 pb | +6 pb | +16 pb |
| Pente 10 ans - 2 ans | 0,23 | 31/12 | +0 pb | +6 pb | +1 pb |
| Taux réel 10 ans (TIPS) | 2,90 | 30/12 | +1 pb | +4 pb | +12 pb |
| Point mort d'inflation 10 ans | 2,20 | 31/12 | +4 pb | +3 pb | +2 pb |
| Prime de terme 10 ans (ACM) | 0,79 | 31/12 | +8 pb | +13 pb | +13 pb |
| BCE, taux de dépôt | 2,75 | 01/01 | +0 pb | +0 pb | +25 pb |
| Zone euro AAA 2 ans | 3,03 | 29/12 | +2 pb | +5 pb | +1 pb |
| Zone euro AAA 10 ans | 3,34 | 29/12 | +3 pb | +8 pb | +3 pb |
| BoJ, taux au jour le jour | 1,48 | 28/12 | +0 pb | +0 pb | +25 pb |
| JGB 2 ans | 1,89 | 25/12 | +0 pb | +2 pb | +14 pb |
| JGB 10 ans | 2,77 | 25/12 | -1 pb | +3 pb | +6 pb |

## 3. Crédit (points de base), volatilité et stress (points)

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Spread crédit IG (OAS) | 0,96 | 30/12 | +0 pb | -1 pb | +0 pb |
| Spread haut rendement (OAS) | 3,56 | 30/12 | +5 pb | -2 pb | -4 pb |
| VIX | 17,69 | 31/12 | +0,87 pt | +2,01 pt | -1,57 pt |
| VIX 3 mois | 19,12 | 30/12 | +0,67 pt | -1,01 pt | -3,51 pt |
| MOVE (volatilité des taux) | 100,29 | 31/12 | +11,65 pt | +15,24 pt | +9,74 pt |
| Conditions financières (Chicago Fed) | -0,46 | 25/12 | -0,01 pt | -0,03 pt | +0,08 pt |
| Stress financier (St. Louis Fed) | -0,72 | 25/12 | -0,49 pt | -0,66 pt | -0,22 pt |

## 4. Devises et matières premières

| Indicateur | Dernier | Date | 1 jour | 1 semaine | 1 mois |
|---|---|---|---|---|---|
| Dollar (DXY) | 107,44 | 31/12 | +0,4 % | +1,0 % | +2,6 % |
| EUR/USD | 1,06 | 01/01 | -0,4 % | -1,2 % | -2,8 % |
| USD/JPY | 162,55 | 01/01 | +0,1 % | +0,5 % | +1,1 % |
| Brent | 90,33 | 31/12 | +3,8 % | -0,4 % | -4,7 % |
| Or | 3596,70 | 31/12 | +1,8 % | -0,6 % | -0,9 % |

## 4 bis. Conditions financières et spreads, replacés dans leur propre histoire

Percentile : part des observations de la fenêtre inférieures ou égales au dernier point (100 = plus haut de la fenêtre). Écart z : écart à la moyenne de la fenêtre en écarts-types. Fenêtre de 20 ans, ou toute l'histoire disponible si elle est plus courte (OAS ICE BofA : 3 ans sur FRED). Une position statistique, pas une prévision.

| Indicateur | Dernier | Date | Percentile | Écart z | Min. / max. | Depuis |
|---|---|---|---|---|---|---|
| Conditions financières (Chicago Fed, NFCI) | -0,46 | 25/12/2026 | 53 | -0,3 | -0,79 / 3,08 | 2006 |
| Stress financier (St. Louis Fed) | -0,72 | 25/12/2026 | 11 | -0,6 | -1,13 / 9,69 | 2006 |
| Impulsion des conditions financières sur la croissance (Fed, FCI-G 1 an) | 0,16 | 01/11/2026 | 81 | +0,6 | -1,61 / 2,08 | 2006 |
| Prime de risque obligataire excédentaire (Gilchrist-Zakrajšek) | -0,07 | 01/11/2026 | 53 | -0,2 | -0,95 / 3,42 | 2006 |
| Spread de crédit GZ | 1,08 | 01/11/2026 | 12 | -0,9 | 0,83 / 7,84 | 2006 |
| Probabilité de récession 12 mois (modèle EBP) | 17 % | 01/11/2026 | 53 | -0,3 | 2 % / 100 % | 2006 |
| Baa moins Treasury 10 ans | 1,59 | 30/12/2026 | 8 | -1,1 | 1,36 / 6,16 | 2007 |
| Spread IG (OAS ICE BofA) | 0,96 | 30/12/2026 | 85 | +1,0 | 0,73 / 1,21 | 2024 |
| Spread haut rendement (OAS ICE BofA) | 3,56 | 30/12/2026 | 93 | +1,5 | 2,59 / 4,61 | 2024 |
| Pente 10 ans - 3 mois | 0,75 | 31/12/2026 | 35 | -0,4 | -1,89 / 3,83 | 2007 |
| Pente 10 ans - 2 ans | 0,23 | 31/12/2026 | 22 | -0,8 | -1,08 / 2,91 | 2007 |
| Prime de terme 10 ans (ACM) | 0,79 | 31/12/2026 | 72 | +0,4 | -1,67 / 3,56 | 2007 |
| Inflation anticipée 5 ans dans 5 ans | 2,18 | 31/12/2026 | 40 | -0,1 | 0,43 / 3,05 | 2007 |
| Taux réel 10 ans | 2,90 | 30/12/2026 | 99 | +2,1 | -1,19 / 3,15 | 2007 |
| Taux hypothécaire 30 ans | 7,25 | 31/12/2026 | 99 | +1,9 | 2,65 / 7,79 | 2007 |
| VIX | 17,69 | 31/12/2026 | 52 | -0,2 | 9,14 / 82,69 | 2007 |
| MOVE | 100,29 | 31/12/2026 | 72 | +0,4 | 36,62 / 264,60 | 2007 |
| Italie - Allemagne 10 ans (BTP-Bund) | 1,20 | 01/11/2026 | 31 | -0,5 | 0,21 / 5,19 | 2006 |
| France - Allemagne 10 ans (OAT-Bund) | 1,52 | 01/11/2026 | 100 | +3,9 | 0,03 / 1,54 | 2006 |
| Espagne - Allemagne 10 ans | 0,59 | 01/11/2026 | 18 | -0,7 | 0,04 / 5,55 | 2006 |
| États-Unis - Allemagne 10 ans | 1,64 | 01/11/2026 | 61 | +0,5 | -0,80 / 2,75 | 2006 |
| États-Unis - Japon 10 ans | 2,29 | 01/12/2026 | 62 | +0,2 | 0,53 / 3,93 | 2006 |
| Haut rendement - IG (OAS) | 2,60 | 01/12/2026 | 94 | +1,7 | 1,83 / 2,85 | 2024 |

## 5 septies. Adjudications du Trésor américain

Source : Treasury, Fiscal Data (dernière adjudication publiée le 22/10/2026). Taux de couverture (offres / montant) et parts des enchérisseurs indirects (souvent étrangers) et des primary dealers (ce qu'ils doivent absorber), comparés aux 6 adjudications précédentes du même titre.

| Date | Titre | Montant (Md$) | Taux | Couverture (moy. 6) | Indirects (moy. 6) | Dealers (moy. 6) |
|---|---|---|---|---|---|---|
| 08/10 | Bond 30-Year | 22 | 5,618 | 2,54 (2,41) | 70 % (62 %) | 7 % (9 %) |
| 07/10 | Note 10-Year | 39 | 5,300 | 2,77 (2,54) | 78 % (66 %) | 2 % (8 %) |
| 06/10 | Note 3-Year | 58 | 4,932 | 2,62 (2,65) | 55 % (58 %) | 10 % (11 %) |
| 24/09 | Note 7-Year | 44 | 5,085 | 2,42 (2,49) | 49 % (57 %) | 11 % (11 %) |
| 23/09 | FRN 2-Year | 28 | — | 2,63 (3,21) | 59 % (62 %) | 41 % (34 %) |
| 23/09 | Note 5-Year | 70 | 5,033 | 2,21 (2,33) | 47 % (58 %) | 14 % (11 %) |
| 22/09 | Note 2-Year | 69 | 4,787 | 2,63 (2,60) | 49 % (51 %) | 11 % (12 %) |
| 17/09 | TIPS 10-Year | 19 | 2,653 | 2,24 (2,38) | 51 % (60 %) | 11 % (12 %) |
| 15/09 | Bond 20-Year | 13 | 5,420 | 2,57 (2,65) | 52 % (63 %) | 17 % (10 %) |
| 10/09 | Bond 30-Year | 22 | 5,308 | 2,61 (2,38) | 79 % (59 %) | 2 % (10 %) |
| 09/09 | Note 10-Year | 39 | 4,834 | 2,71 (2,50) | 79 % (66 %) | 4 % (9 %) |
| 08/09 | Note 3-Year | 58 | 4,474 | 2,72 (2,62) | 62 % (58 %) | 11 % (13 %) |

