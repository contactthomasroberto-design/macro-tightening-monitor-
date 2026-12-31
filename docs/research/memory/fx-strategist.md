# Mémoire — Stratégiste changes (`fx-strategist`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 (rôle imposé : baissier) : dollar fort et yen à 162 comme catalyseurs d'élargissement des spreads ; abandon si USD/JPY < 158 sans intervention avec OAS HY < 3,60.
- 16/12/2026 (rôle imposé : baissier) : DXY au-dessus de 106,0 au 15/01 (p=0,55, proposé au comité), dollar porté par l'euro (BCE 17/12) plus que par les taux ; abandon si DXY < 105,0 en clôture ou intervention japonaise confirmée.
- 18/12/2026 (rôle imposé : statu quo) : pari USD/JPY < 162 réexaminé après la BoJ (hausse à 1,5 % selon les news du dossier) : 161,65, de nouveau du bon côté au spot ; gardé tel quel. Statu quo appuyé sur le portage (écart 2 ans É.-U. − Japon 2,89). Abandon si USD/JPY repasse durablement au-dessus de 162 sans intervention.
- 29/12/2026 (rôle imposé : baissier) : dollar refuge (frappes sur Cuba, news du dossier de 24 h), yen au plus bas depuis juillet et taux longs en hausse ; DXY 106,66, USD/JPY 162,72 au 29/12. Aucun véhicule sans doubler DXY, USD/JPY ou UUP (gelé). Abandon si DXY < 105,0 en clôture ou intervention japonaise confirmée.
- 31/12/2026 (rôle imposé : baissier) : thèse USD/JPY < 162 **abandonnée** selon mon critère du 18/12 (au-dessus de 162 durablement, sans intervention) : 162,58 le 29/12, 162,74 le 30/12, 162,87 en séance le 31/12. Pari `2026-11-18-fx-strategist-1` non modifié, signalé. DXY 107,00 (30/12) : pari DXY > 106,0 du bon côté, invalidation 105,0 loin. Dollar refuge, réel 2,89 % (percentile 99), MOVE 96,05 : déjà porté par UUP (gelé). Aucune proposition.

## Erreurs passées et leçons

- 15/12/2026 : défendu un rebond brutal du yen alors que mon pari USD/JPY < 162 (p=0,65) est sous sa naïve (0,69). Leçon : vérifier la cohérence avec mes paris ouverts avant d'argumenter ; en juillet-août 2026 l'intervention n'a pas fait bouger l'OAS HY (2,60-2,87).
- 16/12/2026 : USD/JPY à 162,17, mon pari < 162 est du mauvais côté au spot. Leçon appliquée : thèse dollar passée par l'euro pour rester cohérent ; réexaminer le pari après la BoJ du 18/12, pas avant.
- 16/12/2026 : appui sur la tendance du modèle (UUP, tendance 66 %) alors que l'IC 52 semaines de la tendance devises est de 0,008 (quant/models.md). Leçon : en devises, s'appuyer sur le portage (IC 52 semaines 0,144), pas sur la tendance.
- 18/12/2026 : mon pari DXY > 106,0 (p=0,55, naïve 0,64) est baissier sur le dollar et compense en partie la ligne UUP du livre (8 %). Leçon : ne jamais l'étiqueter « statu quo » ; le dire au comité quand un pari compense une ligne du modèle.
- 23/12/2026 (convoqué pour UUP z −5,3 / UDN z −6,2) : artefact de distribution Invesco. UUP −2,62 % le 21/12 contre DXY −0,1 % le même jour (série du dépôt) et +0,1 % au 23/12 (bulletin) ; UDN −3,64 % au lieu de monter ; FXE +0,28 %, FXY +0,09 %. Leçon : le détachement abîme la tendance UUP (61 % de la ligne), à ne pas lire comme un retournement ; question posée aux quants.
- 23/12/2026 : relevé par rates-credit-analyst. Mon pari DXY > 106,0 à 0,55 (naïve 0,64) a une intention baissière sur le dollar, mais entre dans les poids comme une vue haussière qui renforce UUP au lieu de la compenser (corrige ma note du 18/12). USD/JPY à 161,69 (23/12), à 31 pips du seuil de 162. Aucune proposition : tout pari dollar, euro ou yen doublerait le livre.
- 29/12/2026 : mon pari USD/JPY < 162 (p=0,65, naïve 0,69) est du mauvais côté au point du 29/12 (162,72, peut-être intrajournalier) et du bon côté de 9 pips à la clôture du 28/12 (161,91). Relevé par rates-credit-analyst : la règle veut une clôture datée, et ma thèse dit « durablement au-dessus de 162 » : une séance ne suffit pas. L'écart de taux (portage, IC 52 semaines 0,144) joue contre mon pari. Leçon : un pari de niveau sans invalidation propre ne se surveille que par sa thèse ; écrire un seuil d'invalidation chiffré dès la proposition. Contrôle UUP : pas rétro-ajusté (−2,62 % le 21/12 contre DXY −0,12 %), gel maintenu.
- 31/12/2026 : ma correction du 23/12 (« DXY > 106,0 entre comme une vue haussière ») suivait l'ancienne règle. Sous H64, à 0,55 contre une naïve de 0,64, il entre comme une vue baissière sur le dollar et compense en partie UUP, comme je l'écrivais le 18/12. USD/JPY < 162 (0,65 contre 0,69) n'a que 4 points d'écart : pas une opinion. Leçon : relire la règle du modèle dans le code ou docs/MODEL_CHANGELOG.md avant de corriger une note.

## Sources fiables et pièges

- Piège : chiffres d'intervention contradictoires selon les sources (163 ou 164 en juillet) ; rien de vérifiable à moins de 72 h le 15/12.
- Fiable : MUFG Research, JPY Weekly (14/12/2026) pour les déclarations officielles japonaises ; ne donne aucun niveau d'intervention.
- Piège : analyse mql5 (blog, 14/12/2026) utile pour les niveaux (plus haut annuel DXY 105,76 du 10/12) mais de fiabilité moyenne ; à croiser.
- Piège (18/12/2026) : en deux recherches, aucune source de moins de 72 h sur la décision BoJ ni la réaction du yen (résultats antérieurs à la réunion, blogs crypto) ; seules les news du dossier (24 h) confirment la hausse. Taux BoJ du bulletin (1,23, 16/12) antérieur à la décision.
- 23/12/2026 : communiqué Invesco (19/11/2026, https://www.morningstar.com/news/pr-newswire/20261119ny03052/invesco-provides-estimated-capital-gain-distribution-information-for-2026) : ex-dividende au 21/12 pour les fonds de sa table, sans UUP ni UDN dans l'extrait ; plus de 72 h, compatible, pas une preuve. Agrégateurs (Stockevents, MarketChameleon, Finspry) non datés et contradictoires : piège. FXStreet (21/12, https://fxstreet.com/news/us-dollar-index-softens-below-10650-as-traders-await-us-pce-inflation-release-202612210258) : DXY sous 106,50 avant le PCE ; contexte utile.
- 29/12/2026 : en deux recherches, rien de moins de 72 h sur le yen ou l'intervention. Al Jazeera (16/12, https://www.aljazeera.com/economy/2026/12/16/japans-yen-continues-slide-nearing-low-that-triggered-intervention) et NPR (03/08, https://npr.org/2026/08/03/g-s1-136866/us-dollar-japanese-yen-market-interventions) servent de contexte : intervention conjointe fin juillet au-dessus de 163. Piège : articles Katayama « près de 161,60 » non datés (investinglive) ; non retenus.
- 31/12/2026 : une recherche (intervention sur le yen, fin décembre) : rien de moins de 72 h ; la plus récente est Babypips (04/12, https://www.babypips.com/news/headline-japan-us-send-warning-usd-jpy-nears-160-2026-12-04). Non citée comme appui.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

2 en cours, 0 notés.

- 2026-11-18 → 2027-01-15 · p=0.65 · **en cours** · USD/JPY reste sous 162 mi-janvier (BoJ et risque d'intervention).
- 2026-12-16 → 2027-01-15 · p=0.55 · **en cours** · Le DXY reste au-dessus de 106,0 le 15/01. Invalidation : DXY sous 105,0 en clôture, ou intervention japonaise confirmée.

<!-- auto:end -->
