# Synthèse — Desk « Secteurs » — 16/12/2026

*Par `financials-analyst`, seul présent. Portefeuille sur papier, aucune recommandation d'investissement. Renvois : `dossier-secteurs.md`, `docs/research/desk/financials-analyst.md` (note calculée), `pv-secteurs.md`.*

## Ce qui est neuf

Les banques régionales décrochent plus que le secteur : KRE −16,2 % sur un mois (scanner du dossier) contre XLF −8,8 % (z −2,49, note calculée). Le crédit, lui, ne suit pas : NFCI −0,43 (percentile 45 %, stable), prime obligataire excédentaire −0,07, OAS HY 3,85 % au dernier relevé connu (15/12). Seule alerte : l'indice de stress de St Louis (+0,64 sur un mois, z +2,4). La pente 3 mois-10 ans se comprime à 0,45 (z −1,9).

## Accords (membre et contre-thèses)

- Le resserrement est réel et pèse plus sur les régionales : la pente comprimée et une Fed qui pourrait encore monter (Reuters, dossier) touchent d'abord la marge d'intérêt des banques financées par dépôts.
- Aucun stress de crédit mesuré ne confirme, pour l'instant, une crise de solvabilité.
- L'avantage d'information est mince : le modèle ne couvre pas KRE, aucune maison du dossier ne publie sur les financières, et le dossier ne donne aucun prix implicite (options, CDS) sur le secteur.

## Désaccords

- **Baissier contre membre** : pour la contre-thèse, l'écart KRE/XLF est fondamental (coût des dépôts, immobilier commercial, taux hypothécaire au percentile 94 %) et va s'élargir. Pour le membre, sans élargissement du crédit, la moitié de l'écart est un excès de flux. Non tranché : c'est l'objet du pari.
- **Statu quo contre membre** : ajouter un quatrième pari sur le même thème serait de l'activité. Le membre retient l'objection en partie : pari relatif (non directionnel), taille minimale, probabilité réduite à 0,53.

## Points de données (absents ou suspects, non recherchés)

Niveaux en dollars de XLF et KRE, OAS du 16/12 et toute vue de maison sur les financières sont absents du dossier ; les seuils en dollars des paris ouverts (50,50 $, 55,50 $) ne sont pas vérifiables aujourd'hui. Web : aucun article primaire de moins de 72 h ; seul kbmaeil.com (13/12/2026, https://kbmaeil.com/article/20261213500737, PER 12 mois de l'indice KBW des banques à 9,7 fois contre environ 12 fois en moyenne 10 ans), secondaire et en limite de fenêtre.

## Contrôle de consensus

Le dossier signale l'alerte (10 paris défensifs sur 12 le 15/12) : le desk ne penche pas pareil aujourd'hui, la seule proposition est un rattrapage relatif des régionales (côté offensif dans le secteur, neutre au marché), fondé sur l'absence de stress de crédit mesuré et non sur le récit macro défensif partagé par les autres paris, et elle est assortie d'une invalidation sur le crédit qui la ferme si le scénario défensif se confirme.

## Paris ouverts du membre

Inchangés (voir « Paris en cours du desk » du dossier).

## Proposition

```yaml
proposals:
  - ticker: KRE            # pari relatif KRE − XLF : pas de série d'écart dans le dépôt, naïve calculée sur KRE seul (indicative)
    direction: above
    threshold: 0.00
    horizon: 2027-01-22
    probability: 0.53
    vehicle: "paire long KRE / short XLF, taille minimale"
    invalidation: "OAS HY au-dessus de 4,50 %, ou indice de stress de St Louis au-dessus de 0, ou KRE qui sous-performe XLF de plus de 4 points en cumul depuis le 16/12"
    rationale: "KRE −16,2 % sur un mois contre XLF −8,8 % sans élargissement du crédit (NFCI percentile 45 %, prime obligataire excédentaire −0,07) ; rattrapage partiel attendu ; voir pv-secteurs.md sections 2 et 3"
    market: "pas de prix implicite sur le secteur dans le dossier ; le marché a déjà intégré un resserrement plus dur pour les régionales (écart de 7,4 points sur un mois) ; le pari suppose qu'il l'a surintégré faute de stress de crédit"
    houses: "aucune maison du dossier ne publie sur les financières (section Maisons) ; seule source datée : kbmaeil.com (13/12/2026), valorisation KBW sous la moyenne 10 ans, secondaire et non recoupée"
    model: "KRE hors univers, pas de signal ; XLF positif (accord 75 %, poids nul, note calculée) : le court XLF va contre le modèle, mais via value et macro, familles aux IC faibles ou négatifs (docs/research/quant/models.md)"
```

Probabilité naïve : à calculer par GitHub. Si elle dépasse 0,53, le pari est en réalité contre le rattrapage et sera requalifié.
