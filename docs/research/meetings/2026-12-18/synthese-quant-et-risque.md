# Synthèse — Desk Quant et risque — 18/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Rédigée par `quant-researcher`, avec `risk-manager` (scénario baissier) et `stress-testing-analyst` (statu quo). Le détail est dans pv-quant-et-risque.md ; les tableaux sont dans le dossier du jour. Les points du 18/12 dans data.parquet sont relevés en séance (16 h 36 UTC) : provisoires.*

## Accords

- **Le pari 2026-11-18-risk-manager-1 (AGG < 0 % au 18/12) est perdu.** AGG est à +0,37 % depuis le 18/11 au point de séance du 18/12 ; il faudrait une chute de plus de 0,37 % en fin de séance. Cause : le pari visait la Fed, alors que le 10 ans a baissé (4,90 % le 16/12, contre 5,07 % au départ).
- **Réponse à la question du comité : les trois paris de `risk-manager` ne perdent pas ensemble plus souvent que s'ils étaient indépendants.** Sur 10 ans de données du dépôt, la fréquence d'une perte conjointe de SPY −3 %, HYG −2 % et AGG +0,5 % est pratiquement égale au produit des fréquences (rapport de 1,01, sur les paris entiers comme à partir d'aujourd'hui, et sans chevauchement). Selon la règle qu'il avait écrite le 17/12, `risk-manager` abandonne la lecture « un seul pari risk-off à trois jambes ».
- **La concentration réelle est la paire SPY-HYG.** Leurs gains simultanés sont 4,6 fois plus fréquents que sous indépendance. AGG joue en sens contraire : quand HYG perd 2 %, AGG gagne 0,5 % quatre fois moins souvent qu'en moyenne. Le pari AGG est une couverture partielle de la paire, pas une troisième jambe.
- **Les paris défensifs sont mal placés.** SPY a pris 5,5 % depuis le 15/12 : son pari demande −8,1 % en 18 séances, un événement nettement MOINS probable que la probabilité initiale de 0,37 (fréquence historique de l'ordre de 3 %). HYG doit perdre 2,0 % en 22 séances (de l'ordre de 8 %). AGG doit regagner 1,18 % (de l'ordre de 20 %).
- **Le statu quo tient.** VIX à 18,22, OAS HY à 3,71 (−18 pb le 17/12) ; Baa-Treasury et spread GZ dans le bas de leur histoire sur 20 ans (dossier, section 4 bis).

## Désaccords

- **La mesure capte-t-elle le bon régime ?** `risk-manager` objecte que dix ans de corrélation actions-obligations négative noient le cas qui l'inquiète : avec un taux réel à 10 ans au 99e percentile, un choc de taux ferait baisser actions et obligations ensemble, et AGG cesserait de couvrir. Réponse : la règle d'abandon portait sur cette mesure, et la corrélation SPY-AGG sur 3 mois est négative (−0,26). **Non tranché** : ce régime est trop rare pour être testé seul.
- **La thèse baissière de `stress-testing-analyst` (15/12).** Sa condition d'abandon est remplie à moitié (VIX sous 20, OAS HY encore 11 pb au-dessus de 3,60). Retenu : fermeture si l'OAS HY clôture sous 3,60, sinon revue au 17/02.
- **Micron (17/12, News du desk).** Fragilité de la poche semis pour `risk-manager` ; sans effet sur crédit et volatilité pour `stress-testing-analyst`. Thèse semis non revue (part de risque absente du dossier).

## Propositions

```yaml
proposals: []
```

Aucune proposition, pour trois raisons :

- Un nouveau pari baissier sur les actions ou le crédit renforcerait la paire SPY-HYG, qui est la concentration identifiée ce soir.
- Un pari de duration doublerait IEF (motif du rejet du 16/12), sans fait nouveau sur les taux longs : le 10 ans est à 17 pb de l'invalidation du pari AGG +0,5 %, sans mouvement décisif.
- Un pari « calme » (VIX bas, OAS HY plus serré) ne serait que le miroir des paris SPY et HYG du desk, pas une opinion contre le marché, les maisons ou le modèle.

Aucune source web de moins de 72 h (deux recherches) : la preuve externe repose sur les News du desk.

## Autres questions du comité

VGK et EUR/USD (17/12), QUAL contre SPY après repli (16/12) : non traitées, à reprendre sans chevauchement.

## Suites

- GitHub : note définitive du pari 2026-11-18-risk-manager-1 à la clôture du 18/12.
- `risk-manager` : surveiller la paire SPY-HYG comme une seule exposition ; 10 ans face à 5,07 % pour le pari AGG.
- `stress-testing-analyst` : OAS HY face à 3,60.
- Ingénierie : BIL identique le 16/12 et le 17/12 (point figé ?), à l'origine du signal du dossier.
