# Leçons du comité

Mémoire de l'équipe : ce que les paris notés, les revues de pertes et les verdicts du laboratoire ont appris.
Le comité la relit au début de chaque séance et y ajoute au plus 3 leçons par soir, chacune datée, sourcée
(pari, revue de perte ou hypothèse concernés) et formulée comme une règle de conduite vérifiable.

## 2026-11-17
- **Vérifier que chaque famille de signaux produit vraiment des vues avant d'interpréter un backtest.** La
  famille « régime » était vide depuis sa création (bug d'alignement des dates, corrigé en 0.3.1) : les
  verdicts H33-H44 du jour avaient été obtenus sans elle. Source : docs/MODEL_CHANGELOG.md, 0.3.1.
- **La complexité ne se justifie que par les preuves.** La v0.3 (shorts, 51 instruments, hebdomadaire) ne bat
  pas la variante simple façon v0.2 ; le put S&P 500 et les shorts n'apportent rien de mesurable (H33-H35).
- **Séparer la performance du biais de sélection.** Un tiers de l'avantage de Sharpe venait des six valeurs
  choisies en 2026 (H39) : toujours lire le chiffre « sans les choix de 2026 ».
- **Des paris corrélés ne se confirment pas** (15/12/2026). Trois membres arrivaient à 0,60-0,70 sur SPY avec la
  même arithmétique de volatilité, et deux sur LQD avec le même article Reuters : compter une seule vue, pas trois.
- **Une probabilité sous 0,5 n'est pas un pari contre le modèle** (15/12/2026). « LQD sous 0 à 0,45 » dit que le
  modèle a raison sur le signe : enregistrer pour le Brier, ne pas agir.

## 2026-12-15 (séance du soir)
- **Enregistrer une décision du côté où sa probabilité dépasse 0,5.** Le modèle lit une décision du CIO comme
  `direction × (2p − 1)` sans regarder le seuil ni la naïve (`committee_scores`, src/macro/portfolio.py) :
  « VIXM sous −5 % à 0,38 » y entrerait comme une vue positive sur VIXM, et « IEF au-dessus de +1 % à 0,46 »
  comme une vue négative sur IEF, à l'inverse de l'intention. Toute proposition sous 0,5 est donc reformulée
  (seuil déplacé, probabilité recalculée et comparée à sa propre naïve) avant d'être adoptée ; le pari de
  l'auteur reste enregistré tel quel. Source : débat 2 du soir, décisions 2026-12-15-chief-investment-officer-4
  et -5, hypothèse H64 (docs/research_log.md).

## 2026-12-16 (séance du soir)
- **Lire la probabilité contre la naïve avant de lire le récit.** Trois propositions sur sept disaient l'inverse
  de leur thèse : « DXY au-dessus de 106 » à 0,55 pour une naïve de 0,63 est baissier sur le dollar, « OAS HY sous
  4,20 » à 0,60 pour 0,847 donne 40 % de risque d'élargissement au lieu de 15 %, « MNA positif » à 0,60 pour
  0,606 ne dit rien. Le comité commence donc par la colonne `edge` de docs/dashboard/proposals_check.csv.
  Source : propositions du 16/12, débat 2 du soir.
- **Le contrôle d'un biais commun se fait sur le facteur de risque, pas sur la phrase.** Les quatre synthèses
  concluaient « pas un biais commun » avec la même formule ; AGG proposé le 16/12 et la décision IEF du 15/12 ont
  une corrélation quotidienne de 0,98 : un seul pari. Avant d'adopter, mesurer la corrélation au livre des
  décisions ouvertes. Source : avocat du diable du 16/12, décision 2026-12-15-chief-investment-officer-4.

## 2026-12-17 (séance du soir)
- **Une probabilité sous la naïve dit l'inverse de la thèse : le desk doit le voir avant le comité.** Deux soirs
  de suite, la moitié des propositions s'est retournée contre son auteur (DXY et OAS HY le 16/12, DGS2 et VIX le
  17/12 : « DGS2 au-dessus de 4,50 % à 0,60 » pour une naïve de 0,87 parie en fait sur une baisse des taux). Règle :
  la synthèse écrit dans `rationale` si l'auteur juge l'événement plus ou moins probable que l'histoire, et le
  comité rejette toute proposition dont l'écart à la naïve est de signe contraire. Source : proposals_check.csv
  du 16 et du 17/12, débat 1 du 17/12 (retrait de DGS2 par son auteur).
- **Avant de lire une alerte sur un ETF, la comparer à son jumeau d'un autre émetteur.** Le 17/12, VTIP (−1,60 %)
  contre STIP (−0,13 %), BND (−0,83 %) contre AGG (−0,40 %) et EDV (−3,31 %) contre TLT (−1,30 %) : une distribution
  de fin d'année Vanguard non ajustée, pas un mouvement de marché. Source : scan_universe.csv, docs/engineering/bugs.md.

## 2026-12-18 (comité complet)
- **Une condition de levée doit rester compatible avec la limite qui a motivé l'action.** Le derisk ×0,90 du
  15/12, motivé par un stress « crise de crédit » au-delà de la limite de 15 %, prévoyait une levée « si le
  S&P 500 dépasse 7 300 ». Le S&P 500 a clôturé à 7 301,33 le 18/12, alors que le stress calculé avec le derisk
  est encore à −13,8 %, soit environ −15,3 % sans lui. Lever l'action aurait recréé le dépassement. Une condition
  de levée se formule désormais sur la limite elle-même (stress recalculé sans l'action), pas sur un niveau de
  marché. Source : archive/committee_actions.csv, calcul `portfolio` du 18/12 (forward_stress).
- **Un pari sur un ETF coté en dollars compte le change.** Quand le yen gagne plus de 2 % en six semaines, les
  actions japonaises baissent en yen dans 70 % des cas, mais EWJ ne finit négatif en dollars que dans 33 % des
  cas (10 ans du dépôt, avocat du diable du 18/12). Une thèse « BoJ restrictive donc EWJ en baisse » oublie que la
  même BoJ soutient le yen. Source : docs/research/committee/2026-12-18/avocat-du-diable.md.

## 2026-12-22 (séance du soir)
- **Une invalidation de niveau se vérifie sur la clôture du jour de la décision.** La décision
  `2026-12-15-chief-investment-officer-1` (« SPY au-dessus de −3 % », invalidation « S&P 500 sous 6 910 en
  clôture ») a été écrite le 15/12 au soir avec la clôture du 14/12 (6 984,58). Le S&P avait déjà clôturé à
  6 893,46 le 15/12 (snapshot/live/data.parquet) : l'invalidation était touchée le jour même. Règle : le comité du
  soir lit la clôture du jour avant d'écrire un seuil de niveau ; si elle n'est pas encore dans le dépôt, il
  écrit l'invalidation en pourcentage depuis la clôture de la veille, et il le dit.
- **Un stress prospectif à chocs fixes ne baisse pas quand le marché se détend.** Le scénario « crise de crédit »
  est passé de −13,8 % à −14,4 % avec le derisk entre le 18 et le 22/12 alors que l'OAS HY se resserrait (3,71 à
  3,57). Une condition de levée « stress recalculé sous 14 % » ne dépend donc que du livre, jamais du marché ; et
  une estimation proportionnelle de l'effet d'un derisk (−15,3 % le 18/12) sous-estimait le vrai chiffre (−16,5 %).
  Source : avocat du diable du 22/12.

## 2026-12-23 (séance du soir)
- **Une série de taux directeur n'annonce pas une décision le jour même : vérifier le communiqué daté.** Le
  17/12, la note du comité a écrit « dépôt BCE à 2,50 %, inchangé » d'après la série EA_DFR, qui n'enregistre une
  décision qu'à sa date d'effet (2,75 % le 23/12 pour une hausse décidée le 17/12) ; même retard pour la BoJ
  (JP_CALL_D à 1,48 % le 21/12 pour une décision du 18/12). Le jour d'une réunion de banque centrale, le comité cite
  le communiqué ou une source datée de moins de 72 h, ou écrit « décision non vérifiée » ; il ne conclut jamais
  « inchangé » d'après la série. Source : synthèse macro du 23/12, erratum dans docs/research/daily/2026-12-17.md.

## 2026-12-24 (séance du soir)
- **Une action à échéance fixe se renouvelle avant une période où la séance peut manquer, jamais le jour même.**
  Le derisk du 15/12 expirait le 29/12, entre deux jours fériés, pendant une panne de données et après une semaine
  où deux séances avaient été perdues (21/12). Laisser l'échéance tomber aurait ramené le livre au-delà de la limite
  de stress au premier rééquilibrage, sans décision. Règle : quand une action motivée par une limite expire dans
  moins de 5 jours ouvrés et que les données ou l'agenda sont incertains, le comité la renouvelle avec une
  condition de levée sur la limite, et le comité suivant garde le pouvoir de la lever. Source : action du 24/12,
  avocat du diable du 24/12.

## 2026-12-28 (séance du soir)
- **Une distribution non ajustée sur une ligne détenue se gèle, elle ne se discute pas.** Après les Vanguard (17/12),
  les iShares (18/12), KraneShares et State Street (22/12) et Invesco (21-23/12), BIL a été rétro-ajusté en six jours,
  mais UUP et KMLM ne l'étaient toujours pas sept jours après. Règle : dès qu'une ligne détenue montre un écart de
  plusieurs fois avec son jumeau d'un autre émetteur, le comité la gèle (`freeze`) jusqu'à la correction de la série,
  avec une levée écrite sur le rendement du jour de détachement. Source : action du 28/12 sur UUP et KMLM, avocat du
  diable du 28/12.

## 2026-12-30 (séance du soir)
- **Correction de la leçon du 15/12 : depuis la version 0.4.2 du 16/12 (H64), la famille « comité » lit une
  décision comme `direction × 2 × (p − naïve)`.** Une vue baissière à 0,48 contre une naïve de 0,38 entre donc
  correctement comme une vue négative ; il n'est plus nécessaire de la reformuler au-dessus de 0,5. Le seul critère
  est l'écart à la naïve (5 points au moins). Les notes des 17 au 28/12 ont raisonné sur l'ancienne règle et ont
  rejeté EWJ (18/12) en partie à tort. Règle : avant de citer le comportement du modèle, le comité relit le code ou
  docs/MODEL_CHANGELOG.md, pas une leçon. Source : src/macro/portfolio.py (`committee_scores`), avocat du diable du
  30/12.
- **Une invalidation écrite en texte libre n'est surveillée par personne.** L'invalidation du pari XLF, touchée le
  23/12, a été relevée le 30/12 ; celle de la décision SPY du 15/12 était touchée le jour même et la décision pèse
  toujours dans les poids. Tant que l'invalidation n'est pas lisible par la machine, chaque desk vérifie à chaque
  séance les invalidations de ses paris ouverts contre la dernière clôture datée. Source : synthèse secteurs du
  30/12, avocat du diable du 30/12.

## 2026-12-31 (séance du soir)
- **Un pari gagné pour une autre raison que la thèse est juste au Brier et faux au post-mortem.** Le pari CPER de
  `metals-analyst` (« rebond après z −2,3 ») gagne parce qu'un droit de douane de 15 % sur le cuivre importé aux
  États-Unis a fait monter CPER de 10,4 % le 31/12 (synthèse secteurs) ; le pari Fed de `central-bank-watcher` a
  gagné sur une hausse déjà annoncée. Le score se compte tel quel, mais le post-mortem écrit « bonne réponse,
  mauvaise raison », et le comité ne lit pas ces succès comme du talent. Source : post-mortems des paris du 31/12.
