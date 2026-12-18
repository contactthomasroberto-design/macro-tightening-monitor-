# Synthèse — Desk Secteurs — 18/12/2026

*Rédigée par `energy-commodities-analyst` (président). Entrée : `dossier-secteurs.md` ; débat : `pv-secteurs.md`. Aucun tableau du dossier n'est recopié.*

## Ce qui est nouveau

Il y a un seul fait neuf : les résultats Micron du 17/12. Toutes les News du desk (24 h) sur la mémoire vont dans le même sens : MU recule de 7 à 10 % malgré un trimestre record et un rachat de 36 Md$. La guidance déçoit et les restrictions d'exportation touchent la NAND ; la baisse se propage à NVDA et aux futures US. Rien de neuf sur les financières, le pétrole ou les métaux hors bulletin. Les recherches web n'ont trouvé aucune source de moins de 72 h.

## Accords

- **La thèse « statu quo mémoire » du 15/12 tombe :** son catalyseur, Micron, a déçu. Son critère chiffré, une guidance sous 60 Md$, reste invérifiable faute de source qui chiffre la guidance.
- **Aucun pari NVDA de plus**, ni sur les financières : les trois paris de `financials-analyst` couvrent déjà sa vue, et KRE n'est pas dans le magasin de données.
- **Rien sur l'énergie et les métaux.** Un pari pétrole contredirait ou doublerait le pari BNO d'`oil-gas-analyst`, et les métaux sont couverts par GLD et CPER. Un risque est signalé : les shorts spéculatifs sont encombrés sur le WTI, le gaz et l'argent (CFTC, bulletin section 5 sexies). Le court SLV du modèle et le pari BNO baissier y sont exposés en cas de rachat.

## Désaccords

- **Faut-il parier contre le modèle sur MU ?** Pour `semis-tech-analyst`, oui : la guidance signale le pic du cycle, et les maisons à +1 datent d'avant les résultats. Pour `financials-analyst`, non : la tendance et le micro ont leurs meilleurs IC dans la poche semis, et un pari pris après −10 % parie sur la continuation.
- **Mon arbitrage :** ces IC sont des moyennes hebdomadaires, pas la réponse à un choc daté. Le retard de la tendance est précisément ce que le pari exploite. Le desk transmet donc la proposition à 0,55 sans la relever, avec le désaccord consigné.
- **Exposition :** le pari NVDA est presque joué (−19 % de son seuil à deux semaines de l'échéance), et aucune décision du comité ne porte sur la mémoire. Le pari MU ne double rien.

Contrôle de consensus : pas d'alerte, et le desk est divisé à deux contre un.

## Propositions

```yaml
proposals:
  - ticker: MU
    target: MU
    metric: return
    direction: below
    threshold: 0.00
    horizon: 2027-01-22
    probability: 0.55
    vehicle: MU
    invalidation: "MU qui reclôture au-dessus de sa clôture du 17/12/2026, ou HYNIX et SAMSUNG tous deux en hausse de plus de 5 % depuis la clôture du 18/12"
    rationale: "le desk juge une baisse de MU d'ici le 22/01 PLUS probable que sa fréquence historique (naïve non calculée ici) : guidance du 17/12 décevante, NAND touchée par les restrictions d'exportation et la demande grand public ; pv-secteurs.md § 1 ; désaccord de financials-analyst consigné"
    market: "MU de −7 à −10 % le 18/12 malgré un trimestre record et un rachat de 36 Md$ (24/7 Wall St., Reuters, Yahoo Finance, News du desk, 18/12) ; ni volatilité implicite ni consensus de résultats dans le dossier ; le pari suppose que le prix n'a pas fini d'intégrer la révision de la guidance"
    houses: "contre : sell-side mémoire (KB Securities, RBC, Hana, UBS) MU +1 (13/11/2026), antérieur aux résultats ; neutre : HSBC NVDA 0 (14/11/2026) ; d'accord : aucune"
    model: "contre le modèle : MU +2,6 pts, porté par trend 51 % et micro 25 % (why.csv via le dossier) ; meilleurs IC de ces familles dans la poche semis (trend IC complet 0,041, t 2,78 ; micro IC 52 sem. 0,178 ; docs/research/quant/models.md), d'où une probabilité modeste ; la tendance n'a peut-être pas intégré le 18/12"
```

## Questions pour le quant

1. Ajouter au dossier les niveaux de MU, HYNIX et SAMSUNG ainsi que la séance de Séoul.
2. Ajouter XLF et l'OAS du jour (demande répétée).
