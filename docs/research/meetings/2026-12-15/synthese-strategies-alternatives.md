# Synthèse pour le CIO — Desk « Stratégies alternatives » — 15/12/2026

*Rédigée par `cta-trend-strategist` (responsable). Fonds modèle sur papier, aucune recommandation. PV : `pv-strategies-alternatives.md`. Aucune source web de moins de 72 h n'a été trouvée ; tous les chiffres viennent du dépôt.*

## Accords

1. **Ne pas acheter de protection après la hausse.** TAIL +7,7 %, VIXM +10,5 % et VIXY +22,1 % sur 1 mois, CRISIS +5,2 % (z +3,7). Le put S&P 500 à 1 mois, 5 % hors de la monnaie, coûte environ 1,20 % du notionnel. Le desk ne propose aucune couverture supplémentaire.
2. **Le stress se trouve dans le crédit, pas dans la volatilité ni dans les conditions financières.** OAS haut rendement à 3,85 (+62 pb sur 1 mois), mais NFCI à −0,42 (59e percentile), stress de la Fed de St. Louis à −0,45 (38e), probabilité de récession à 12 mois de 17 % (53e), MOVE en baisse (−6,63 pt). Courbe VIX/VIX3M à 0,98 : pas d'inversion.
3. **TREND fait son travail.** +5,0 % sur 1 mois, +10,2 % sur 3 mois, corrélation au S&P de −0,08 ; il est court actions et long dollar. Les fonds achetables le suivent mal sur 3 mois : DBMF −1,5 %, KMLM −7,5 %, WTMF −4,1 %, CTA −20,3 %. L'écart avec TREND s'explique par une réplication lente ou par un backtest flatteur, et le desk ne sait pas trancher.
4. **Pas de pari obligataire fondé sur la tendance** : l'IC hebdomadaire de la tendance sur les obligations est négatif (−0,030, t −1,83).

## Désaccords

- **Principal : le VIX à 25 est-il un régime ou un pic ?** Pour `cta-trend-strategist` (rôle baissier), le VIX 3 mois a pris +5 pt en un mois et le crédit s'élargit, donc la volatilité est installée. Pour `volatility-tail-strategist` (statu quo), avec une courbe en contango et un MOVE en baisse, c'est un pic qui se dégonfle : historiquement, dans ce régime, VIXM rend une partie de ses gains. Le désaccord porte sur la taille de l'effet (34 % ou 49 % selon le filtre), pas sur son sens.
- **La valeur informative de la position courte de TREND sur les actions.** C'est un signal à IC positif sur les actions (+0,033). Mais il est mûr (TREND est à son plus haut de 3 ans), son plus gros pari porte sur le dollar (+44 %) et non sur les actions (−12 %), et la note annonce des retournements sur 4 semaines : le risque d'un marché haché est réel.

## Consensus pessimiste du jour

Le desk y participe par ses paris ouverts : SPY au-dessus de −4 % à 0,70 contre une naïve de 0,88 (−18 pts). La seule proposition du soir va en sens inverse : la volatilité baisse, ce qui est un pari favorable au risque. Elle ne vient pas du récit commun (« Fed, crédit, IA »). Elle repose sur une fréquence conditionnelle mesurée dans le dépôt, que le biais commun de l'équipe ne peut pas avoir produite. À noter : le pari VIXM < 0 à 0,58, que le desk et le CIO détiennent, est à −2 points de sa naïve (0,60). Ce n'est pas une opinion. Le desk le signale sans le modifier.

## Proposition (1)

Comparaison avec la fréquence historique, recalculée avec `naive_probability` (`src/macro/forecast_check.py`, 10 ans, au 15/12/2026) :

| Pari | Probabilité | Naïve | Écart | Verdict |
|---|---|---|---|---|
| VIXM < −5 % au 15/01 | 0,38 | 0,29 | +9 pts | idée retenue |
| (écarté) KMLM > 0 au 22/01 | ~0,58 | 0,55 | +3 pts | moins de 5 pts, et avec le modèle : pas d'idée |
| (écarté) DBMF > 0 au 22/01 | — | 0,66 | — | va avec le modèle et J.P. Morgan : consensus |

```yaml
proposals:
  - ticker: VIXM
    direction: below
    threshold: -0.05
    horizon: 2027-01-15
    probability: 0.38
    vehicle: VIXM
    invalidation: "VIX au-dessus de 30 en clôture, ou VIX/VIX3M au-dessus de 1,00 deux clôtures de suite, ou OAS haut rendement au-dessus de 4,20"
    rationale: "Retour à la moyenne après +10,5 % sur 1 mois. Sur 10 ans, VIXM perd plus de 5 % en 31 jours dans 29 % des cas, 34 % avec un VIX entre 22 et 30, 49 % si VIXM a en plus gagné plus de 8 % sur le mois (82 dates qui se chevauchent : échantillon mince, d'où 0,38 et non 0,49). Le portage du contango joue contre VIXM. Voir PV, section 2."
    market: "VIX 24,69 et VIX3M 25,06 (ratio 0,98, contango presque plat) : la courbe intègre une volatilité vers 25 pendant 3 mois ; le pari suppose qu'elle se dégonfle. MOVE déjà en baisse (−6,63 pt sur 1 mois)."
    houses: "aucune vue publiée sur VIXM ni sur la volatilité dans config/house_views.yaml ; Goldman Sachs (16/11) attend « plus de volatilité » en 2027, sans horizon tactique : contre, faiblement"
    model: "contre la position du modèle : poids VIXM +0,66 %, porté par la famille tendance (contribution 0,68, docs/dashboard/why.csv) ; avec son orientation (−1,2 pt/an, negative). L'IC hebdomadaire de la tendance sur les alternatives est de +0,038 : le poids suit le mois écoulé, pas le régime de volatilité."
```

**Dimensionnement indicatif (papier).** VIXM est plafonné à 4 % et sa volatilité est de 34 %. Ramener le poids de +0,66 % à 0 retire environ 0,2 pt de volatilité au livre. Le coût d'avoir tort est un choc de volatilité non couvert par cette ligne, mais TREND (court actions) et l'overlay de puts restent en place.
