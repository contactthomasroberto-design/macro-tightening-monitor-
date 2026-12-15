# Note du directeur des risques : comité du 2026-12-15

*Fonds modèle sur papier, aucune recommandation à quiconque. Sources : uniquement le dépôt (rapport du jour, docs/dashboard, config, archive). Aucune recherche web : elle n'aurait pas changé le diagnostic, et je ne cite aucune vue externe (`views: []`).*

## Thèse en trois lignes
Le livre respecte son mandat en réel (volatilité ex ante 8,9 % contre 9,0 % pour le 60/40, drawdown papier 3,3 %, overlay niveau 0), mais un seul scénario, la crise de crédit, dépasse la limite absolue de 15 % de la VL. Le dépassement est faible (0,58 point) alors que le marché actions vient de bouger de 3 écarts-types, ce qui nous prive de marge. Je recommande un derisk modéré et court (0,90, 14 jours) plutôt que d'attendre. Confiance 65 % sur le diagnostic, 50 % sur l'ampleur de l'effet, que je n'ai pas recalculée.

## Ce qui a changé
Ma note précédente est le pari AGG du 18/11 (archive/decisions.csv, échéance 18/12, probabilité 0,45, ouvert). Depuis, le stress de crédit est passé au-dessus de la limite, S&P 500 à 6 985 (-608 points en un mois, z -3,0), Nvidia 124 (z -2,5), Microsoft 428 (z -2,9). Spread haut rendement 3,80 (+0,60 sur un mois), VIX 23,25 (+4,55). CRISIS est à z +3,7 d'après le brief du comité (je n'ai pas retrouvé ce chiffre dans les fichiers lus). Aucune action du comité n'est en vigueur (archive/committee_actions.csv vide).

## Les données

| Scénario (pf_forward_stress.csv) | Livre | dont couverture | 60/40 | Marge à 15 % | Principales pertes |
|---|---|---|---|---|---|
| Crise de crédit (HY -20 %, SPY -30 %) | **-15,6 %** | +3,7 % | -20,8 % | **-0,58 pt** | SPY -7,2, VGK -2,7, MU -1,9 |
| Taux et actions ensemble (2022 rejoué) | -13,1 % | +2,8 % | -22,7 % | 1,9 pt | SPY -5,8, AGG -4,7, VGK -2,3 |
| Choc de taux (10 ans +150 pb) | -8,3 % | +1,5 % | -12,3 % | 6,7 pt | SPY -3,6, AGG -2,4 |
| Krach IA / semis | -7,6 % | +1,9 % | -10,2 % | 7,4 pt | SPY -4,3, MU -1,4 |
| Stagflation | -7,1 % | +2,2 % | -11,8 % | 7,9 pt | SPY -4,8, AGG -1,5 |
| Chine-Taïwan | -6,8 % | +1,0 % | -7,5 % | 8,2 pt | SPY -2,9, MU -1,3 |

Les quatre autres scénarios sont entre -2,8 % et -4,8 %. Le livre perd moins que le 60/40 partout sauf dans le cycle mémoire (-4,3 % contre -2,6 %).

| Risque (pf_risk_budget.csv, rapport) | Part du risque ex ante | Poids net |
|---|---|---|
| Actions (hors semis) | 75,6 % | 56,8 % |
| Semis | 24,5 % | 4,9 % (brut 9,8 %) |
| Duration | 1,7 % | 29,1 % |
| FX, matières premières, alternatives | -0,7 %, -0,9 %, 0,0 % | 7,6 %, 1,3 %, 0,3 % |

Contributions par ligne : SPY 34 %, Micron 17 % (poids 3,0 %, volatilité 3 mois 94 %), VGK 8 %, EEM 7 %, SK Hynix 6 %. Les 29 % d'AGG ne portent que 1,7 % du risque : le livre est en pratique un livre actions avec un coussin obligataire, et ce coussin protège mal quand obligations et actions baissent ensemble (scénario 2022 rejoué à -13,1 %, dont AGG -4,7).

Épisodes rejoués au poids actuel (pf_episodes.csv) : Lehman -18,7 % (benchmark -20,8 %), Covid -23,8 % (benchmark -21,5 %, soit 2,3 points de plus que le 60/40, au-delà de la tolérance de 2 points du mandat si elle s'appliquait aux épisodes), 2018 T4 -9,9 % (-8,9 %), 2022 -13,4 % (-21,7 %). Le livre protège dans les crises de taux, moins dans les chutes brutales d'actions. C'est exactement le profil du scénario en défaut.

## Analyse
- **Le dépassement est mécanique et lisible** : le choc SPY -30 % (config/stress_scenarios.yaml) donne -7,2 % pour 24,1 % de poids, plus VGK, EEM et MU. Les puts S&P (25 % de l'exposition actions, 5 % hors de la monnaie, coût 0,14 % de l'actif par mois) ne rapportent que +3,7 % ; sans eux la perte serait d'environ -19,3 %. Le livre ne tient pas de HYG (rien dans positions.csv) : le risque vient du bêta actions, pas du crédit lui-même.
- **La limite relative n'est pas en cause** (-15,6 % contre -20,8 %). Je ne propose donc pas de refonte, seulement de retrouver 1 point de marge.
- **Concentration** : SPY + Micron + SK Hynix font 57 % du risque ex ante pour 30 % de poids. Le plancher du sleeve semis (5 % net, config) force cette exposition ; le net actuel de 4,88 % est même sous ce plancher, à clarifier.
- **Liquidité** (notionnel 100 M$) : UUP (1,5 jour de sortie, 15 % de l'ADV) et BNO (1,3 jour, 13 % de l'ADV) dépassent la limite d'un jour. Ce n'est pas le point du jour, mais ce sont les lignes difficiles à alléger vite.
- **Qualité des données** (health.md) : 11 contrôles sur 13. Prix non positif sur HYNIX (masqué dans le modèle) et trou de CPI/UNRATE en 2025-10. Cela affecte le risque de Hynix (6 % du total), donc la précision, pas le sens du diagnostic.
- **Familles de signaux** (quant/models.md) : je ne m'appuie sur aucune famille pour le derisk. Pour la proposition crédit, le IC 52 semaines est positif mais non significatif pour trend (0,072, t 1,5) et carry (0,077, t 1,2) ; regime est négatif (-0,018). Les paris ci-dessous sont donc des paris de risque, pas de signal.

## Recommandation au CIO : derisk, oui, échelle 0,90, 14 jours

- **Action** : `derisk`, cible ALL, scale **0,90**, expiration **2026-12-29** (14 jours, maximum autorisé).
- **Motif chiffré** : stress de crédit à -15,6 % contre 15 % ; limite franchie de 0,58 point ; scénario 2022 rejoué à 1,9 point de la limite ; z -3,0 du S&P 500 sur un mois ; spread HY +60 pb en un mois.
- **Effet attendu** (mon estimation, non recalculée) : si le budget de volatilité baisse de 10 % et que le livre se réduit à peu près proportionnellement, la perte du pire scénario passe vers -14,0 % (ordre de grandeur linéaire : 0,9 × -15,6 %). À 0,95 on ne gagnerait que 0,8 point, soit une marge de 0,2 point : trop mince. À 0,85 : environ -13,3 %, mais un coût de rendement inutile. Coût d'exécution : environ 10 % du brut, soit 11 % de la VL à 2-5 pb, de l'ordre de 0,03 à 0,06 % de la VL (hypothèse de ma part, à confirmer par l'analyste d'exécution).
- **Pourquoi pas plus fort** : le drawdown papier est de 3,3 % contre 8 % pour le premier niveau de l'overlay ; VaR 95 % à une semaine de 1,8 % ; aucune position ne coûte plus de 1 % sur 4 semaines. Rien ne justifie 0,5.
- **Pourquoi pas rien** : la prochaine séance peut ajouter un point de baisse d'actions, et le comité n'a aucun autre levier. BCE (17/12) et BoJ (18/12) tombent dans la fenêtre, en plus du risque de crédit.
- **Freeze : non.** Un gel de HYNIX à cause du prix non positif bloquerait la réduction d'une ligne à 83 % de volatilité. Le modèle masque déjà l'anomalie ; à corriger à la source par l'ingénierie.
- **Levée** : le comité lève le derisk (`lift`) avant l'échéance si le stress de crédit recalculé sans derisk repasse sous 14 % ou si le S&P 500 remonte au-dessus de 7 300.

## Ce qui me ferait changer d'avis
- Recalcul de forward_stress avec scale 0,90 montrant un gain inférieur à 0,5 point : monter à 0,85 ou alléger spécifiquement SPY plutôt que tout le livre.
- Stress de crédit recalculé en dessous de 14,5 % sans action (par exemple après renouvellement des puts ou rebond du S&P 500 au-dessus de 7 300) : pas de derisk.
- Drawdown papier au-dessus de 8 % : l'overlay existant prend le relais (scale 0,75) et le derisk du comité devient redondant.
- Spread HY sous 3,20 : le choc de crédit est moins plausible, je classerais la limite en surveillance.

## Propositions

```yaml
proposals:
  - ticker: HYG
    direction: below
    threshold: -0.02
    horizon: 2027-01-22
    probability: 0.30
    vehicle: "couverture du livre via le derisk du comité ; pari suivi sur HYG, sans position"
    invalidation: "spread haut rendement du rapport quotidien (section 2 ter) sous 3,20 en clôture avant l'échéance, ou HYG au-dessus de son niveau du 2026-12-15 de plus de 1 %"
    rationale: "Spread HY 3,80 (+0,60 en un mois) ; le stress de crédit est le seul hors limite ; pari de risque, probabilité volontairement basse (preuve mince, aucune famille de signaux citée)."
  - ticker: SPY
    direction: below
    threshold: -0.03
    horizon: 2027-01-15
    probability: 0.35
    vehicle: "overlay de puts du modèle (ratio de couverture à relever si le pari se réalise)"
    invalidation: "S&P 500 en clôture au-dessus de 7 300 (soit environ +4,5 % sur 6 985) avant l'échéance"
    rationale: "Mouvement mensuel z -3,0 ; VIX 23,25 ; pas de signal directionnel, simplement une asymétrie de risque ; les deux propositions sont corrélées (même facteur) et ne doivent pas être sommées."
views: []
```

Les deux paris sont corrélés ; si le comité n'en garde qu'un, garder SPY. Pré-mortem : si SPY remonte de 4 % en deux semaines, le derisk aura coûté du rendement et l'invalidation à 7 300 doit déclencher la levée.

## Question pour l'équipe quant
Pouvez-vous recalculer `forward_stress` avec un derisk à 0,90 et 0,85 (puts inclus, poids optimisés sous le plafond de volatilité réduit), et dire si le plancher du sleeve semis (5 % net) empêche la réduction de Micron, SK Hynix et Samsung, alors que le net actuel est de 4,88 % ?

## Sources (dépôt)
docs/dashboard/pf_forward_stress.csv, pf_risk_budget.csv, pf_episodes.csv, pf_liquidity.csv, pf_hedge.csv, metrics.csv ; docs/reports/daily/2026-12-15.md (sections 1 bis, 2 quinquies, 5) ; docs/research/desk/risk-manager.md ; docs/engineering/health.md ; docs/research/quant/models.md ; config/portfolio.yaml, config/stress_scenarios.yaml, config/event_calendar.yaml ; archive/decisions.csv, archive/committee_actions.csv.
