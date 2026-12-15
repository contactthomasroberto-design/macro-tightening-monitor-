# Volatilité et protection en baisse : garder les puts, ne pas courir après CRISIS, TAIL ni VIXM (15/12/2026)

*`volatility-tail-strategist`, séance du comité du 15/12/2026. Portefeuille modèle sur papier, aucune recommandation à quiconque. Première note de cet auteur dans le dépôt : pas de note précédente à comparer.*

## 1. Thèse en trois lignes
- Réponse à la question du jour : **garder** l'overlay de puts, **le relever de 25 % à 35 %** de l'exposition actions nette pour ramener le stress « crise de crédit » sous 15 %, et **ne rien acheter** de CRISIS, TAIL ni VIXM après leur bond (il n'y a d'ailleurs rien à monétiser : leurs poids sont de 0,0 %).
- Horizon : 2 à 6 semaines (jusqu'au 15/01/2027) ; la protection se paie plus cher quand la volatilité est déjà montée, et elle l'est (VIX autour de 23-26).
- Confiance : 60 %. Les données sont de seconde main pour la volatilité de marché (voir section 3) et la décomposition de CRISIS n'est pas calculée dans le dépôt.

## 2. Ce qui a changé
Première note : rien à comparer. Depuis le dernier comité (18/11) : S&P 500 à 6 985 (−608 points sur un mois, z −3,0), VIX à 23,25 (z +0,9 seulement), stress « crise de crédit » à −15,6 % contre une limite de 15 %.

## 3. Les données

| Mesure | Valeur | Source |
|---|---|---|
| VIX / VIX3M | 23,25 / 24,22 = 0,96 (contango) ; percentile 5 ans 80 % | desk, 15/12 |
| Put 1 mois à 5 % hors de la monnaie | ≈ 1,06 % du notionnel (Black-Scholes, vol = VIX × 1,15) ; je retrouve 1,06 % ; à VIX 26,2, 1,37 % | desk ; calcul de l'auteur |
| Overlay du modèle | 25 % de l'exposition actions nette (59 %), coût 0,14 % de l'actif par mois | rapport, section 1 |
| Couverture dans le stress crédit | +3,7 % ; vérification : 0,25 × 0,59 × 25 % (SPY −30 % moins 5 % de moneyness) = 3,69 % | stress-testing ; calcul |
| Poids CRISIS, TAIL, VIXM, BTAL | 0,0 % chacun ; tilt modèle −0,2 / −0,8 / −1,2 / −0,7 pt/an | desk |
| CRISIS, 1 mois | +5,2 % (z +3,7), 12 mois +0,4 % ; défensif (court actions, long Treasuries, or, dollar) | desk |
| Rendement annuel long terme | CRISIS +0,7 % (cash 3,3 %) ; TAIL −6,7 % ; VIXM −17,5 % ; BTAL −2,7 % | strategies.md (H58) |

| Gains dans les baisses du S&P 500 | CRISIS | TLT | GLD | VIXM | BTAL | TAIL |
|---|---|---|---|---|---|---|
| Crise financière 2007-09 | +23,9 % | +25,1 % | +23,9 % | n.d. | n.d. | n.d. |
| Covid 2020 | +14,5 % | +14,2 % | −3,6 % | +97,7 % | +8,9 % | +28,4 % |
| Inflation et taux 2022 | +4,6 % | −29,3 % | −7,3 % | +20,5 % | +16,6 % | −3,9 % |
| Droits de douane 2025 | +4,5 % | +0,8 % | +1,6 % | +26,6 % | +17,9 % | +27,1 % |

Source : docs/research/quant/strategies.md, section 2. CRISIS a payé dans 7 baisses sur 7, mais son rendement annuel (0,7 %) est inférieur au cash : H58 rejetée comme plancher, H61 (planchers TREND 10 % et CRISIS 5 %) rejetée (Sharpe 0,705 contre 0,757, drawdown −18,3 % contre −16,1 %).

**Externe (le plus récent trouvé date du 11/12 ; rien de moins de 72 h) :**
- Le VIX a clôturé à 26,23 le 10/12 (+26,5 %), courbe en backwardation (VIX3M/VIX 0,99 contre 1,07 la veille), SKEW 140,1, corrélation implicite à un mois +70 %, S&P 500 à 7 046,57 (−2,91 %) ([Saxo, 11/12](https://www.home.saxo/en-gb/content/articles/options/stocks-fall-as-one-and-the-curve-inverts---options-brief---11-december-2026-11122026)).
- Le 11/12 : VIX à 23,25 (−11,4 %), S&P 500 à 7 066,17, soit 9,6 % sous son plus haut du 06/10 (7 818,93), −3,2 % sur la semaine, 10 ans à 4,88 % ([Ringside, 11/12](https://buttondown.com/Ringside/archive/ringside-post-bell-december-11/)).
- Skew à un mois au 90e percentile avant la Fed ([Cboe, semaine du 07/12](https://www.cboe.com/insights/posts/week-of-12-7-2026-hedging-demand-picks-up-ahead-of-fed-decision/)). La Fed a relevé de 25 pb le 09/12, à l'unanimité, avec deux hausses de plus projetées en 2027 ([StockTwits, 09/12](https://stocktwits.com/news-articles/markets/equity/fed-unanimously-hikes-rates-as-elevated-inflation-leads-to-projections-of-additional-hikes-in-2027/cN5k3JBR9DP)).

## 4. L'analyse
**Régime.** Le VIX à 23 n'est pas de la panique pour un S&P 500 à −9,6 % du plus haut : la volatilité réalisée à 20 jours est de 27 % (Saxo), donc la volatilité implicite ne paie pas de prime sur la réalisée, et le percentile 80 % du VIX reste modéré. Le 10/12, la courbe s'est inversée un jour puis a repris sa forme normale : c'est un signal de stress aigu qui s'est effacé, pas un régime.

**Corrélation actions-obligations.** Le 10 ans a baissé de 5 pb le jour de la clôture à 4,88 % pendant que les actions rebondissaient : les Treasuries ont retrouvé un rôle de couverture à court terme. Mais la Fed monte et projette d'autres hausses ; le scénario 2022 rejoué fait perdre −13,1 % au livre (couverture +2,8 %) et TLT a perdu 29,3 % en 2022. TAIL contient des Treasuries : même fragilité.

**L'or n'a pas protégé ce mois-ci.** GLD −5,5 % sur un mois pendant que le S&P 500 perdait 8 %, −32 % du plus haut annuel, corrélation au S&P 500 passée à +0,30 (rupture). Nos signaux sont négatifs (tendance −0,6, valeur −0,5, accord 60 %) contre des vues publiées à +0,5. Je ne défends pas l'or comme couverture de crise tant que cette corrélation reste positive ; je ne le vends pas non plus sur la seule foi de deux familles (tendance : IC 52 semaines 0,072, t 1,5, non significatif ; valeur : IC full −0,019, t −2,4, négatif). **Je n'ai pas décomposé** la part de l'or dans le +5,2 % de CRISIS : le dépôt ne la donne pas.

**Pourquoi ne pas monétiser ni acheter.** CRISIS +5,2 % en un mois est un mouvement à z +3,7 d'une stratégie à 6,3 % de volatilité annuelle : c'est le signal qui a basculé en défensif, pas une prime à encaisser. Entrer après le mouvement ne coûte rien en prime, mais le rendement attendu hors baisse reste celui de H58 (0,7 % contre 3,3 %). VIXM a coûté 17,5 % par an et vient de monter de 11,8 % : acheter du roll yield négatif alors que le VIX est déjà revenu de 26 à 23 est le pire rapport coût/gain de la liste. TAIL (−6,7 % par an) et BTAL (−2,7 %) sont moins chers que VIXM mais le modèle les veut à 0 %.

**Comparaison de coût, ordre de grandeur** (calcul de l'auteur, hypothèses nommées) :
- +10 points de ratio de puts (de 25 % à 35 %) : +1,48 point de couverture dans le stress crédit, coût de prime ≈ +0,063 % de l'actif par mois à VIX 23 (≈ 0,76 % par an si on roule sans interruption).
- CRISIS à 5 % du livre : coût de portage ≈ 5 % × (3,3 % − 0,7 %) = 0,13 % par an, gain historique 4,5 à 24 % de ce poids, donc +0,2 à +1,2 point du livre selon l'épisode. Plus économe en prime, mais avec un biais de régime : 2022 a donné +4,6 % seulement.
Ces deux comparaisons ne sont pas des prévisions.

## 5. Consensus et notre écart
Morgan Stanley (Wilson) est haussier sur les actions américaines à six mois et conseille d'acheter les creux ; nous ne le contredisons pas sur la direction, mais le mandat est un drawdown pas pire que le 60/40, pas une vue. Le contraire est possible : si le S&P 500 rebondit, 10 points de ratio coûtent 0,063 % par mois sans rien rapporter. Meilleure thèse contraire pour l'avocat du diable : le VIX est retombé de 26,2 à 23,3 en un jour, la volatilité réalisée (27 %) est supérieure à l'implicite, et acheter des puts à 5 % hors de la monnaie avec un skew au 90e percentile est la plus chère des couvertures.

## 6. Scénarios (5 semaines, effet sur le livre ; probabilités de l'auteur, hypothèses)

| Scénario | Prob. | S&P 500 | Effet sur les couvertures |
|---|---|---|---|
| Rebond / stabilisation | 50 % | 0 à +5 % | puts à 25 % : perte de prime ≈ 0,14 % ; à 35 % ≈ 0,20 % |
| Poursuite lente | 30 % | −5 à −10 % | puts à 35 % : proche de la moneyness, gain faible ; CRISIS défensif poursuit |
| Cassure (crédit, IA) | 20 % | −15 % ou plus | puts à 35 % : +0,35 × 0,59 × (0,15 − 0,05) ≈ +2,1 % du livre ; VIXM et TAIL gagnent aussi mais pèsent 0 % |

## 7. Ce qui nous ferait changer d'avis
- Relever davantage (jusqu'à 50-100 %) si le S&P 500 clôture sous 6 800 ou si le VIX clôture au-dessus de 30 deux jours de suite ; la règle du modèle (+50 pt si l'indice de stress < 0 et la tendance américaine négative, +25 pt de plus selon la tendance) ferait ce saut automatiquement.
- Revenir à 25 % si le VIX clôture sous 18 avec un S&P 500 au-dessus de 7 300 (stress crédit sous 15 % sans aide).
- Acheter CRISIS à 3-5 % si les rendements longs remontent avec les actions en baisse (corrélation actions-obligations positive : alors seuls CRISIS court actions et le dollar couvrent) : seuil à confirmer par la corrélation 52 semaines SPY-TLT.

## 8. Implication pour le portefeuille et expression
- État actuel : livre à −15,6 % dans le stress crédit pour −20,8 % au 60/40 ; la limite absolue de 15 % est dépassée de 0,6 point. Mandat relatif respecté (le livre perd moins que le 60/40). Il faut +0,6 point : **+4 points de ratio** suffisent, **+10 points** donnent 1,4 pt de marge (à −14,1 %).
- Véhicule : overlay de puts (`tail_hedge.base_ratio` 0,25 vers 0,35), parce qu'il couvre exactement le scénario qui franchit la limite, sa couverture est calculable (3,69 % retrouvé), et il n'ajoute aucun risque de basis ; coût ≈ 0,06 % de l'actif par mois.
- Asymétrie : perte maximale de 0,063 % par mois ; gain de 1,48 point dans un krach à −30 %. Ce que coûte d'avoir tort : 0,76 % par an de frein permanent si on le maintient ; d'où la règle de retour à 25 %.
- Positionnement : le skew à un mois est au 90e percentile (Cboe) : les puts sont chers et le hedging est encombré. Je ne dispose pas de la position CFTC sur les contrats VIX (pas consultée ; preuve absente).
- Sortie : voir invalidation ci-dessous ; au-delà du 15/01/2027, on laisse le comité réévaluer.

## 9. Propositions

```yaml
proposals:
  - ticker: SPY
    direction: above
    threshold: -0.04
    horizon: 2027-01-15
    probability: 0.70
    vehicle: "overlay de puts S&P 500 à 5 % hors de la monnaie, ratio de base 0,25 vers 0,35 (config/portfolio.yaml, tail_hedge.base_ratio)"
    invalidation: "SPY sous 6 800 en équivalent S&P 500 (6 800) en clôture, ou VIX au-dessus de 30 en clôture deux jours de suite : on passe à 50 % ou plus"
    rationale: "Le pari est que le S&P 500 ne perd pas plus de 4 % d'ici le 15/01 (volatilité réalisée 27 % : écart-type à 5 semaines autour de 8 %, donc 0,70 est prudent) ; la hausse du ratio sert la limite de 15 % du stress crédit (-15,6 %) à un coût de 0,06 % par mois ; voir sections 4 et 8"
  - ticker: VIXM
    direction: below
    threshold: 0.0
    horizon: 2027-01-15
    probability: 0.58
    vehicle: "aucune position (VIXM reste à 0 % ; le livre ne peut pas être short, min 0) ; pari noté pour refuser l'achat après +11,8 % en un mois"
    invalidation: "VIX au-dessus de 30 en clôture, ou VIX3M/VIX au-dessus de 1,0 avec VIX supérieur à 26 pendant trois séances (inversion durable)"
    rationale: "VIXM perd 17,5 % par an en moyenne (strategies.md) et le VIX est revenu de 26,2 à 23,3 le 11/12 ; le contango roll coûte ; risque évènementiel : nouvelle poussée de la volatilité de l'IA, d'où une probabilité modeste"
```

## 10. Vues publiées

```yaml
views:
  - institution: "Morgan Stanley (Mike Wilson)"
    instrument: "US equities (S&P 500)"
    stance: "haussier six mois, acheter les creux"
    date: "relevé dans le rapport du 15/12/2026, section 4 (date de publication exacte non vérifiée)"
    link: "https://news.google.com/rss/articles/CBMidkFVX3lxTE9OcUczT3NmMUpGRlNkbFZQQjZzaURUMHV5U08tWXpzYU5lOVY5dlYwRVRhalFULVMwNnhlNEQ0bjBscGw2X1RFLW8tOHBFRlJsNlFSRWtiMVhLRXVzUGNMZzM0LTJaaUR0LUJjVW9IbjB2MmNDdUE?oc=5"
  - institution: "Goldman Sachs"
    instrument: "Gold"
    stance: "or de retour à 5 600 $ en 2028 (horizon long)"
    date: "relevé dans le rapport du 15/12/2026, section 4 (date de publication exacte non vérifiée)"
    link: "https://news.google.com/rss/articles/CBMidkFVX3lxTE5mcWNtTDVUWUNvOEs2TFQ3OXY5bnVQTUw4bGFqdmxfUTVmMUxFQndBbkhFbV9sOTI2QlhpZ0FhYk9VVmRObDNQeFJFZjYtUmZyYzE3MllBTVNITlBkMzVuVWExdnItZ0FfNzY5aFlKZEVPbGdjTWc?oc=5"
```

## Pour l'ingénierie
1. **Décalage temporel possible entre séries.** Le VIX du desk (23,25) est exactement la clôture du 11/12 (Ringside), alors que le S&P 500 du desk (6 985) ne correspond pas à la clôture du 11/12 (7 066,17) : écart de −1,1 %. Soit le S&P 500 est celui du 14/12 et le VIX n'a pas été rafraîchi, soit l'inverse. Le z du VIX (+0,9) et la structure par terme (0,96) en dépendent. À vérifier : date de dernier point de chaque série du desk.
2. **Incohérence d'affichage CRISIS.** Le résumé du desk donne 12 mois +0,6 % (sleeve) puis +0,4 % (ligne Downturn protection et tableau) pour la même stratégie.
3. **Saut de l'overlay.** Le ratio passe de 25 % à 100 % de l'exposition nette si l'indice de stress < 0 et la tendance américaine devient négative (0,25 + 0,50 + 0,25). Le rapport devrait afficher la distance à ce seuil (niveau du S&P 500 contre sa moyenne 10 mois), absente du dépôt.
4. **Sources web.** Aucune publication de moins de 72 h (dernière trouvée le 11/12) ni clôture du 14/12 ; les chiffres externes sont de la presse secondaire, pas des cotations Cboe.

## Sources
- [Saxo, Options Brief, 11/12/2026](https://www.home.saxo/en-gb/content/articles/options/stocks-fall-as-one-and-the-curve-inverts---options-brief---11-december-2026-11122026)
- [Cboe, semaine du 07/12/2026](https://www.cboe.com/insights/posts/week-of-12-7-2026-hedging-demand-picks-up-ahead-of-fed-decision/)
- [Ringside, post-bell 11/12/2026](https://buttondown.com/Ringside/archive/ringside-post-bell-december-11/)
- [StockTwits, Fed 09/12/2026](https://stocktwits.com/news-articles/markets/equity/fed-unanimously-hikes-rates-as-elevated-inflation-leads-to-projections-of-additional-hikes-in-2027/cN5k3JBR9DP)
- Dépôt : docs/research/desk/volatility-tail-strategist.md, docs/research/desk/stress-testing-analyst.md, docs/reports/daily/2026-12-15.md, docs/research/quant/strategies.md, docs/research/quant/models.md, config/portfolio.yaml, config/stress_scenarios.yaml
