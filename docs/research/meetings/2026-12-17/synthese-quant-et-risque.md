# Synthèse — Desk Quant et risque — 17/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Seul membre présent : `risk-manager`. Le détail est dans pv-quant-et-risque.md ; les tableaux sont dans le dossier du jour.*

## Accords (position et contre-thèses)

- **Le pari 2026-11-18-risk-manager-1 est perdu, sauf accident.** AGG est à +0,68 % depuis le 18/11 dans les données du dépôt. C'est un point de mi-séance. Pour gagner, il faudrait une baisse d'au moins 0,68 % à la séance du 18/12. Sur 10 ans, cela arrive dans 2,2 % des séances. Probabilité retenue : environ 2 %. Le pari enregistré n'est pas modifié.
- **Les leçons du 15/12 et du 16/12 restent valables** : il faut parier sur les taux longs plutôt que sur la Fed, vérifier la prémisse dans le dépôt, écrire une invalidation et s'écarter vraiment de la naïve. Le 10 ans est passé de 5,07 % (18/11) à 4,84 % (15/12, données du dépôt). C'est cette baisse qui a fait perdre le pari, pas la Fed.
- **La thèse statu quo tient.** L'OAS HY est à 3,89 et le VIX à 20,83 (bulletin, section 3), loin des seuils d'abandon de 4,20 et 30. Le VIX perd 2,94 pt sur la journée.
- **Fait nouveau du jour.** Les Treasuries continuent de baisser pendant que les actions rebondissent (Bloomberg, News du desk, 17/12). Le dollar recule depuis un plus haut de 21 mois (Reuters, 17/12), et la BoE a laissé ses taux inchangés, à la surprise du marché (Bloomberg, 17/12).

## Désaccords (la position contre ses contre-thèses)

- **Concentration.** Pour la position, mes trois paris ouverts (SPY −3 %, HYG −2 %, AGG +0,5 %) ne sont cohérents que si actions et obligations évoluent en sens contraire. Dans ce cas, ils forment un seul pari risk-off et perdent tous les trois si le marché rebondit. Le pari AGG +0,5 % (base : clôture du 16/12) est déjà à −0,37 % à mi-séance.
  La contre-thèse baissière répond qu'avec un taux réel à 10 ans au 99e percentile, un choc de taux ferait baisser actions et obligations ensemble. Mes paris se couvriraient alors entre eux.
  La contre-thèse du statu quo répond qu'en marché calme, le portage découple AGG des deux autres.
  **Non tranché.** Une seule séance ne mesure pas une corrélation, et elle était de −0,04 sur 52 semaines au 18/11. La question est posée aux quants : quelle est la probabilité que les trois paris perdent ensemble ?
- **Correction de la mémoire.** La mémoire donnait 4,88 % pour le 10 ans au 15/12, alors que les données du dépôt donnent 4,84 % (4,88 % est le niveau du 11/12). L'invalidation du pari AGG +0,5 % (5,07 %) est donc à 23 pb. Les clôtures du 16/12 et du 17/12 ne sont pas encore dans le dépôt.
- **Thèse semis** : non revue, car sa part de risque n'est pas dans le dossier.

## Propositions

```yaml
proposals: []
```

Pas de proposition, pour trois raisons :

- Un pari baissier sur le VIX ou le crédit ajouterait au facteur risk-off qui porte déjà trois de mes paris.
- Un pari de duration reprendrait, sous une autre forme, l'AGG rejeté le 16/12 comme doublon d'IEF (corrélation 0,98), et le desk n'a pas de fait nouveau sur les taux longs.
- Un pari risk-on ne servirait qu'à couvrir mon propre registre. Ce ne serait pas une opinion contre le marché, les maisons ou le modèle.

Les deux recherches web n'ont trouvé aucune source datée de moins de 72 h. Ne rien proposer ne veut pas dire que le desk est neutre : je n'ai pas d'idée qui se démarque de la naïve sans doubler une exposition existante.

## Consensus

Pas d'alerte de consensus (séance du 16/12). À noter : les quatre paris `risk-manager` en cours sont tous défensifs.

## Suites

- Le 18/12 : noter le pari 2026-11-18-risk-manager-1 à la clôture.
- Surveiller le 10 ans face à 5,07 %, l'invalidation du pari AGG +0,5 % (à 23 pb).
- Les quants : mesurer la probabilité que les trois paris perdent ensemble avant tout nouveau pari de `risk-manager`.
- Revoir la thèse semis dès que sa part de risque sera publiée dans un dossier.
