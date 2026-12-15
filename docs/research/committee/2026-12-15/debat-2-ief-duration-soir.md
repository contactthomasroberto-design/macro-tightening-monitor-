# Débat 2 (séance du soir) — IEF au-dessus de +1 % au 22/01 (`macro-strategist`)

*Comité du soir du 15/12/2026. Portefeuille modèle sur papier, aucune recommandation à quiconque.*

- **Pourquoi c'est la proposition la plus importante du soir** : c'est la plus grande opinion réelle. Probabilité 0,46 contre une naïve de 0,305, calculée ce soir par `forecast_check.naive_probability` sur IEF (10 ans, 38 jours), soit +15,5 points. Et elle porte sur la ligne qui peut peser le plus : les bornes d'IEF vont jusqu'à 40 %.
- **Auteur** : `macro-strategist` ([synthèse](../../meetings/2026-12-15/synthese-macro-et-strategie.md)).
- **Avocat du diable** : `europe-analyst` (il n'est pas l'auteur).
- **Deuxième voix** : `risk-manager`.
- **Format** : un tour, 250 mots au plus par voix.
- **Limite** : faute d'outil pour lancer des agents dans cette session, le CIO a rédigé les deux positions. C'est un seul modèle d'IA.

## Avocat du diable (`europe-analyst`) : l'inflation n'a pas dit son dernier mot

1. **Le cœur de l'inflation réaccélère.** CPI core +3,6 % et PCE core +3,6 % en rythme annualisé sur 3 mois (desk macro, rôle baissier de `us-economist`). Le PCE core sur un an est passé de 3,1 % à 3,3 % en octobre (bulletin macro).
2. **Le marché ne valide pas la thèse.** Le taux à 12 mois intègre 4,61 % contre 4,14 % pour le SOFR, soit environ +47 pb de hausses (`FED_PRICED_12M`, 14/12). Le pari suppose que ces hausses disparaissent en cinq semaines.
3. **Les maisons sont divisées, et les plus récentes sont contre.** ING (04/11, [FXStreet](https://www.fxstreet.com/analysis/us-rates-and-a-triple-whammy-of-obstacles-to-overcome-202611041129)) voit le 10 ans vers 5,25 %, voire 5,5 %, au premier trimestre 2027, et met en garde contre une position prise trop tôt sur le retournement. BlackRock (09/11) préfère le court terme, avec TLT à −0,5. En face, Goldman Sachs (16/11) est à IEF +0,5, et la vue de PIMCO est périmée depuis le 10/12.
4. **Le point d'entrée est mauvais.** Le 10 ans a déjà perdu 15 pb en une semaine et 24 pb en un mois, à 4,86 %, et l'on entre dans les fêtes, avec peu de liquidité.
5. **Le signal du modèle est faible.** La famille macro, qui porte ce pari, a un IC de −0,108 sur 13 semaines et de 0,022 sur 52 semaines (t 0,47, `family_scorecard.csv`). Ce n'est pas significatif.

Ma probabilité est de 0,31 à 0,35, c'est-à-dire la naïve.

## Directeur des risques (`risk-manager`)

1. **La duration couvre le livre tant que la corrélation reste négative.** La corrélation quotidienne SPY/IEF est de −0,255 sur 63 séances. Mais elle est de +0,117 sur 252 séances : le lien est fragile.
2. **Le scénario qui casse le livre aggrave ce pari.** Dans le scénario « taux et actions ensemble » (rejeu de 2022), le livre perd 11,8 % (synthèse du desk Quant et risque).
3. **Ce que coûte l'invalidation.** Le seuil est un 10 ans à 5,05 %, soit +19 pb depuis 4,86 %. Sur un an, la sensibilité empirique d'IEF est de −6,9 % par point de 10 ans (régression sur 249 séances du dépôt). Le coût est donc d'environ −1,3 % avant portage. C'est une perte bornée et lisible.
4. **La taille reste petite.** Le comité pèse 0,05 dans le modèle, donc une décision sur IEF déplace peu les poids.
5. **Ma condition** : que la décision soit formulée du côté où sa probabilité dépasse 0,5. Le modèle lit une décision comme `direction × (2p − 1)` (`committee_scores`, `src/macro/portfolio.py`). « IEF au-dessus de +1 % à 0,46 » entrerait donc dans les poids comme une vue négative sur IEF, à −0,08. C'est le contraire de ce que veut l'auteur.

## Verdict du CIO

La proposition est adoptée sous une forme reformulée : **IEF au-dessus de 0 au 22/01, probabilité 0,62**.

- **Calcul.** La distribution historique d'IEF à 38 jours a une naïve de 0,540 pour « au-dessus de 0 ».
  - Décalée de +0,70 %, elle donne P(> +1 %) = 0,46 : c'est exactement la vue de l'auteur, qui correspondrait à 0,69 au-dessus de 0.
  - Le comité ne retient que la moitié de ce décalage (+0,35 %), à cause des points 1 et 3 de l'avocat du diable. Cela donne 0,623.
- **Opinion réelle** : +8 points.
- **Invalidation** : celle de l'auteur, sans changement.
- **Pari de l'auteur** : il est enregistré tel quel (0,46 au-dessus de +1 %).
