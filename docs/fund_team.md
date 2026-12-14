# L'équipe du fonds : qui fait quoi

Le fonds est **systématique** : les règles de `config/portfolio.yaml` fixent les positions. L'équipe d'agents
ne fixe pas les poids. Elle produit la recherche qui alimente les règles et en garde une trace honnête.
Les rôles sont décrits dans `.claude/agents/`. Toute session Claude Code ouverte sur ce dépôt peut les appeler.

| Rôle | Agent | Périmètre |
|---|---|---|
| CIO / gérant | `chief-investment-officer` | Comité du soir, arbitrage, vues publiées à enregistrer, note quotidienne |
| Stratégiste macro | `macro-strategist` | Croissance, inflation, banques centrales, régime macro |
| Actions US | `us-equity-analyst` | S&P 500, styles, secteurs, résultats, valorisations |
| Europe | `europe-analyst` | Actions européennes, BCE et BoE, spreads souverains, euro |
| Japon et Asie développée | `japan-asia-analyst` | BoJ, yen, JGB, Corée, Taïwan |
| Émergents | `emerging-markets-analyst` | Chine, Inde, Brésil, dette émergente, flux |
| Semi-conducteurs | `semis-tech-analyst` | Cycle mémoire (DRAM, HBM), SK Hynix, Samsung, Micron, TSMC, NVIDIA, ASML |
| Énergie et matières premières | `energy-commodities-analyst` | Pétrole, or, argent, cuivre |
| Financières et immobilier | `financials-analyst` | Banques, REIT, crédit privé |
| Taux et crédit | `rates-credit-analyst` | Courbes, prime de terme, TIPS, IG, HY, dette émergente |
| Changes | `fx-strategist` | Dollar, yen, euro, franc suisse, carry |
| Recherche quantitative | `quant-researcher` | Tests de signaux, surapprentissage, hypothèses pré-enregistrées |
| Risque | `risk-manager` | Mandat, concentrations, stress, couverture, ventes à découvert |

Depuis le 17/11/2026, l'équipe compte **27 membres répartis en 7 équipes**, détaillés dans `config/team.yaml`
et visibles sur la page **Portfolio → Team** du site, avec leur travail en cours et leurs travaux passés
(`archive/team_log.csv`). Aux rôles ci-dessus s'ajoutent :
- économiste États-Unis et analyste banques centrales ;
- analystes pétrole et gaz, métaux, défense et industrie ;
- analystes haut rendement et dette émergente ;
- chercheur signaux, quant construction de portefeuille, analyste exécution et coûts, analyste stress tests ;
- ingénieur données, desk news et documentaliste recherche.

## Le cycle quotidien
1. **Toutes les deux heures** (GitHub Actions) :
   - FinBERT note les titres de presse ;
   - le suivi de recherche relève les publications de 20 banques, gérants et hedge funds et extrait
     les recommandations explicites ;
   - le risque est contrôlé, avec une alerte en cas de dépassement.
2. **Après la clôture de New York** (rafraîchissement du soir) :
   - mise à jour des données ;
   - backtest et poids du jour ;
   - rééquilibrage papier hebdomadaire ;
   - le **rapport du soir** est publié en issue GitHub (envoyée par e-mail).
3. **La nuit** (session Claude programmée), le CIO réunit les analystes. Ils couvrent tout le marché,
   pas seulement nos positions. Le CIO :
   - enregistre dans `config/house_views.yaml` les nouvelles vues publiées, datées et sourcées ;
   - écrit la note `docs/research/daily/<date>.md` ;
   - propose les changements de modèle sous forme d'hypothèses pré-enregistrées.

## Le desk GitHub (depuis le 17/11/2026)
À chaque rafraîchissement (3 fois par jour en semaine), `scripts/desk_run.py` (`src/macro/desk.py`) écrit une note
calculée pour chaque membre dont le travail se chiffre. Pas d'IA, pas de tokens. Les notes sont dans
`docs/research/desk/` et sur la page **Portfolio → Desk**, et la page Team affiche la dernière note de chaque membre.

**Ce que couvre chaque note, sur tout son marché et pas seulement nos lignes :**
- **Analystes de zone et de secteur** :
  - par instrument : rendements à 1, 3 et 12 mois, distance au plus haut, volatilité, momentum 12-1 ;
  - z-score du mouvement d'un mois, percentile sur 5 ans, bêta et corrélation au S&P 500, rupture de corrélation ;
  - les scores de chaque famille de signaux, avec leur accord, le surplus de rendement attendu du modèle et le
    consensus des vues publiées (désaccords signalés) ;
  - le poids détenu par rapport au 60/40, et une idée de valeur relative à débattre ;
  - le scan des séries de leur marché : spreads souverains, prime de terme, breakevens, positionnement CFTC,
    inflation de zone, différentiels de taux, matières premières, conditions financières.
- **Macro** : régime, facteurs, nowcast, récession, inflation, emploi et règle de Sahm, banques centrales et prix
  de marché, plus un tour d'horizon cross-asset de tous les marchés suivis, classés par ampleur du mouvement.
- **Quants** : tests et deflated Sharpe, variantes, contribution et cohérence des familles de signaux,
  contraintes saturées, rotation et coûts.
- **Risque** : volatilité, TE, VaR et ES, contributions au risque, stress tests et crises rejouées, qualité des
  données, news notées, veille des publications.
- **CIO** : synthèse et liste des points à débattre au comité du soir.

**Le comité Claude de la nuit part de ces notes.** Il ajoute ce que le code ne sait pas faire : lire les
publications nouvelles, juger les événements, débattre et trancher.

## Contrôles du process (depuis le 17/11/2026)
Calculés dans GitHub à chaque rafraîchissement (`scripts/process_controls.py`, `src/macro/fund_process.py`) :
- **Registre des paris** (`archive/decisions.csv`). Chaque vue du comité est enregistrée avant les faits :
  - un instrument ou une série, un seuil, un horizon et une probabilité ;
  - le résultat est constaté à partir des données, sans jugement humain ;
  - le **score de Brier** est calculé par analyste (0 = parfait, 0,25 = toujours 50 %) et affiché sur la page Team.
- **Revues de pertes**. Toute position qui a coûté plus de 1 % de la VL sur 4 semaines déclenche un diagnostic
  automatique :
  - mouvement en écarts-types, part expliquée par le marché, position à sa borne, vues qui la portaient ;
  - il est écrit dans `docs/research/postmortems/` et complété par le comité (donnée, signal, taille ou malchance).
- **Stress tests prospectifs** (`config/stress_scenarios.yaml`), chaque jour sur le portefeuille du jour :
  - krach IA, cycle mémoire, pétrole, carry yen, crédit, taux, stagflation, dollar, Chine-Taïwan ;
  - limites : 15 % de la VL, et pas plus que la perte du 60/40 plus 2 points ;
  - un dépassement ouvre une issue pour le comité, sans changer les poids de lui-même.

## Garde-fous
- Aucune vue personnelle de l'IA n'est enregistrée comme « vue de maison ». Seules les positions
  publiées par une institution identifiable le sont, avec la date et le lien.
- Aucun paramètre n'est modifié par l'équipe : un changement est une hypothèse, testée avant d'être adoptée.
- Les sources payantes, les contenus derrière un paywall et le scraping de sites qui l'interdisent sont exclus.

## Mode économe (depuis le 14/12/2026)

Tout ce qui se calcule tourne dans GitHub Actions, sans token (le dépôt est public, les minutes sont illimitées).
Claude ne sert qu'à ce que le code ne sait pas faire : lire les publications, écrire les thèses, débattre.

- **Une seule séance Claude par jour**, le soir (23 h 41, Zurich). La recherche de midi est fusionnée dedans.
- **L'ordre du jour est calculé par GitHub** à chaque rafraîchissement (src/macro/agenda.py, écrit par
  scripts/desk_run.py) : docs/research/agenda.md et archive/agenda.json. Siègent le CIO, le directeur des
  risques et les 5 analystes dont le score est le plus haut : points à débattre du desk (4 au plus par
  analyste), paris qui arrivent à échéance dans la semaine (2 points chacun), et jours sans comité (1 point par
  semaine, 2 au plus). Le fichier donne à chaque analyste retenu son dossier : ses raisons et sa note du desk.
- **Le vendredi, comité complet** : tous les analystes, les quants, 4 débats et la revue de stratégie.
  Les autres jours : 2 débats au plus, pas de revue de stratégie.
- **Modèle léger pour l'équipe** : chaque agent de .claude/agents/ tourne sur un modèle plus léger
  (`model: sonnet`), sauf le CIO, qui garde le modèle de la séance.

## Stratégies et véhicules de hedge fund (depuis le 14/12/2026, portefeuille 0.4.0)

- **TREND**, le CTA maison : global trend sur 17 marchés (actions, obligations, matières premières, devises),
  signal = moyenne des signes des rendements à 1, 3 et 12 mois, taille inverse à la volatilité, cible 10 %.
- **CRISIS**, la protection en baisse : court actions et long Treasuries, or et dollar quand le S&P 500 est sous
  sa moyenne de 10 mois ou que la volatilité est dans son quintile haut ; sinon une petite poche Treasuries et or.
- **Véhicules** : managed futures (DBMF, KMLM, CTA, WTMF), protection (TAIL, VIXM, BTAL, overlay de puts),
  stratégies de hedge funds (QAI, MNA, RPAR). Poche alternative jusqu'à 35 % du livre.
- Ces stratégies sont des instruments comme les autres : signaux, décisions du comité, optimiseur, risque, desk.
- **Trois nouveaux membres** : stratégiste global trend (CTA), stratégiste volatilité et protection, analyste
  stratégies de hedge funds. Au moins l'un d'eux siège chaque soir.
- **Labo des stratégies** (scripts/strategy_lab.py, mercredi et samedi avec le labo quant) : chaque stratégie
  seule, les grandes baisses du S&P 500, et le livre avec et sans elles (H57 à H59).
- Chaque note suit la section « Expression et dimensionnement » de docs/research/STANDARDS.md : véhicule, taille
  en risque, asymétrie, positionnement, sortie.

## Pouls, labo modèle et discipline des paris (depuis le 14/12/2026)

- **Pouls toutes les 30 minutes** (portfolio-monitor.yml) : news notées par FinBERT, publications des banques et
  gérants, contrôles du livre, et fils du site (news_recent.csv, research_recent.csv). Sans IA, gratuit.
- **Labo modèle** (scripts/model_lab.py, avec le labo quant) : bulletin des familles de signaux (IC sur 13 et
  52 semaines et sur tout l'historique, archive/quant_lab/family_scorecard.csv, affiché sur le site) et trois
  hypothèses pré-enregistrées : H60 (confiance de chaque famille calibrée sur son IC), H61 (planchers TREND et
  CRISIS), H62 (un modèle plus simple fait-il aussi bien ?). Le code est livré éteint ; le propriétaire décide
  après le verdict.
- **Paris du comité** : format standard (instrument, sens, seuil vérifiable, horizon de 2 à 6 semaines,
  probabilité, véhicule, niveau d'invalidation), avocat du diable et pré-mortem à chaque séance, post-mortem
  automatique de chaque pari échu (docs/research/postmortems/bets/) complété par le comité suivant.
