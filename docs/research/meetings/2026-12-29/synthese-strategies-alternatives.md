# SYNTHÈSE — Desk « Stratégies alternatives » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Membre présent : `volatility-tail-strategist` (seul). Les chiffres renvoient au dossier `dossier-strategies-alternatives.md` et au PV `pv-strategies-alternatives.md`. Aucun tableau n'est recopié.*

## Rien de neuf (5 lignes)

1. **KMLM n'est toujours pas rétro-ajusté** : le 22/12, KMLM fait −4,47 % contre −0,03 % pour DBMF (snapshot/live/data.parquet), soit l'écart de la distribution de 1,449543 $. Le gel du 28/12 reste en place.
2. Le régime reste calme : VIX à 15,67 le 29/12 (36e percentile sur 20 ans), OAS HY à 3,52 le 28/12 (−25 pb sur un mois). Pas de rapport VIX/VIX3M, faute de dates identiques.
3. Les paris SPY au-dessus de −4 %, VIXM négatif et MNA positif sont du bon côté. Le pari VIX > 20 reste invalidé (signalé, non modifié).
4. Le MOVE retombe à 89,09 après sa séance du 28/12. Le 90,29 noté le 28/12 ne concorde pas avec la variation publiée : point de données non tranché.
5. La concentration du livre sur le calme est re-signalée au comité. Aucun pari possible sans doubler ou contredire le livre.

## Propositions

```yaml
proposals: []
market: "VIX à 15,67 sous sa médiane de 20 ans et contango (VIXM −8,5 % sur un mois) : le marché intègre le calme ; le desk n'a aucune preuve datée qu'un retour de la volatilité soit PLUS probable que l'histoire"
houses: "seule J.P. Morgan AM (19/10, DBMF +0,5), hors du champ de la volatilité ; aucune note Cboe de moins de 72 h (dernière : semaine du 14/12)"
model: "seule ligne why.csv : VNQ (tendance 99 %), sans lien avec la protection ; KMLM gelé, sa tendance lit un prix non ajusté"
invalidation: "statu quo abandonné si le VIX clôture au-dessus de 20 deux séances de suite ou si l'OAS HY dépasse 3,65 ; gel de KMLM levé selon la condition écrite par le comité le 28/12 (rendement du 22/12 corrigé dans snapshot/live/data.parquet), non modifiée ici"
```
