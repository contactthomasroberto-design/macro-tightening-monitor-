# Synthèse — Actions par zone — 17/12/2026

*Par `europe-analyst`, seul membre présent. Portefeuille sur papier, aucune recommandation d'investissement. Tableaux : voir le [dossier](dossier-actions-par-zone.md) ; débat : [PV](pv-actions-par-zone.md).*

## Ce qui est neuf

- **Décision de la BCE inconnue.** Ni la décision ni l'OIS ne figurent dans le dossier ou dans les deux recherches. Taux de dépôt dans le dépôt : 2,50 %. Stoxx 600 à −0,4 % (639,58) avant la réunion ([Devdiscourse, 15/12/2026](https://www.devdiscourse.com/article/international/4021348-european-shares-slip-as-tech-and-banks-drag)).
- **Inflation en forte surprise baissière.** HICP global à −2,0 écarts-types en novembre, services à −1,5 (bulletin § 5 bis).
- **La baisse de VGK vient pour moitié du change.** VGK −4,4 % sur un mois, contre −103 points pour l'Euro Stoxx 50 (6 051) et −0,03 pour l'EUR/USD (1,07) (`docs/research/desk/europe-analyst.md`).
- **Risque France au maximum sur 5 ans.** OAT-Bund à 1,52 (percentile 100) ; Stellantis à un nouveau plus bas ([CNBC, 17/12/2026](https://www.cnbc.com/2026/12/17/stellantis-stla-market-value-renault-autos.html)).
- **Preuve mince.** Le panier « Activité, zone euro » ne compte que 3 publications, toutes de chômage.

## Accords

- **Pari du 18/11 inchangé** (« Paris en cours du desk ») : déjà sous sa naïve, on ne double pas la direction (argument du statu quo retenu).
- **Pas de pari relatif.** « Actions locales contre euro » reste une observation, non notable par le dépôt.

## Désaccords

- **Avec le modèle.** Sa sous-pondération de VGK repose à 85 % sur value, à IC négatif sur actions (−0,022 ; global −0,019, t −2,42 ; `docs/research/quant/models.md`). Le membre ne s'appuie pas sur ce signal.
- **Avec la contre-thèse baissière, en partie.** Moitié « change » retenue ; moitié « actions » non : l'Euro Stoxx 50 reste au percentile 88 sur 5 ans.
- **Avec Morgan Stanley (+1) et UBS (+0,5).** Publications de novembre, antérieures à la surprise d'inflation.

## Alerte de consensus

Pas d'alerte dans le dossier (« Contrôle de consensus »).

## Proposition

```yaml
proposals:
  - ticker: VGK
    target: VGK
    metric: return
    direction: below
    threshold: -0.06
    horizon: 2027-01-28
    probability: 0.20
    vehicle: "VGK (pari de queue, petit ; en portefeuille réel, un overlay de puts serait le véhicule naturel)"
    invalidation: "Euro Stoxx 50 au-dessus de 6 154 en clôture (perte d'un mois effacée), ou EUR/USD au-dessus de 1,10, ou BCE qui annonce explicitement la fin du cycle de hausses"
    rationale: "Queue gauche plus épaisse que l'historique : BCE qui monte ses taux face à une surprise d'inflation de −2,0 écarts-types, OAT-Bund au percentile 100 sur 5 ans, euro sans soutien (trend −0,8, carry −0,8) qui pèse sur VGK en dollars ; voir PV § 1 a, § 2 et § 3"
    market: "Volatilité sur 3 mois de VGK à 17,9 % (docs/research/desk/europe-analyst.md) ; ni volatilité implicite ni OIS BCE dans le dossier, donc on ne sait pas quelle queue les options intègrent ; Stoxx 600 à 639,58 en baisse de 0,4 % avant la BCE (Devdiscourse, 15/12/2026) ; le pari dit que la queue est sous-estimée, pas que la baisse est le scénario central"
    houses: "d'accord sur le sens : Goldman Sachs VGK −1 (16/11/2026) ; contre : Morgan Stanley VGK +1 (16/11/2026), UBS Investment Bank VGK +0,5 (10/11/2026) ; neutre : Amundi VGK 0 (05/11/2026) ; toutes de plus de 30 jours"
    model: "avec la sous-pondération active du modèle (−2,2 points), mais pas pour sa raison : elle repose à 85 % sur value, à IC négatif sur actions (docs/research/quant/models.md) ; contre trend (+0,1) et macro (+0,3) sur VGK ; le pari s'appuie sur le change et la BCE, pas sur value"
```

La probabilité naïve sera calculée par GitHub ; elle n'est pas estimée ici.

À lire avec le pari du 18/11 : direction incertaine, queue gauche plus épaisse que d'habitude.

## Question pour l'équipe quant

Sur 2005-2026, quelle part de la baisse de VGK sur 6 semaines s'explique par l'EUR/USD lorsque l'euro est en tendance négative ? Une version de VGK couverte en change changerait-elle le signe de la ligne VGK dans le modèle ?
