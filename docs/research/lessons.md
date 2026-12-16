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
