# Synthèse — Desk « Stratégies alternatives » — 16/12/2026

*Rédigée par `multi-strategy-analyst`, seul membre présent. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Les tableaux restent dans le dossier (`dossier-strategies-alternatives.md`) : la synthèse y renvoie sans les recopier.*

## Ce qui est neuf

Par rapport au 15/12, deux éléments sont neufs. Le premier est la confirmation que le stress de crédit monte sans que les couvertures « style » ne paient. L'OAS haut rendement a pris 57 pb sur un mois et se situe au 98e percentile de sa fenêtre (dossier, sections 3 et 4 bis). Pourtant, BTAL recule de 0,7 % sur le mois et le fonds CTA de 8,0 % (dossier, scanner). Le second est le profil de l'arbitrage de fusion : MNA, quasi plat sur le mois (−0,1 %), est le seul style de mon périmètre à traverser ce mois sans dommage. Les deux recherches web autorisées n'ont remonté aucune source de moins de 72 h. Aucun chiffre externe n'est donc retenu (voir le PV).

## Accords (le membre avec ses propres contre-thèses)

- Le régime est tendu sans être en crise. Le VIX est au 82e percentile et le MOVE au 60e, alors que le crédit à haut rendement est en queue de distribution. Cette divergence entre crédit et volatilité des taux est le fait saillant (dossier, section 4 bis).
- BTAL n'est pas une couverture fiable dans ce régime : la concentration du leadership sur quelques valeurs à fort bêta neutralise l'anti-bêta (dossier, « News du desk »). Les deux contre-thèses l'admettent, et je ne propose rien sur BTAL.
- Le seuil OAS haut rendement à 4,20 retenu par `cta-trend-strategist` et `volatility-tail-strategist` est aussi la bonne ligne de rupture pour l'arbitrage de fusion. J'aligne donc mon invalidation sur ce seuil commun.

## Désaccords

- **Contre le scénario baissier.** Ce scénario suppose que les opérations cassent dès maintenant. Or MNA n'a pas réagi à un mois où l'OAS haut rendement a pris 57 pb. Le risque est réel mais à seuil, non linéaire : il est couvert par l'invalidation et ne constitue pas une raison de rester à l'écart.
- **Contre le statu quo.** Ce scénario a raison sur le fond : un mois sans événement donne à MNA un rendement proche du bruit. Le désaccord porte sur l'asymétrie. Avec un taux réel au 99e percentile, le portage d'un spread de fusion est plus élevé que la moyenne de l'année. Ce point reste non chiffré, car le dossier ne donne pas les spreads des opérations en cours : c'est une donnée absente, notée comme telle.
- **Point non tranché.** Le dossier ne donne la ligne du modèle que pour VNQ, ce qui sort du périmètre du desk. Le modèle ne dit donc rien sur MNA. Le `model` de la proposition le reconnaît au lieu d'inventer un signal.

## Alerte de consensus

Le desk ne penche pas du même côté que la séance du 15/12 (10 paris défensifs sur 12). La seule proposition du jour est un pari de portage, implicitement vendeur de queue (gagner si rien ne casse). Elle s'écarte du biais défensif au lieu de l'épouser, et son invalidation reprend les seuils de stress des paris défensifs : les deux côtés ne peuvent pas avoir raison en même temps, donc il n'y a pas de biais commun.

## Proposition au comité

```yaml
proposals:
  - ticker: MNA
    direction: above
    threshold: 0.0
    horizon: 2027-01-15
    probability: 0.60
    vehicle: MNA
    invalidation: "MNA en baisse de plus de 1,5 % depuis la clôture du 16/12, ou OAS haut rendement au-dessus de 4,20, ou VIX au-dessus de 30 en clôture"
    rationale: "Arbitrage de fusion quasi plat (−0,1 % sur 1 mois) pendant que l'OAS HY prend 57 pb et que CTA (−8,0 %) et BTAL (−0,7 %) cèdent ; portage soutenu par un taux réel 10 ans au 99e percentile ; voir le dossier (scanner, sections 3 et 4 bis) et le PV du 16/12"
    market: "prix : l'OAS HY au 98e percentile et le VIX 3 mois (25,83) au-dessus du VIX (24,96) intègrent un stress persistant ; le pari suppose que ce stress n'atteint pas le seuil de rupture des opérations (OAS HY 4,20, VIX 30). Les spreads des opérations ne figurent pas dans le dossier : donnée absente"
    houses: "aucune maison publiée sur MNA ou l'arbitrage de fusion dans les 6 derniers mois (dossier, « Maisons publiées » : seul J.P. Morgan AM, 19/10/2026, sur DBMF) ; ni d'accord ni contre"
    model: "le modèle ne porte pas MNA (why.csv : seule ligne VNQ, hors périmètre) ; pari pris là où le modèle est muet, en sens inverse de la pente défensive du desk du 15/12"
```

La probabilité naïve n'est pas calculée ici : GitHub la calculera. Le membre s'engage à requalifier le pari au post-mortem si l'écart à la naïve est faible.

## Suites

- Aucune fiche de `docs/research/postmortems/upcoming/` ne concerne `multi-strategy-analyst`.
- La mémoire du membre est mise à jour (thèse ouverte MNA, leçon sur l'absence de sources récentes et de données de spreads).
- Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'a été modifié.
