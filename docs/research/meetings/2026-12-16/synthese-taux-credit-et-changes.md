# Synthèse — Taux, crédit et changes — 16/12/2026

*Rédigée par `rates-credit-analyst` (responsable du desk). Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Chiffres : dossier du jour (renvoi par section, aucun tableau recopié) et sources datées citées au PV.*

## Ce qui est neuf

Le dollar (dossier §4, z ≈ 2,35) passe son plus haut annuel alors que les taux longs baissent depuis un mois (§2). Catalyseurs : BCE le 17/12, BoJ les 17-18/12.

## Accords

- Le dollar est porté par l'euro plus que par les taux américains.
- Sur 20 ans, le stress de crédit n'est pas large (Baa − 10 ans, GZ) ; seule la fenêtre ICE BofA de 3 ans est extrême.
- Le pari ouvert USD/JPY < 162 (p=0,65) est du mauvais côté au spot (162,17). On n'y touche pas avant la BoJ, faute de niveau d'intervention vérifiable à moins de 72 h (MUFG, 14/12, n'en donne aucun).
- La tendance devises est un appui faible : IC 52 semaines 0,008 (docs/research/quant/models.md). Le portage devises est plus solide.

## Désaccords

- **Lecture du dollar.** Pour `fx-strategist`, un dollar refuge annonce l'élargissement. Pour le statu quo, c'est un rattrapage de tendance déjà détenu (UUP +8 pts), sans transmission visible : MOVE en baisse, stress St. Louis encore négatif, détentions étrangères de Treasuries au plus haut depuis juin (Bloomberg, 24 h).
- **Fraîcheur.** GZ et EBP sont au 01/11, objecte `fx-strategist` ; l'OAS HY du 15/12 reste à 29 pb du seuil de 4,20, répond le statu quo.
- **Cohérence interne.** La proposition 2 (OAS HY sous 4,20) couvre en partie ma paire long LQD / short HYG proposée le 15/12. La paire vise la dispersion HY − IG, la proposition 2 le niveau : retenir les deux revient à parier sur un élargissement relatif borné, pas sur une crise.

Points de données (taux au 14/12, adjudications au 22/10, lien de news en doublon) : voir le PV.

## Consensus

Alerte du dossier : 10 paris défensifs sur 12 hier. Le desk ne penche pas pareil : une proposition défensive (dollar) et une offensive (spreads qui cessent de s'élargir, contre Goldman HYG −1). La proposition défensive repose sur un prix observé et un véhicule déjà détenu, pas sur la même peur que les paris d'hier. Ce n'est donc pas un biais commun.

## Propositions

```yaml
proposals:
  - ticker: DXY
    target: DXY
    metric: level
    direction: above
    threshold: 106.0
    horizon: 2027-01-15
    probability: 0.55
    vehicle: UUP
    invalidation: "DXY sous 105,0 en clôture, ou intervention japonaise confirmée par le ministère des Finances"
    rationale: "dollar porté par l'euro (EUR/USD 1,07, OAT-Bund percentile 100) et non par les taux ; BCE 17/12, BoJ 17-18/12 ; voir PV, fx-strategist"
    market: "DXY 106,58 au 16/12, déjà au-dessus du plus haut annuel 105,76 (mql5, 14/12) ; le 2 ans a reculé de 14 pb sur un mois : les taux n'intègrent pas un dollar plus fort, le pari suppose qu'il tient sans eux"
    houses: "d'accord : Morgan Stanley UUP +0,5 (16/11), Commerzbank FXE −1 (13/11) ; contre : ING UUP +0, 'softer later' (10/11)"
    model: "avec le modèle (UUP +8 pts, tendance 66 %, portage 24 %), mais la tendance devises a un IC 52 semaines de 0,008 : le pari repose sur le portage et la divergence BCE, pas sur la tendance"
  - ticker: HYG
    target: BAMLH0A0HYM2
    metric: level
    direction: below
    threshold: 4.20
    horizon: 2027-01-15
    probability: 0.60
    vehicle: "aucun nouveau (observation) ; HYG si le comité veut l'exprimer"
    invalidation: "HY − IG au-dessus de 3,00, ou stress St. Louis au-dessus de 0"
    rationale: "élargissement local (OAS HY 3,91, +57 pb sur un mois) sans stress large : Baa − 10 ans percentile 10 et GZ percentile 12 sur 20 ans, NFCI percentile 57 ; voir PV, rates-credit-analyst"
    market: "OAS HY au percentile 98 de sa fenêtre de 3 ans : le marché prolonge l'élargissement ; le pari dit qu'il s'arrête avant 4,20"
    houses: "contre : Goldman Sachs HYG −1 (16/11) ; neutres : Morgan Stanley AGG/LQD +0 (16/11)"
    model: "le modèle n'a pas de ligne HYG active (why.csv du dossier) ; il est sous-pondéré en AGG (−10,9 pts), donc prudent sur la duration et le crédit, et le pari va contre cette prudence"
```

La probabilité naïve sera calculée par GitHub ; elle n'est pas estimée ici.
