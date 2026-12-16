# Synthèse — Actions par zone — 16/12/2026

*Par `us-equity-analyst`, seul membre présent. Portefeuille sur papier, aucune recommandation d'investissement. Tableaux : voir le [dossier](dossier-actions-par-zone.md) ; débat : [PV](pv-actions-par-zone.md).*

## Ce qui est neuf

- **Le S&P 500 a cassé 7 000.** Clôture à 6 984,58 le 14/12, en baisse de 1,2 % ([La Nacion/AP, 14/12/2026](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-monday-12142026-nid14122026/)), la plus basse depuis le 20/11 ([Finviz, 14/12/2026](https://finviz.com/news/433394/dow-extends-losing-streak-as-tech-rally-fades)).
  - Le pari du 18/11 (au-dessus de 7 000) est perdant à ce jour.
  - Le pari du 15/12 est à environ 1,1 % de son invalidation (6 910).
  - Aucune clôture du 15/12 n'a été trouvée.
  - Une clôture à 7 046,57 au 10/12 (page Kalshi citant FRED) contredit les autres sources : jugée suspecte, elle n'est pas utilisée.
- **Inflation en reflux, activité faible, hausse étroite.** Les surprises d'inflation US refluent et l'activité reste sous sa tendance (bulletin § 5 bis). La hausse du jour est menée par Nvidia et Micron pendant que la majorité des titres recule (« News du desk »).
- **Le moteur du modèle est son signal le plus faible.** La sous-pondération de SPY repose surtout sur value (« Ce que pense le modèle »). Or value a un IC négatif sur l'historique, globalement (−0,019, t −2,41) comme dans la poche actions (−0,022) (`docs/research/quant/models.md`).

## Accords

- **Pas de quatrième pari directionnel sur SPY.** Les trois paris en cours couvrent déjà le scénario central, la baisse modérée et la queue au 15/01 (« Paris en cours du desk »). La contre-thèse du statu quo est retenue sur ce point.
- **La macro ne justifie ni d'ajouter ni de retirer du risque directionnel.** L'indicateur avancé OCDE des États-Unis reste au-dessus de 100 et stable (§ 5 quater).

## Désaccords

- **Avec le modèle.** Value ne mérite pas qu'on s'appuie dessus. L'analyste ne le contredit pas non plus par un pari haussier, puisque les prix vont dans son sens depuis le 20/11.
- **Avec les maisons.** Elles sont majoritairement positives sur SPY, alors que les probabilités du desk sont sous la naïve. Désaccord assumé : leurs publications datent de novembre, avant la cassure des 7 000.
- **Avec la contre-thèse baissière.** Pas de réduction hors des invalidations déjà écrites.

## Alerte de consensus

Le desk US penche pareil (ses trois paris sont sous la naïve), mais ce n'est pas un biais commun : sa prudence s'appuie sur un prix observé et sur des surprises d'activité négatives, elle va contre la majorité des maisons, et la seule nouvelle proposition est relative, donc neutre sur le niveau du marché.

## Proposition

```yaml
proposals:
  - ticker: QUAL
    direction: above
    threshold: 0.00          # rendement relatif QUAL − SPY à l'horizon, en décimal
    horizon: 2027-01-15
    probability: 0.56
    vehicle: "paire long QUAL / short SPY"
    target: SPY              # référence du pari relatif
    metric: "rendement total relatif QUAL − SPY du 16/12/2026 au 15/01/2027, clôtures du dépôt"
    invalidation: "QUAL en retard de plus de 2 points sur SPY en cumul depuis le 16/12 (clôture), ou S&P 500 au-dessus de 7 400"
    rationale: "Marché étroit, surprises d'activité US négatives, choc IA : la qualité devrait mieux tenir que la pondération par capitalisation ; PV § 2"
    market: "S&P 500 à 6 984,58 le 14/12, plus bas depuis le 20/11 (La Nacion/AP, Finviz, 14/12/2026) ; ni écart qualité/marché ni volatilité implicite dans le dossier : on ne sait pas ce que le prix intègre pour le facteur ; pari de style, pas de niveau"
    houses: "d'accord : Merrill (Bank of America) CIO, QUAL +1 (09/11/2026) ; contre : aucune explicitement ; Goldman Sachs et Morgan Stanley à +1 sur SPY (16/11) favorisent plutôt le marché large"
    model: "neutre sur le facteur (QUAL absent de docs/dashboard/why.csv) ; sur SPY, sous-pondération portée par value (45 %), à IC négatif sur actions (docs/research/quant/models.md) ; le pari ne s'appuie pas sur ce signal"
```

Probabilité naïve : calculée par GitHub. Preuves minces : ni historique QUAL/SPY dans le dossier, ni composition du facteur vérifiée. À retirer si QUAL a sous-performé SPY dans les replis récents.

## Question pour l'équipe quant

Depuis 2005, lors des replis du S&P 500 d'au moins 5 %, à quelle fréquence QUAL a-t-il fait mieux que SPY sur 4 semaines ? Et quel signe la famille trend appliquée aux styles donne-t-elle aujourd'hui sur QUAL ?
