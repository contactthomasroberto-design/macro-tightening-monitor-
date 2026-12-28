# PV — Réunion de desk « Taux, crédit et changes » — 28/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Entrée unique : `dossier-taux-credit-et-changes.md` (les tableaux y restent, ce PV y renvoie). Présents : `rates-credit-analyst` (inscrit à l'ordre du jour, plus ancien, rédige la synthèse, rôle imposé : statu quo) et `em-debt-analyst` (convoqué pour l'alerte CEW z −6,0, rôle imposé : scénario baissier). `high-yield-credit-analyst` et `fx-strategist`, inscrits au dossier, ne sont pas convoqués. Première séance après la panne de données du 23 au 28/12.*

## 0. CEW : distribution de fin d'année avant toute thèse

**CEW −3,42 % sur le jour (d1 de `docs/dashboard/scan_universe.csv`, 28/12) contre EMLC −0,56 % : un écart de 6,2 fois. C'est une distribution de fin d'année WisdomTree, pas un mouvement des devises émergentes (leçon du 17/12).**

Le reste confirme. EMB fait −0,16 % (22 fois moins). Sur la semaine, CEW fait −2,9 % quand EMLC fait +0,07 % (w1, même fichier). Aucune série macro n'est en alerte (`docs/research/alerts/latest.md`, section « Séries macro »). Le DXY gagne +0,4 % sur un jour (bulletin, section 4, 28/12) : il y a bien une pression sur les devises à risque (news du dossier : roupie au plus bas d'un mois, « risk-sensitive currencies slide »), mais elle explique un mouvement de l'ordre d'EMLC, pas −3,4 %.

Source web (em-debt-analyst) : Stockevents (non daté, https://stockevents.app/en/stock/CEW/dividends) projette un ex-dividende CEW au 28/12/2026 de 0,47 $ par part, comme le 26/12/2025. Agrégateur non daté, déjà classé piège le 23/12 : **compatible, pas confirmé**, aucun chiffre d'appui. CEW est hors univers : rien à corriger dans le livre ; signalé à `data-quality-engineer` pour la tendance et le 1 mois de CEW, qui portent désormais le détachement.

## 1. Position de `em-debt-analyst` (convoqué, scénario baissier)

Une fois l'artefact écarté, le scénario baissier sur l'émergent tient sur le dollar et sur les taux américains, pas sur CEW. Le DXY est à 106,46 (28/12, +2,7 % sur un mois), USD/JPY à 162,67 (28/12), au-dessus du seuil de 162. Le 10 ans américain est à 5,02 (22/12), le taux réel 10 ans à 2,86 (22/12, percentile 99 sur 20 ans, section 4 bis). La Fed a monté de 25 pb sur le mois (borne haute 4,25, 28/12), la BCE et la BoJ aussi. C'est un cadre classique de sorties de l'émergent local.

La note calculée (`docs/research/desk/em-debt-analyst.md`, 28/12) va dans ce sens sans le trancher : EMLC est la moins attractive des deux lignes (−0,2 pt/an), 12 mois −2,1 %, à −6 % de son plus haut ; EMB est à +0,1 pt/an. Le dollar large (indice du dépôt) est à 126, z +1,6 sur un mois. En devises, seul le portage a un IC 52 semaines utile (0,154, t 1,49 ; tendance −0,012, `docs/research/quant/models.md`).

Je ne propose pourtant aucun pari. Un « EMLC finit négatif » est d'abord une position dollar : il double le pari DXY > 106,0 et la ligne UUP. Un pari baissier sur EMB double l'OAS HY (EMB a une corrélation SPY de 0,60) et la duration de la décision IEF. Un long EMB / short EMLC, proposé par la note, est un pari relatif : exclu.

Recherches web (2) : distribution CEW (point 0) et devises émergentes du 28/12. La seconde ne rend rien de moins de 72 h (tableau Reuters du 17/12, articles de mai et d'octobre) : aucun chiffre d'appui. Confiance faible, faute de source fraîche.

Question pour l'équipe quant : peut-on neutraliser le détachement CEW du 28/12 dans sa tendance, comme pour UUP le 21/12 ?

## 2. Position de `rates-credit-analyst` (statu quo)

Le livre n'a pas à bouger. Les données sont à jour, mais le 10 ans et le 2 ans de FRED (DGS10, DGS2) s'arrêtent au 22/12 dans `snapshot/live/data.parquet` : les clôtures des 23 et 24/12 ne sont pas encore publiées.

**Décision IEF du 15/12 (« IEF au-dessus de 0 au 22/01 », p=0,62) : ouverte, non invalidée. Le 10 ans a clôturé à 5,02 % le 22/12, dernière clôture disponible, à 3 pb du seuil de 5,05 %.** Au cours, IEF fait −1,28 % depuis le 15/12 (91,83 → 90,65 au 28/12, hors coupons) : la décision est du mauvais côté. Kalkine (https://kalkine.com.au/news/economic-news/why-has-the-10-year-us-yield-held-at-502-after-an-encouraging-20-year-auction) confirme 5,02 % le 22/12, mais l'article a plus de 72 h.

- Pari LQD négatif au 22/01 (p=0,43) : LQD −0,75 % au cours depuis le 15/12 (103,61 → 102,82 au 28/12), du côté de l'énoncé. Invalidation : OAS IG à 0,96 (24/12), à 6 pb de 0,90 ; 10 ans à 32 pb au-dessus de 4,70. Rappel : à 0,43, il entre dans les poids comme une vue LQD positive.
- Pari SHY > +0,25 % au 15/01 (p=0,58) : SHY −0,15 % au cours depuis le 15/12 (81,23 → 81,11). La baisse du 17/12 peut être le détachement iShares vu le 18/12 : à vérifier sur la règle de notation. DGS2 à 4,85 (22/12), à 20 pb de 5,05.
- OAS HY 3,53 (24/12), à 67 pb sous 4,20 ; HY − IG 2,57 (même valeur que la section 4 bis, datée là du 01/12 : même piège que le 22/12), à 43 pb de 3,00 ; stress St. Louis −0,24 (18/12).

Le MOVE gagne 7,56 points sur le jour (90,29, 28/12) : l'invalidation IEF est le risque du livre, pas le crédit. Je ne propose rien : tout pari taux double IEF, SHY ou LQD (règle du 17/12 tenue).

Recherches web (2) : 10 ans du 26/12 et séance du 28/12. Rien de daté de moins de 72 h ; un résumé Newsquawk non daté (https://www.newsquawk.com/headlines/treasury-wrap-t-note-futures-h7-settle-7-ticks-lower-at-105-31) décrit des T-notes vendus un lundi : non retenu.

## 3. Critique croisée

**`em-debt-analyst` à `rates-credit-analyst`** : ton statu quo ne dit pas que deux paris du livre sont déjà du mauvais côté au spot : IEF (−1,28 %) et SHY (−0,15 %), sans compter USD/JPY à 162,67 contre 162. « Rien à faire » est défendable, « rien ne se passe » ne l'est pas. Et tu n'as pas la clôture du 10 ans des 23-24/12 : 3 pb de marge sur une donnée vieille de six jours, avec un MOVE en hausse, ce n'est pas une marge connue. Le comité doit savoir que l'invalidation IEF a pu être touchée sans que le dépôt le voie.

**`rates-credit-analyst` à `em-debt-analyst`** : ton baissier reste sans déclencheur ni source de moins de 72 h, et tu l'admets. Le dollar fort est déjà dans le livre deux fois (UUP 8 %, pari DXY). L'émergent n'a rien fait que le dollar n'explique : EMLC −0,1 % et EMB +0,1 % sur un mois (note calculée du 28/12). Tant qu'EMLC ne décroche pas du DXY, ta thèse n'est qu'une autre façon d'acheter le dollar.
