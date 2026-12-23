# SYNTHÈSE — Desk « Stratégies alternatives » — 23/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement.*
Entrée unique : `dossier-strategies-alternatives.md` (tableaux à consulter dans le dossier, non recopiés ici). PV : `pv-strategies-alternatives.md`.
Présent : `volatility-tail-strategist`, seul, auteur des deux contre-thèses.

## Rien de neuf

1. Régime de volatilité normal : VIX 17,00 (47e percentile, 21/12), VIX/VIX3M 0,85 calculé sur deux clôtures du même jour.
2. Crédit en détente, sous l'invalidation de 3,65 : OAS HY 3,57 au 21/12, toujours haut sur sa fenêtre de 3 ans.
3. Paris du desk : quatre du bon côté ; VIX > 20 contre et invalidé depuis le 21/12, plus défendu, non modifié.
4. Seul fait nouveau : puces et pétrole du 22/12, pas encore dans les clôtures du bulletin.
5. Aucune proposition : toute idée de volatilité ou de baisse doublerait une exposition déjà portée.

## Accords

- **Le régime est calme et le livre le porte déjà.** Le scénario de statu quo et la position s'accordent : contango (rapport 0,85, loin du seuil 1,00), MOVE sans stress (86,93), OAS HY en baisse de 28 pb sur la semaine. VIXM (−8,8 % sur un mois au scanner) travaille dans le sens des trois paris VIXM négatif. Ajouter un pari du même côté, VIXM ou BTAL négatif, serait doubler l'exposition vendeuse de volatilité.
- **Les nouvelles du 22/12 ne sont pas des clôtures.** Les titres (restrictions d'exportation de puces, Nvidia, attaques de navires, AIE) sont postérieurs aux dates du VIX et de l'OAS du bulletin. IG décrivait le 21/12 des valeurs des puces volatiles avant le vote de la Chambre, et des places asiatiques qui ignoraient largement la loi ([IG, 21/12/2026](https://www.ig.com/uk/news/semiconductor-stocks-chip-export-bill-house-vote-261221)).

## Désaccords (position contre contre-thèses)

- **Scénario baissier contre statu quo.** La contre-thèse baissière tient au fait que le crédit reste au 93e percentile de sa fenêtre pendant que le VIX est revenu à sa médiane, et qu'un choc double (puces, pétrole) en fin d'année à faible liquidité peut relancer la volatilité. Le statu quo répond par le portage (contango, volumes de fêtes, crédit en détente). Le membre tient le statu quo pour plus probable sans chiffrer l'écart : sans naïve ni note du desk, une probabilité serait inventée.
- **Protection bon marché, mais pas d'achat.** Un VIX sous sa médiane, en contango, est le moment théorique pour se couvrir ; la règle anti-doublon l'interdit. Conséquence relevée en auto-critique : quatre des cinq paris du desk (SPY, deux VIXM, MNA) gagnent dans un marché calme. Concentration signalée au comité, sans proposition.
- **Fraîcheur des données.** Le dossier affirme que « toutes les clôtures du desk sont à jour », alors que `docs/dashboard/scan_universe.csv` est daté du 21/12 et que les nouvelles du 22/12 ne sont dans aucune clôture. Écart signalé, non corrigé.

## Point KMLM

Rétro-ajustement non démontré : ni le dossier (KMLM absent de son scanner) ni `scan_universe.csv` ne montrent −4,5 %, mais la ligne KMLM y est datée du 21/12 (jour 0,0 %), donc la séance du 22/12 manque au lieu d'avoir été ajustée.

## Propositions

```yaml
proposals: []
# Aucune proposition. Raisons :
# - volatilité haussière (VIX, VIXM, TAIL) : contredit trois paris VIXM négatif du livre ;
# - VIX au-dessus d'un seuil : refait le pari VIX > 20 invalidé le 21/12 ;
# - SPY, HYG baissiers : doublent le facteur SPY/HYG déjà porté ;
# - VIXM ou BTAL négatifs : doublent l'exposition vendeuse de volatilité ;
# - QAI positif : proche de la fréquence historique, pas une opinion ;
# - aucune piste relative ni de queue (p < 0,3) retenue, conformément à docs/research/lessons.md.
```

Champs `market`, `houses`, `model`, `invalidation` sans objet. Pour mémoire : why.csv ne donne que VNQ ; la seule maison (J.P. Morgan AM, 19/10/2026, DBMF, long terme) ne dit rien de la volatilité à 2-6 semaines.

Veille : confronter le scénario baissier aux clôtures des 22 et 23/12 ; abandon si le VIX reste sous 20 et l'OAS HY sous 3,65 à la mi-janvier.

## Sources

- IG, « semiconductor stocks chip export bill house vote », 21/12/2026 : https://www.ig.com/uk/news/semiconductor-stocks-chip-export-bill-house-vote-261221
- Cboe Insights, « Week of 12/14/2026 », 14/12/2026, plus de 72 h, non retenue : https://www.cboe.com/insights/posts/week-of-12-14-2026-equity-volatility-calm-as-investors-monetize-hedges/
- Dépôt : dossier de séance ; `docs/dashboard/scan_universe.csv` (ligne KMLM seulement).
