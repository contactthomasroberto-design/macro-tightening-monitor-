# Synthèse — Actions par zone — 18/12/2026

*Par `us-equity-analyst`, avec `japan-asia-analyst` et `emerging-markets-analyst` (`europe-analyst` absent). Portefeuille sur papier, aucune recommandation d'investissement. Tableaux : voir le [dossier](dossier-actions-par-zone.md). Débat : [PV](pv-actions-par-zone.md).*

## À trancher d'abord

- **Pari SPY du 15/12 (invalidation « S&P 500 sous 6 910 »).** Deux sources donnent le S&P 500 à 6 974,08 le 16/12, en hausse de 80,62 points ([La Nacion/AP, 17/12/2026](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-wednesday-12162026-nid16122026/)), et à 6 902,31 en séance, en hausse de 8,85 points ([Devdiscourse, 16/12/2026](https://www.devdiscourse.com/article/international/4022241-us-stocks-sp-500-nasdaq-climb-as-rebound-in-chips-leads-tech-higher)). Les deux impliquent une clôture du 15/12 à 6 893,46, sous le seuil. Le desk ne modifie pas le pari : il demande au comité de trancher.

## Ce qui est neuf

- **La BoJ relève son taux à 1,5 %**, comme attendu ; c'est sa troisième hausse de l'année. Le JGB 10 ans finit à 2,695 %, +3,5 points de base sur la journée et −0,13 point sur un mois ([Trading Economics, 18/12/2026](https://tradingeconomics.com/japan/government-bond-yield)). Le dépôt n'a pas la volatilité des JGB : le desk ne qualifie pas ce mouvement d'inhabituel.
- **Le rebond US est étroit.** Micron (+6,3 %) et les semi-conducteurs le mènent le 16/12, puis les contrats à terme reculent ce matin sur les prévisions de Micron (« News du desk »).
- **L'Asie émergente se disperse.** Le won reste faible à 1 349,10 pour un dollar ([The Edge Malaysia/Reuters, 16/12/2026](https://theedgemalaysia.com/node/829935)).

## Accords

- **Pas de nouveau pari sur SPY.** Trois paris ouverts au 15/01 portent déjà ce risque.
- **QUAL contre SPY reste une thèse.** C'est un pari relatif entre deux tickers, donc exclu.
- **Ni EWY ni MCHI.** Le −2,5 % du jour d'EWY n'est pas vérifié sur les sous-jacents. Le zéro sur MCHI est déjà porté par le modèle, à 100 % par trend.
- **Les sous-pondérations du modèle ne sont pas des appuis.** Sur SPY, value pèse 45 % ; sur EWJ, regime pèse 85 %. Ces deux familles ont un IC négatif sur actions (`docs/research/quant/models.md`).

## Désaccords

- **EWJ.** `japan-asia-analyst` voit une BoJ qui resserre pendant que l'indicateur avancé OCDE du Japon baisse (−0,15 sur trois mois), plus un choc des semi-conducteurs asiatiques. `emerging-markets-analyst` répond que la hausse était attendue et que le JGB 10 ans finit en baisse sur un mois. La probabilité est passée de 0,58 à 0,55 après la critique. `emerging-markets-analyst` reste contre ; le rédacteur juge le pari recevable mais fragile.
- **Avec les maisons** : toutes celles qui notent EWJ sont à +1 (voir `houses`).

## Alerte de consensus

Pas d'alerte dans le dossier. La proposition va contre les maisons, pas avec elles.

## Proposition

```yaml
proposals:
  - ticker: EWJ
    target: EWJ
    metric: return
    direction: below
    threshold: 0.0
    horizon: 2027-01-29
    probability: 0.55
    vehicle: "EWJ (directionnel, petite taille ; avis du membre baissier, contesté par emerging-markets-analyst)"
    invalidation: "EWJ en hausse de plus de 4 % en clôture par rapport au 18/12/2026, ou JGB 10 ans sous 2,60 %"
    rationale: "Le desk juge une baisse d'EWJ à fin janvier PLUS probable que sa fréquence historique : BoJ à 1,5 % qui resserre pendant que l'indicateur avancé OCDE du Japon baisse (−0,15 sur 3 mois, bulletin § 5 quater), et choc Micron sur la chaîne asiatique des semi-conducteurs ; voir PV § 1 b et § 2"
    market: "La hausse de la BoJ était attendue (Trading Economics, 18/12/2026) et le JGB 10 ans ne monte que de 3,5 points de base, à 2,695 %, en baisse de 0,13 point sur un mois : le marché ne voit pas de choc de taux ; ni volatilité implicite d'EWJ ni yen dans le dossier ; le pari dit que les actions sous-estiment le resserrement dans un cycle qui ralentit"
    houses: "contre : Goldman Sachs EWJ +1 (16/11/2026), Goldman Sachs Asie EWJ +1 (15/11/2026), Morgan Stanley EWJ +1 (16/11/2026), Amundi EWJ +1 (05/11/2026) ; d'accord : aucune ; toutes de plus de 30 jours, antérieures à la décision du 18/12"
    model: "même sens que la sous-pondération active du modèle (−1,0 point), mais pas pour sa raison : elle repose à 85 % sur regime, à IC négatif sur actions (−0,026, t −2,07) ; contre macro et carry, familles à IC positif (+0,029 et +0,062) qui soutiennent EWJ ; le pari s'appuie sur la BoJ et le cycle, pas sur regime"
```

La probabilité naïve sera calculée par GitHub ; elle n'est pas estimée ici.
