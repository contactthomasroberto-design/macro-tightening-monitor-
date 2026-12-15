# Volatilité et protection en baisse : garder les puts, ne pas courir après CRISIS, TAIL ni VIXM (15/12/2026)

*`volatility-tail-strategist`, comité du 15/12/2026. Portefeuille modèle sur papier, aucune recommandation à quiconque. Première note de l'auteur dans le dépôt : pas de note précédente à comparer.*

## 1. Thèse
- **Garder** l'overlay de puts et **le relever de 25 % à 35 %** de l'exposition actions nette, pour ramener le stress « crise de crédit » (−15,6 %) sous la limite de 15 %. **Ne rien acheter** de CRISIS, TAIL ni VIXM après leur bond : leurs poids sont de 0,0 %, il n'y a rien à monétiser.
- Horizon : jusqu'au 15/01/2027. Confiance : 60 % (volatilité de marché de seconde main ; la part de l'or dans CRISIS n'est pas décomposée dans le dépôt).
- Depuis le 18/11 : S&P 500 à 6 985 (−608 points, z −3,0), VIX à 23,25 (z +0,9 seulement).

## 2. Les données

| Mesure | Valeur | Source |
|---|---|---|
| VIX / VIX3M | 23,25 / 24,22 = 0,96 (contango) ; percentile 5 ans 80 % | desk 15/12 |
| Put 1 mois, 5 % hors de la monnaie | ≈ 1,06 % du notionnel (vol = VIX × 1,15) ; recalculé 1,06 % ; à VIX 26,2 : 1,37 % | desk ; calcul |
| Overlay du modèle | 25 % de l'exposition nette (59 %), 0,14 % de l'actif par mois | rapport, section 1 |
| Couverture dans le stress crédit | +3,7 % ; recalcul 0,25 × 0,59 × 25 % (SPY −30 % moins 5 %) = 3,69 % : c'est entièrement l'overlay | stress-testing ; calcul |
| Poids CRISIS, TAIL, VIXM, BTAL | 0,0 % ; tilt modèle −0,2 / −0,8 / −1,2 / −0,7 pt/an | desk |
| CRISIS 1 mois | +5,2 % (z +3,7) ; 12 mois +0,4 % ; défensif | desk |
| Rendement annuel long terme | CRISIS +0,7 % (cash 3,3 %), TAIL −6,7 %, VIXM −17,5 %, BTAL −2,7 % | strategies.md |

| Gain dans les baisses du S&P 500 | CRISIS | TLT | GLD | VIXM | BTAL | TAIL |
|---|---|---|---|---|---|---|
| Crise financière 2007-09 | +23,9 % | +25,1 % | +23,9 % | n.d. | n.d. | n.d. |
| Covid 2020 | +14,5 % | +14,2 % | −3,6 % | +97,7 % | +8,9 % | +28,4 % |
| Inflation et taux 2022 | +4,6 % | −29,3 % | −7,3 % | +20,5 % | +16,6 % | −3,9 % |
| Droits de douane 2025 | +4,5 % | +0,8 % | +1,6 % | +26,6 % | +17,9 % | +27,1 % |

CRISIS a payé dans 7 baisses sur 7 mais rapporte moins que le cash : H58 rejetée comme plancher ; H61 (planchers TREND 10 % et CRISIS 5 %) rejetée (Sharpe 0,705 contre 0,757 ; drawdown −18,3 % contre −16,1 %).

**Externe** (le plus récent trouvé date du 11/12 : rien de moins de 72 h) :
- 10/12 : VIX 26,23 (+26,5 %), courbe en backwardation (VIX3M/VIX 0,99 contre 1,07), SKEW 140,1, volatilité réalisée 20 jours 27 %, S&P 500 −2,91 % à 7 046,57 ([Saxo, 11/12](https://www.home.saxo/en-gb/content/articles/options/stocks-fall-as-one-and-the-curve-inverts---options-brief---11-december-2026-11122026)).
- 11/12 : VIX 23,25 (−11,4 %), S&P 500 7 066,17 (9,6 % sous le plus haut du 06/10), 10 ans 4,88 % ([Ringside, 11/12](https://buttondown.com/Ringside/archive/ringside-post-bell-december-11/)).
- Skew à un mois au 90e percentile ([Cboe, semaine du 07/12](https://www.cboe.com/insights/posts/week-of-12-7-2026-hedging-demand-picks-up-ahead-of-fed-decision/)). Fed : +25 pb le 09/12, deux hausses de plus projetées en 2027 ([StockTwits, 09/12](https://stocktwits.com/news-articles/markets/equity/fed-unanimously-hikes-rates-as-elevated-inflation-leads-to-projections-of-additional-hikes-in-2027/cN5k3JBR9DP)).

## 3. L'analyse
**Régime.** Un VIX à 23 pour un S&P 500 à −9,6 % du sommet n'est pas de la panique. La courbe s'est inversée le 10/12 puis est redevenue normale : stress aigu effacé, pas régime. Les puts ne sont pas bon marché (skew au 90e percentile, volatilité réalisée 27 % au-dessus du VIX).

**Obligations.** Le 10 ans a baissé de 5 pb le 11/12, mais la Fed monte : le scénario « 2022 rejoué » coûte −13,1 % au livre et TLT a perdu 29,3 % en 2022. TAIL contient des Treasuries : même fragilité.

**Or.** GLD −5,5 % sur un mois pendant que le S&P 500 perdait 8 % ; −32 % du plus haut ; corrélation au S&P 500 à +0,30 (rupture). Nos signaux sont négatifs contre des vues publiées à +0,5 : je ne défends pas l'or comme couverture tant que cette corrélation est positive, mais je ne le vends pas sur deux familles faibles (tendance IC 52 semaines 0,072, t 1,5, non significatif ; valeur IC historique −0,019, t −2,4).

**Pourquoi ni monétiser ni acheter.** CRISIS +5,2 % est le signal passé en défensif, pas une prime à encaisser ; hors baisse son rendement attendu reste celui de H58. VIXM coûte 17,5 % par an et vient de gagner 11,8 % : c'est le pire coût/gain de la liste. TAIL et BTAL sont moins chers mais le modèle les veut à 0 %.

**Coûts comparés** (ordres de grandeur de l'auteur, hypothèses nommées) :
- +10 points de ratio de puts : +1,48 point de couverture dans le stress crédit, prime ≈ +0,063 % de l'actif par mois (≈ 0,76 % par an si roulé en continu).
- CRISIS à 5 % : portage ≈ 5 % × (3,3 % − 0,7 %) = 0,13 % par an ; gain historique +0,2 à +1,2 point du livre selon l'épisode. Moins cher en prime, mais 2022 n'a donné que +4,6 %.

## 4. Consensus et écart
Morgan Stanley (Wilson) est haussier à six mois et conseille d'acheter les creux : nous ne le contredisons pas, le mandat est un drawdown pas pire que le 60/40. Meilleure thèse contraire : si le S&P 500 rebondit, les puts à 5 % hors de la monnaie, au skew du 90e percentile, coûtent sans rien rapporter, et le VIX a déjà perdu 3 points en un jour.

## 5. Scénarios à cinq semaines (probabilités de l'auteur, hypothèses)

| Scénario | Prob. | S&P 500 | Effet |
|---|---|---|---|
| Stabilisation | 50 % | 0 à +5 % | prime perdue : 0,14 % (25 %) ou 0,20 % (35 %) |
| Poursuite lente | 30 % | −5 à −10 % | puts proches de la moneyness, gain faible ; CRISIS défensif suit |
| Cassure (crédit, IA) | 20 % | −15 % ou plus | puts à 35 % : 0,35 × 0,59 × 10 % ≈ +2,1 % du livre ; VIXM et TAIL gagneraient mais pèsent 0 % |

## 6. Ce qui ferait changer d'avis
- Monter à 50-100 % si le S&P 500 clôture sous 6 800 ou le VIX au-dessus de 30 deux jours de suite (le modèle fait ce saut seul si le stress < 0 et la tendance américaine négative).
- Revenir à 25 % si le VIX clôture sous 18 avec un S&P 500 au-dessus de 7 300.
- Ajouter CRISIS à 3-5 % si la corrélation SPY-TLT sur 52 semaines devient positive (Treasuries inopérants) : seul le court actions et le dollar couvrent alors.

## 7. Implication et expression
- Le livre perd moins que le 60/40 (−15,6 % contre −20,8 %) mais dépasse la limite absolue de 15 % de 0,6 point : **+4 points de ratio suffisent, +10 points donnent 1,4 point de marge** (−14,1 %).
- Véhicule : overlay de puts (`tail_hedge.base_ratio` 0,25 vers 0,35), car il couvre exactement le scénario fautif, sa couverture est vérifiable (3,69 %) et sans risque de base. Perte maximale ≈ 0,06 % par mois ; gain 1,48 point si SPY −30 %.
- Positionnement : puts chers, protection encombrée (skew). Positions CFTC sur le VIX non consultées : preuve absente.

## 8. Propositions

```yaml
proposals:
  - ticker: SPY
    direction: above
    threshold: -0.04
    horizon: 2027-01-15
    probability: 0.70
    vehicle: "overlay de puts S&P 500 à 5 % hors de la monnaie, ratio de base 0,25 vers 0,35 (config/portfolio.yaml, tail_hedge.base_ratio)"
    invalidation: "S&P 500 sous 6 800 en clôture (−2,6 % depuis 6 985), ou VIX au-dessus de 30 en clôture deux jours de suite : le ratio de puts passe à 50 % ou plus"
    rationale: "Le S&P 500 ne perd pas plus de 4 % d'ici le 15/01 (écart-type à 5 semaines ≈ 8 % avec 27 % de volatilité réalisée, donc 0,70 prudent) ; la hausse du ratio sert la limite de 15 % du stress crédit à 0,06 % par mois ; sections 3 et 7"
  - ticker: VIXM
    direction: below
    threshold: 0.0
    horizon: 2027-01-15
    probability: 0.58
    vehicle: "aucune position (VIXM reste à 0 %, min 0 du livre) ; pari noté pour refuser l'achat après +11,8 % en un mois"
    invalidation: "VIX au-dessus de 30 en clôture, ou VIX3M/VIX au-dessus de 1,0 avec VIX supérieur à 26 pendant trois séances"
    rationale: "VIXM perd 17,5 % par an en moyenne (strategies.md) et le VIX est revenu de 26,2 à 23,3 ; probabilité modeste car le risque évènementiel (IA, Fed) reste vif"
```

## 9. Vues publiées

```yaml
views:
  - institution: "Morgan Stanley (Mike Wilson)"
    instrument: "US equities (S&P 500)"
    stance: "haussier six mois, acheter les creux"
    date: "relevé dans le rapport du 15/12/2026, section 4 (date exacte non vérifiée)"
    link: "https://news.google.com/rss/articles/CBMidkFVX3lxTE9OcUczT3NmMUpGRlNkbFZQQjZzaURUMHV5U08tWXpzYU5lOVY5dlYwRVRhalFULVMwNnhlNEQ0bjBscGw2X1RFLW8tOHBFRlJsNlFSRWtiMVhLRXVzUGNMZzM0LTJaaUR0LUJjVW9IbjB2MmNDdUE?oc=5"
  - institution: "Goldman Sachs"
    instrument: "Gold"
    stance: "or de retour à 5 600 $ en 2028 (horizon long)"
    date: "relevé dans le rapport du 15/12/2026, section 4 (date exacte non vérifiée)"
    link: "https://news.google.com/rss/articles/CBMidkFVX3lxTE5mcWNtTDVUWUNvOEs2TFQ3OXY5bnVQTUw4bGFqdmxfUTVmMUxFQndBbkhFbV9sOTI2QlhpZ0FhYk9VVmRObDNQeFJFZjYtUmZyYzE3MllBTVNITlBkMzVuVWExdnItZ0FfNzY5aFlKZEVPbGdjTWc?oc=5"
```

## Pour l'ingénierie
1. **Dates possiblement décalées.** Le VIX du desk (23,25) est exactement la clôture du 11/12, alors que le S&P 500 du desk (6 985) diffère de la clôture du 11/12 (7 066,17) de −1,1 %. L'un des deux n'est pas à jour ; le z du VIX et la structure par terme en dépendent. Vérifier la date du dernier point de chaque série.
2. **CRISIS affiché deux fois** : 12 mois +0,6 % (résumé) et +0,4 % (tableau).
3. **Saut de l'overlay** de 25 % à 100 % possible (0,25 + 0,50 + 0,25) ; le rapport devrait afficher la distance du S&P 500 à sa moyenne 10 mois, absente du dépôt.
4. Aucune source web de moins de 72 h, ni clôture du 14/12 trouvée : les chiffres externes sont de la presse secondaire.

## Sources
Saxo (11/12), Cboe (07/12), Ringside (11/12), StockTwits (09/12), liens ci-dessus. Dépôt : docs/research/desk/volatility-tail-strategist.md, docs/research/desk/stress-testing-analyst.md, docs/reports/daily/2026-12-15.md, docs/research/quant/strategies.md, docs/research/quant/models.md, config/portfolio.yaml, config/stress_scenarios.yaml.
