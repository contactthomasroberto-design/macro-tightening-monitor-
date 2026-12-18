# Recherche approfondie — plan sur 7 jours (décembre 2026)

Demande du propriétaire (18/12/2026) : une recherche de grande ampleur sur ce que font les fonds
systématiques, macro et CTA, la littérature et le code open source, pour rendre le modèle plus
solide. Axes retenus : **signaux / alpha**, **construction et risque**, **données et robustesse**.
Une session de recherche par jour (tâche planifiée), le soir reste réservé aux desks et au comité.

## Règles de la recherche

- Sources publiques et gratuites seulement ; pas de paywall, pas de scraping interdit. Chaque
  affirmation est citée (auteur, titre, année, lien). Aucun chiffre inventé.
- Lire le code du dépôt avant de proposer : chaque idée dit quel fichier elle touche et pourquoi
  elle améliorerait **ce** modèle (pas un fonds en général).
- **Pas de data mining.** La recherche produit un classement d'idées ; elle ne lance pas de
  backtests en série. Toute mesure exploratoire est pré-enregistrée dans `docs/research_log.md`
  avant d'être lancée, et compte comme un essai.
- Changements autorisés directement (PR, CI verte, merge) : corrections de bugs avec test de
  non-régression, outils de mesure et de validation, documentation. **Tout changement du modèle**
  (signaux, paramètres, construction) passe par une proposition H65 dans
  `config/model_proposals.yaml` (clés `ALLOWED` de `src/macro/model_governance.py`), ou, si la clé
  n'existe pas, par une hypothèse pré-enregistrée et une décision du propriétaire.
- Pas de recommandation d'investissement ; portefeuille modèle papier.

## Programme

| Jour | Thème | Questions principales |
|---|---|---|
| J1 | Trend following / CTA | Pourquoi TREND ne corrèle qu'à 0,41 avec AQR TSMOM (H67) ? Horizons, univers, sizing, replication des managed futures (DBMF, KMLM), littérature (Moskowitz-Ooi-Pedersen 2012, Hurst-Ooi-Pedersen, Baltas-Kosowski, Babu et al.), code ouvert (pysystemtrade). |
| J2 | Carry, value, macro, momentum croisé | Koijen et al. « Carry », Asness-Moskowitz-Pedersen « Value and Momentum Everywhere », facteurs macro (Brooks, AQR), signaux en coupe vs en série temporelle (H66 : carry fort en coupe, t 3,6), signaux gratuits non exploités. |
| J3 | Construction de portefeuille | Calibration Black-Litterman, covariance (shrinkage, horizons, DCC), vol targeting, risk parity, HRP/NCO, coûts et turnover, bibliothèques (skfolio, Riskfolio-Lib, PyPortfolioOpt, cvxportfolio). |
| J4 | Risque et protection | Contrôle du drawdown, hedge de queue et sleeve CRISIS, stress tests, régimes, expected shortfall, littérature sur le coût de la protection. |
| J5 | Données et robustesse | Point-in-time, biais de survie, sources gratuites (FRED/ALFRED, Ken French, AQR datasets, BIS, OECD), deflated Sharpe, PBO/CSCV, CPCV, tests multiples, hygiène du backtest. |
| J6 | Code open source | Audit de dépôts GitHub de référence (pysystemtrade, zipline-reloaded, qlib, cvxportfolio, skfolio, Riskfolio-Lib, bt, alphalens-reloaded, quantstats…) : ce qu'on peut reprendre, ce qu'il faut éviter. |
| J7 | Synthèse | Classement final des idées (gain attendu, preuve, coût, risque de surapprentissage), inscription des 3 meilleures propositions H65 pour la fenêtre de mars 2027, rapport de synthèse. |

## Livrables

- Un rapport par jour : `docs/research/deep/J<n>-<theme>.md` (sources, constats, idées classées,
  ce qui reste à creuser).
- `docs/research/deep/BACKLOG.md` : tableau cumulatif des idées (id, idée, source, fichier touché,
  gain attendu, niveau de preuve, coût, statut).
- `docs/research/deep/PROGRESS.md` : journal d'avancement que chaque session lit d'abord et met à
  jour en dernier.
- J7 : `docs/research/deep/SYNTHESE.md`.
