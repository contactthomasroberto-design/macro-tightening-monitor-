# Standard des notes de recherche

Le niveau attendu est celui d'un analyste senior de hedge fund : de la matière, des chiffres vérifiables,
une thèse qui se défend, et une conclusion qui se traduit en position. Chaque note est **écrite dans le dépôt**,
jamais dans un dossier temporaire. Elle est lue par le CIO, débattue en comité et suivie jusqu'à la décision.

## Où écrire
- Recherche approfondie de la journée : `docs/research/notes/<AAAA-MM-JJ>/<agent>.md`
- Notes et débats du comité du soir : `docs/research/committee/<AAAA-MM-JJ>/note-<agent>.md` et `debat-<n>-<sujet>.md`
- Notes quant : `docs/research/quant/notes/<AAAA-MM-JJ>-<agent>.md`

## Longueur
- Recherche approfondie : 1 500 mots au moins, sans plafond, tableaux compris.
- Note de comité : 800 mots au moins, sans plafond.
- Note quant : sans limite, code et chiffres à l'appui.
La longueur ne remplace pas la matière : chaque paragraphe apporte un fait, un chiffre ou un argument.

## Plan obligatoire
1. **Thèse en trois lignes** : ce que nous pensons, à quel horizon, avec quelle confiance (0-100 %).
2. **Ce qui a changé** depuis la note précédente du même auteur (lire la précédente avant d'écrire).
3. **Les données** : un tableau au moins, avec les chiffres du dépôt (desk, rapport du jour) et des sources
   primaires datées (statistiques officielles, banques centrales, comptes d'entreprises, recherche publiée).
4. **L'analyse** : fondamentaux, valorisation (par rapport à l'historique et aux pairs), positionnement et flux,
   technique (tendance, momentum, volatilité), catalyseurs datés des 3 prochains mois.
5. **Le consensus et notre écart** : ce que disent les banques et les gérants (vues datées et sourcées), et
   pourquoi nous sommes d'accord ou non.
6. **Les scénarios** : central, haussier, baissier, chacun avec sa probabilité et l'effet attendu sur les
   instruments de l'univers, en pourcentage.
7. **Les risques et ce qui nous ferait changer d'avis** : des seuils précis (un niveau, une statistique).
8. **L'implication pour le portefeuille** : comparer avec nos poids et nos signaux actuels (desk, section
   « 1 bis » du rapport). Sommes-nous bien positionnés, en avance ou en retard ?
9. **Expression et dimensionnement** (comme un gérant de hedge fund) :
   - le **véhicule** : ETF directionnel, paire (long/short), stratégie maison (TREND, CRISIS), véhicule alternatif
     (managed futures, anti-beta, volatilité, arbitrage) ou couverture optionnelle (overlay de puts) ; pourquoi
     celui-là plutôt qu'un autre (coût, liquidité, convexité, corrélation au livre) ;
   - la **taille en risque** : contribution à la volatilité du livre, perte dans le scénario baissier, part du
     budget de risque ; jamais une taille en nominal seul ;
   - l'**asymétrie** : gain attendu contre perte attendue, et ce que coûte d'avoir tort ;
   - le **positionnement** : la position est-elle encombrée (CFTC, CTA, flux, consensus) ?
   - la **sortie** : le niveau ou l'événement qui invalide la thèse, et l'horizon au-delà duquel on la ferme.
10. **Propositions** (bloc YAML, obligatoire) : ce que le comité doit trancher.
   Format standard, un pari par proposition, **horizon de 2 à 6 semaines** (on apprend plus vite et le
   score de Brier devient mesurable) ; un horizon plus long doit être justifié par un catalyseur daté.
   ```yaml
   proposals:
     - ticker: EWJ            # instrument de config/portfolio.yaml (ou série du dépôt)
       direction: above      # above / below
       threshold: 0.02       # rendement décimal à l'horizon, vérifiable dans les données du dépôt
       horizon: 2027-01-15   # 2 à 6 semaines
       probability: 0.62     # conviction : 0,5 = aucune idée ; au-delà de 0,8, le dire et le justifier
       vehicle: EWJ          # ETF, paire (long/short), TREND, CRISIS, véhicule alternatif ou overlay de puts
       invalidation: "EWJ sous 68 $ en clôture, ou BoJ qui renonce à la hausse du 23/01"
       rationale: "BoJ, gouvernance, flux étrangers ; voir sections 4 et 6"
   ```
   Sans `invalidation` (un niveau ou un événement précis), la proposition est rejetée par le CIO.
11. **Vues publiées** (bloc YAML `views:`) : seulement des positions explicites d'institutions identifiables,
    datées de moins de 30 jours, avec le lien.
12. **Sources** : la liste des liens datés.

## Lectures obligatoires avant le comité (calculées par GitHub, sans IA)
- **Bulletin macro du jour** : `docs/research/macro/latest.md` (nouvelles publications, taux, crédit,
  volatilité, devises, matières premières, croissance et inflation, prochaines publications estimées).
- **Scanner de tout le marché** : `docs/research/scanner/latest.md` et `docs/dashboard/scan_universe.csv`
  (environ 155 ETF dans toutes les classes d'actifs, détenus ou non) et `docs/dashboard/scan_diversification.csv`.
- Le comité regarde **d'abord ce qui n'est pas dans le livre** : une classe d'actifs ou un instrument jamais
  cité peut être proposé, et une classe présente peut être proposée au retrait. Une telle proposition va au
  propriétaire : elle n'entre dans le modèle qu'après un test walk-forward du laboratoire quant et sa décision.
  Le comité ne change jamais lui-même les paramètres du modèle.

## Réunions de desk (19h, avant le comité)
GitHub prépare l'après-midi, sans IA : un dossier par desk (`docs/research/meetings/<date>/dossier-<desk>.md`),
les mouvements inhabituels du jour (`docs/research/alerts/latest.md`), les dates comparables
(`docs/research/analogs/latest.md`), les fiches des paris à échéance sous 3 jours
(`docs/research/postmortems/upcoming/`) et le bloc automatique de la mémoire de chaque analyste
(`docs/research/memory/<agent>.md`).

- **Qui se réunit** : seuls les desks dont au moins un membre est à l'ordre du jour du soir
  (`archive/agenda.json`), plus tout desk concerné par un mouvement inhabituel ou un pari à échéance.
- **Déroulé, court** : chaque membre lit son dossier et sa mémoire puis écrit une position de 250 à 400 mots
  (2 recherches web au plus, sources de moins de 72 h) ; un seul tour de critique croisée (150 mots au plus
  par membre) ; le responsable du desk écrit la synthèse pour le CIO, 400 à 700 mots :
  accords, désaccords, propositions au format standard (bloc `proposals:`), fiches de paris complétées.
  Un desk sans rien de neuf écrit une synthèse de 5 lignes.
- **Où** : procès-verbal `docs/research/meetings/<date>/pv-<desk>.md`, synthèse `synthese-<desk>.md`.
- **Mémoire** : chaque membre met à jour ses sections (thèses ouvertes, erreurs et leçons) sans toucher au
  bloc automatique.
- **Le comité du soir** part des synthèses : il ne relance pas de notes d'analystes, il arbitre, désigne
  l'avocat du diable et enregistre les décisions.

## Stratégies et véhicules disponibles
Le livre peut tenir, en plus des marchés directionnels :
- **TREND**, le CTA maison (global trend, 17 marchés, cible de volatilité 10 %) et les fonds de managed futures
  DBMF, KMLM, CTA, WTMF ;
- **CRISIS**, la protection en baisse maison (court actions, long Treasuries, or et dollar en marché baissier),
  TAIL (Treasuries et puts), VIXM (volatilité longue), BTAL (anti-beta market neutral) et l'overlay de puts du
  modèle ;
- des stratégies de hedge funds liquides : QAI (multi-stratégie), MNA (arbitrage de fusions), RPAR (risk parity).
Une proposition peut porter sur n'importe lequel de ces tickers : adoptée, elle entre dans les poids comme les
autres. La poche alternative peut monter à 35 % du livre.

## Règles
- Ne jamais inventer un chiffre. Dire quand la preuve est faible ou de seconde main.
- Pas de contenu payant ni de scraping interdit.
- Pas de recommandation à quiconque : portefeuille modèle sur papier.
- Toute anomalie de donnée ou de code repérée est signalée à l'équipe ingénierie (docs/engineering/bugs.md).

## Discipline du comité
- **Avocat du diable** : à chaque séance, un membre désigné par le CIO (jamais l'auteur) attaque la
  proposition la plus importante du jour : la meilleure thèse contraire, chiffrée et sourcée.
- **Pré-mortem** : avant d'adopter une proposition, le comité écrit en deux lignes « nous sommes à l'échéance,
  le pari a échoué : pourquoi ? » et vérifie que le niveau d'invalidation couvre ce scénario.
- **Post-mortem** : chaque pari arrivé à échéance reçoit une fiche automatique
  (docs/research/postmortems/bets/, écrite par scripts/process_controls.py) ; le comité suivant la complète :
  juste pour les bonnes raisons ? invalidation touchée avant l'échéance ? probabilité bien calibrée ? leçon.
- **Bulletin des familles** (docs/research/quant/models.md, archive/quant_lab/family_scorecard.csv) : le comité
  le lit avant de citer un signal ; une famille dont l'IC sur 52 semaines est négatif ne suffit pas seule à
  justifier un pari.

## Du travail des analystes à l'allocation
- Le CIO lit **toutes** les notes du jour (recherche approfondie, comité, desk) avant le comité.
- Chaque proposition est soit **adoptée** et enregistrée comme décision du comité (archive/decisions.csv,
  agent chief-investment-officer), ce qui la fait entrer dans les poids, soit **rejetée avec sa raison**.
- La note du soir contient le tableau « Propositions des analystes » : auteur, proposition, adoptée ou rejetée,
  raison, décision enregistrée.
- Chaque proposition est aussi notée comme pari de son auteur : le score de Brier dit qui a raison au fil du
  temps, et le CIO pondère les avis en conséquence.
