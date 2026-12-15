# Synthèse pour le CIO — Desk Taux, crédit et changes — 15/12/2026

*Rédigée par `rates-credit-analyst`. PV : docs/research/meetings/2026-12-15/pv-taux-credit-et-changes.md. Portefeuille modèle sur papier, aucune recommandation. Rôles imposés : `fx-strategist` baissier (élargissement des spreads), `high-yield-credit-analyst` statu quo. Aucune source web de moins de 72 h vérifiable : les chiffres viennent du dépôt.*

## Accords

- **Le portage court tient.** Fed à 4,25 après la hausse du 9/12, 2 ans à 4,74 (+1 pb sur un mois), taux réel 10 ans 2,79 (percentile 99 sur 20 ans). Personne ne conteste le pari SHY ouvert (p=0,58, naïve 0,36).
- **Les percentiles d'OAS sont trompeurs.** HY 3,85 « percentile 98 » et IG 1,01 « percentile 92 » sont mesurés sur 3 ans (série ICE BofA depuis 2023). Sur 20 ans, Baa − 10 ans est au percentile 8 et le spread GZ au percentile 12 : le crédit reste cher, pas en détresse. Les mesures larges confirment l'absence de crise : stress St. Louis −0,45, NFCI −0,42, récession EBP 17 %.
- **La dégradation est relative avant d'être directionnelle** : HY − IG +53 pb sur un mois (2,84), HYG −0,6 % seulement sur la période grâce au portage. Les deux rôles imposés convergent sur ce point : le desk n'a pas d'opinion directionnelle sur HYG qui dépasse la naïve de plus de 5 points (« HYG > 0 au 22/01 » à 0,70 contre 0,665 : rejeté).

## Désaccords

- **Poursuite ou rebond du HY** (désaccord principal). `fx-strategist` (rôle baissier) : dollar au percentile 89, yen à 161,91 au bord de la zone d'intervention, Fed qui monte encore ; un second choc porte l'OAS HY au-dessus de 4,20. `high-yield-credit-analyst` (statu quo) : après un mois à +50 pb ou plus, HYG a surperformé LQD dans 72 % des cas, mais sur 36 observations depuis 2023 seulement ; et en juillet-août 2026, autour de la dernière intervention sur le yen, l'OAS HY est resté entre 2,60 et 2,87. Le canal « yen → crédit » n'est pas mesuré dans le dépôt.
- **Cohérence du pari yen.** Le pari ouvert USD/JPY < 162 au 15/01 (p=0,65) est sous sa naïve (0,69) : il penche déjà vers un yen plus faible que l'histoire. Un pari « rebond du yen » le contredirait ; le desk n'en propose pas et demande à `fx-strategist` de réconcilier les deux avant toute nouvelle idée sur FXY.

## Consensus pessimiste du jour

Le desk y participe (2 des 9 paris de la séance, SHY et LQD, et la proposition ci-dessous penche aussi vers moins de risque) ; nous ne pouvons pas exclure un biais commun, nous le bornons : la proposition est relative (long IG contre HY, sans pari sur la durée ni sur la direction des actions), sa probabilité reste sous 0,5, elle s'appuie sur une maison publiée (Goldman Sachs, 16/11) et va contre le modèle et contre la base conditionnelle, ce que le comité doit lire comme une fragilité.

## Propositions

```yaml
proposals:
  - ticker: HYG
    direction: below
    threshold: 0.0          # rendement total relatif HYG − LQD au 22/01, base de clôture du 15/12 (HYG 76,055 $ ; LQD 103,87 $)
    horizon: 2027-01-22
    probability: 0.48       # naïve 10 ans (HYG sous LQD à 26 séances) 0,42 : écart +6 pts ; naïve conditionnelle après +50 pb en un mois 0,28 (n=36, depuis 2023) : écart +20 pts, preuve faible
    vehicle: "paire long LQD / short HYG, poids égaux en dollars"
    invalidation: "OAS HY (BAMLH0A0HYM2) sous 3,50 en clôture, ou ratio HYG/LQD au-dessus de 0,745 en clôture (0,732 le 15/12)"
    rationale: "Fed qui continue de monter avec un taux réel au percentile 99 ; dispersion concentrée sur le CCC ; HY − IG +53 pb en un mois mais crédit encore cher sur 20 ans (Baa − 10 ans percentile 8). La relative isole le risque de crédit de la durée, que le desk juge plutôt porteuse (pari SHY)."
    market: "HY − IG à 2,84, percentile 97 depuis 2023 : le marché a déjà intégré une partie de l'écart ; le pari suppose qu'il ne se referme pas d'ici fin janvier, contrairement à la base conditionnelle 2023-2026 (rebond relatif du HY dans 72 % des cas)"
    houses: "d'accord : Goldman Sachs Research (16/11/2026, HYG −1, LQD −0,5 : HY en sous-performance) ; neutre : Morgan Stanley (16/11/2026, crédit en poids neutre) ; config/house_views.yaml"
    model: "contre le modèle : la note du desk propose long HY / short IG ; HYG carry +0,5 et macro +0,4 (docs/dashboard/why.csv, note du desk). Le modèle ne voit pas la queue CCC ; la famille carry (IC 52 sem. 0,079, t 1,2) n'est pas significative et la famille régime a un IC 52 sem. négatif."
```

Une seule proposition. Écartées : « HYG > 0 au 22/01 » (0,70 contre 0,665, +3,5 pts : pas une idée) ; « FXY > +1 % au 15/01 » (naïve 0,26 ; incohérente avec le pari USD/JPY ouvert, voir Désaccords).

## Pour le comité

- Pré-mortem suggéré : « au 22/01, le HY a rebondi par le portage et la fin d'année calme, comme en 2023-2026 » : l'invalidation à 3,50 sur l'OAS HY couvre ce scénario.
- Anomalie à transmettre à l'ingénierie : le calendrier de docs/research/macro/latest.md affiche un communiqué du FOMC chaque jour du 15/12 au 29/12.
- Question au quant : prolonger l'historique d'OAS avant 2023 pour calculer des naïves conditionnelles crédibles.
