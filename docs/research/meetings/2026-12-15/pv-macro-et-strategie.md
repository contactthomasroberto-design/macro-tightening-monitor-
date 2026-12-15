# Procès-verbal — Desk Macro et stratégie — 15/12/2026

*Membres : `macro-strategist` (responsable), `us-economist` (rôle imposé : scénario baissier), `central-bank-watcher` (rôle imposé : statu quo). Portefeuille modèle sur papier, aucune recommandation à quiconque.*

**Contexte imposé.** Séance en ALERTE de consensus (`docs/dashboard/consensus_check.csv` : 9 paris sur 9 avec une opinion nette sont plus pessimistes que l'histoire). **Donnée suspecte écartée** : le scanner montre EWY −13,9 % et EWT −11,0 % le 15/12 (`docs/research/alerts/latest.md`), alors que SK Hynix (−3,0 %), Samsung (−2,2 %) et le won (−1,2 %) bougent peu le même jour : probable erreur de cotation, non utilisée comme signal de stress. Autre artefact : le calendrier FRED du dossier affiche un « communiqué du FOMC » chaque jour du 15 au 29/12 ; à ignorer.

**Recherches web (6 appels, 2 par membre).** Une seule source datée de moins de 72 h trouvée (Business Today, 13/12, lue en résumé de moteur seulement, la page renvoie 403). Les sources BoJ datent des 6-10/12 : **hors fenêtre de 72 h**, citées comme contexte, pas comme fait du jour.

## 1. Positions

### `macro-strategist` — sa propre lecture : les taux réels sont trop hauts pour l'économie qui ralentit

Le dépôt décrit un régime « croissance en hausse, inflation en hausse » (note desk, facteur inflation +0,68), mais les données des quatre dernières semaines vont dans l'autre sens sur l'activité. Le taux réel 10 ans est à 2,79 % (percentile 99 sur 20 ans, z +2,0) et le taux hypothécaire à 7,23 % (percentile 99) : la politique est restrictive là où elle mord. Côté activité : emplois −6 k en novembre (moyenne 3 mois +47 k), consommation réelle −0,03 % en octobre, Philadelphie −14,6, Dallas −6,6, WEI 3,13 contre 3,76, GDPNow 1,51 contre un nowcast maison de 2,7 %. Côté prix, l'inflation totale reflue (CPI 3,7 % contre 4,1 %), avec des surprises négatives sur l'énergie (−2,5 écarts-types) et le PPI (−1,7) ; le point mort 10 ans a perdu 16 pb en un mois.

Le marché le voit déjà en partie : 10 ans −13 pb en une semaine (4,88 % au 11/12). Une source du 13/12 (Business Today, résumé de moteur) rapporte 4,95 % après −7 pb et le 2 ans à 4,79 % après la conférence de presse de K. Warsh ; l'écart de date avec le dépôt explique sans doute l'écart de niveau. Mais la courbe intègre encore +47 pb de hausses à 12 mois (note `central-bank-watcher` du dépôt : 4,61 % contre 4,14 % effectif), et la même source parle de deux hausses supplémentaires pleinement intégrées d'ici fin 2027.

Ma lecture : le prochain mouvement de taille est une baisse des taux longs nominaux, par retrait partiel de ces hausses intégrées, avec les catalyseurs PCE et PIB du 23/12, l'emploi de début janvier et le CPI de mi-janvier. Les dates comparables sont mitigées (10 ans à 12 mois : −12, −84, +85, +32, −87 pb) : 3 cas sur 5 en baisse, ce n'est pas une loi. Le risque principal est l'inflation sous-jacente : CPI core à +3,6 % annualisé sur 3 mois, au-dessus des 2,9 % sur un an. Confiance modérée (55 %) sur le sens, faible sur l'amplitude. Mon pari ouvert (taux réel 10 ans au-dessus de 2,70 % mi-février, p=0,65 pour une naïve de 0,74) va déjà dans ce sens.

### `us-economist` — scénario baissier imposé : la stagflation, pas la récession propre

Je défends le baissier, et la version la plus dangereuse pour le livre n'est pas une récession qui fait baisser les taux : c'est une stagflation où actions et obligations baissent ensemble. Côté croissance, le dossier suffit : emplois −6 k, surprises d'activité US à −0,17 et en baisse depuis trois mois (+0,03), consommation réelle négative, enquêtes manufacturières négatives, sentiment Michigan −10,4 % sur un an, spread HY à 3,85 (+65 pb en un mois, percentile 98 sur la fenêtre de 3 ans), VIX 24,7. Le cas le plus proche parmi les dates comparables qui finit en récession est 05/2007 (distance 0,77 ; S&P −8,5 % à 12 mois, Baa +140 pb).

Côté inflation, rien ne permet à la Fed de s'arrêter : CPI core +3,6 % annualisé sur 3 mois, PCE core +3,3 % sur un an et +3,6 % sur 3 mois, services CPI au-dessus de leur tendance (+0,8 écart-type), alimentation +1,9. La baisse du CPI total vient de l'énergie, pas du cœur. Une Fed qui a monté le 9/12 avec un chômage à 4,0 % et des inscriptions basses (193 000) peut remonter : le marché l'intègre déjà (+47 pb à 12 mois). Dans ce scénario, le 10 ans repart vers 5 % par la prime de terme (0,56, en baisse de 9 pb sur un mois, donc de la marge pour remonter), et la corrélation actions-obligations positive sur 52 semaines (pari `risk-manager` du 18/11) prive le livre de sa couverture obligataire.

Contre moi : la probabilité de récession reste basse (probit 8 %, EBP 17 %), la règle de Sahm est à 0,00, les inscriptions ne montent pas, et le CLI OCDE US est encore au-dessus de 100 (100,94). Confiance dans le scénario : 25-30 %. Recherches : rien de daté de moins de 72 h sur les ventes au détail de novembre (publication attendue le 15/12) ; les articles sur la BoJ trouvés datent des 6-10/12.

### `central-bank-watcher` — statu quo imposé : la BoJ fait ce qui est prévu, la Fed attend, rien d'autre ne bouge

Le statu quo est le scénario le plus probable d'ici fin janvier. La Fed a monté le 9/12 (borne haute 4,25 %, +25 pb sur un mois) ; elle n'a pas de raison d'agir avant sa réunion de fin janvier (date à vérifier), et rien dans le calendrier des 14 jours ne la force. La BCE est à 2,50 % sans variation sur un mois ; la BNS à 0,00 %. La seule décision attendue est celle de la BoJ les 17-18/12 : un sondage Reuters (1er-9/12, 70 économistes sur 70) attend 1,25 % → 1,50 % (FXStreet, 09/12 ; Investinglive, 06/12, qui rapporte que la BoJ en a informé le gouvernement selon Kyodo). Ces sources ont plus de 72 h : contexte, pas fait du jour. Si la hausse a lieu, le call rate (1,23 % au 11/12) passera au-dessus de 1,40 % et mon pari du 18/11 (p=0,70, naïve 0,05) se réalisera : c'est la naïve, purement historique, qui sous-estime ici un événement annoncé.

Pour les taux US, le statu quo veut dire un 10 ans entre 4,75 et 5,00 % : la baisse de 13 pb de la semaine efface à peine la hausse antérieure (10 ans −10 pb sur un mois seulement). Un IEF qui ne fait que porter son rendement gagnerait environ 0,5 % en cinq semaines (4,8 % × 38/365, calcul approché), pas davantage. Les conditions financières restent neutres (NFCI −0,42, percentile 59 ; stress St. Louis −0,45) : aucune urgence. Ce que j'attends : un marché qui garde ses +47 pb intégrés, puisque ni la Fed ni les données ne les contredisent avant le CPI de mi-janvier. Confiance : 50 % dans un statu quo strict d'ici le 22/01.

## 2. Critique croisée (un tour)

**`macro-strategist` → `us-economist`** : la stagflation est le bon adversaire de ma thèse, mais les chiffres du dossier la contredisent en partie : surprises d'inflation US de +0,62 à +0,16 en un mois, PPI −1,7 et biens core −0,9 ; seuls les services et l'alimentation surprennent en hausse. Et une prime de terme à 0,56 au percentile 60 n'est pas une prime comprimée. Ton scénario exige une réaccélération que les données de novembre ne montrent pas encore.

**`us-economist` → `macro-strategist`** : tu appelles « ralentissement » un mois d'emplois négatif avec des inscriptions à 193 000 et un chômage en baisse (4,0 contre 4,1). Une seule donnée ne fait pas un cycle. Et ton pari d'obligations à la hausse, avec une corrélation actions-obligations positive, n'est pas une couverture : si les actions baissent par l'inflation, IEF baisse aussi. Mets l'invalidation sur l'inflation, pas seulement sur le taux.

**`central-bank-watcher` → `macro-strategist`** : ton seuil de +1 % sur IEF exige environ −7 pb de taux au-delà du portage ; c'est atteignable, mais le marché a déjà fait −13 pb en une semaine. Tu achètes après le mouvement. Et tes catalyseurs (PCE, emploi) tombent pendant les fêtes, quand la liquidité est faible : des mouvements bruyants dans les deux sens.

**`macro-strategist` → `central-bank-watcher`** : d'accord pour la BoJ, mais ton statu quo sur la Fed ignore que le prix de marché, lui, n'est pas statique : +47 pb intégrés, c'est un pari sur deux hausses que les données d'activité ne soutiennent pas aujourd'hui. Le statu quo de la Fed n'est pas le statu quo de la courbe.

## 3. Sources

- Dépôt : `docs/research/meetings/2026-12-15/dossier-macro-et-strategie.md` ; `docs/research/desk/{macro-strategist,us-economist,central-bank-watcher}.md` (15/12, 17:05 UTC) ; `docs/research/analogs/latest.md` ; `docs/research/alerts/latest.md` ; `docs/dashboard/bets_live.csv`, `consensus_check.csv`, `why.csv` ; `config/house_views.yaml`.
- Business Today (Malaisie), « Hawkish Fed vs dovish Warsh », 13/12/2026 — https://www.businesstoday.com.my/2026/12/13/hawkish-fed-vs-dovish-warsh/ (page en 403, chiffres repris du résumé du moteur de recherche : seconde main, à confirmer).
- FXStreet, « BoJ to raise rates by a quarter point in December — Reuters poll », 09/12/2026 — https://www.fxstreet.com/news/boj-to-raise-rates-by-a-quarter-point-in-december-reuters-poll-202612092334 (hors fenêtre 72 h).
- Investinglive, « BOJ tells Tokyo it will lift rates to 1.5% next week, with 2% in sight by June », 06/12/2026 — https://investinglive.com/central-banks/boj-tells-tokyo-it-will-lift-rates-to-1-5-next-week-with-2-in-sight-by-june/ (hors fenêtre 72 h).
- Recherche sur les ventes au détail de novembre 2026 : aucun résultat daté de moins de 72 h.
