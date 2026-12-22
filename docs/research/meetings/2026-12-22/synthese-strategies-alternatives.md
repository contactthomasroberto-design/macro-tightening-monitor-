# Synthèse — Desk « Stratégies alternatives » — 22/12/2026

*Rédigée par `cta-trend-strategist`, le plus ancien des membres, avec `volatility-tail-strategist`. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Tableaux : voir le dossier ; débat et sources : voir le PV.*

## Ce qui est neuf

- **KMLM perd 4,43 % sur la séance, seul.** Le même jour, DBMF fait +0,06 %, CTA +0,73 % et WTMF −0,09 % (`docs/dashboard/scan_universe.csv`, colonne `d1`).
- **Le pari « VIX au-dessus de 20 au 15/01 » a atteint son invalidation.** L'OAS haut rendement est à 3,57 le 21/12, sous le seuil de 3,65 (dossier, section 3).

## Verdict sur KMLM

Forte présomption de distribution de fin d'année, pas un signal :
- les fonds voisins sont plats ;
- la date ex 2025 était le 22/12/2025 (rapport KraneShares) ;
- l'estimation de l'émetteur, publiée en novembre, annonce 1,08409 $ par part, payés le 23/12/2026, « non définitif ».

Aucune source de moins de 72 h ne confirme la date ex 2026 (liens au PV). Le cours n'est pas au dossier : le montant n'est pas converti en pourcentage. À partir du 22/12, les mesures de KMLM calculées sur le prix (jour, semaine, mois, tendance, écart z) sont faussées. Elles ne signalent pas un retournement.

## Accords

- **La séance de KMLM est neutralisée** : ni pari, ni changement de lecture de la tendance.
- **Le pari VIX > 20 n'est plus défendu** par son auteur (leçon du 18/12). Le desk le signale au comité sans le modifier.
- **Aucune idée ne passe le filtre des expositions.** Le livre porte déjà trois paris « VIXM négatif », le pari « VIXM sous −5 % », le pari VIX > 20 et le facteur SPY −3 % / HYG −2 %.
- **Pas de rapport VIX/VIX3M** : les deux points ne sont pas du même jour.

## Désaccords

- **Le choc des puces.** Pour le scénario baissier, c'est un choc sur le leadership : ouvertures en baisse, Nvidia −4 %, brut au-dessus de 91 $ (« News du desk »), taux réel à 10 ans au 99e percentile, protection bon marché avec un VIX au 53e. Pour le statu quo, ce sont des titres d'ouverture, pas des clôtures ; le MOVE a perdu 19,45 points en un mois. Le juge commun reste l'OAS haut rendement d'ici le 15/01.
- **La force du verdict KMLM.** `volatility-tail-strategist` veut une présomption, pas un fait. Accepté : c'est ainsi qu'il est écrit.
- **Les fonds de tendance n'ont pas réagi au choc.** Retard de la tendance pour l'un, une séance ne fait pas une tendance pour l'autre. Non tranché.

## Points signalés au comité

1. Constater l'invalidation du pari VIX > 20 (OAS HY 3,57 le 21/12, seuil 3,65).
2. Vérifier si le signal de tendance du modèle, qui détient KMLM, lit un prix ajusté des distributions. Sinon, la ligne verra une fausse rupture. Le desk ne touche à aucun paramètre.

## Alerte de consensus

Pas d'alerte (dossier, séance du 18/12).

## Propositions au comité

```yaml
proposals: []
```

Aucune proposition :
- Un pari sur KMLM serait noté sur une série qui vient de sauter, probablement pour une raison comptable. Ce serait parier sur un artefact.
- « KMLM contre DBMF » serait un pari relatif entre deux tickers, exclu.
- Toute idée baissière sur la volatilité, les actions ou le crédit double le facteur déjà porté. `volatility-tail-strategist` juge une remontée du VIX PLUS probable que sa fréquence historique, mais cette exposition est déjà au livre.
- Un pari VIXM haussier contredirait trois paris du livre.

La probabilité naïve n'est calculée pour aucune piste.

## Suites

- Les paris ouverts courent jusqu'au 15/01.
- `cta-trend-strategist` revoit KMLM dès que l'émetteur confirme la distribution.
- `volatility-tail-strategist` vérifie si le choc des puces se lit en clôture.
- Mémoires des deux membres mises à jour sans toucher au bloc automatique. Aucun pari, aucune décision, aucun paramètre ni aucune configuration modifié.
