# SYNTHÈSE — Desk « Stratégies alternatives » — 30/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Rédigée par `multi-strategy-analyst`. Présents : `volatility-tail-strategist`, `multi-strategy-analyst`, `cta-trend-strategist`. Les chiffres renvoient au dossier `dossier-strategies-alternatives.md` et au PV `pv-strategies-alternatives.md`. Aucun tableau n'est recopié.*

## Verdict sur les trois alertes (leçon du 28/12)

1. **DBMF : distribution, pas un mouvement de marché.** Le fonds fait −5,26 % le 30/12, contre −0,28 % pour KMLM, −1,28 % pour CTA et +0,43 % pour WTMF (d1 du scanner). C'est 4 à 19 fois ses voisins. DBMF n'est pas détenu au livre du 28/12.
2. **QAI : distribution présumée.** Le fonds fait −2,49 %, contre −0,27 % pour MNA (9 fois) et −0,64 % pour SPY. Son bêta implicite d'environ 0,4 donnait un mouvement attendu d'environ −0,25 %. Le montant annuel n'est pas confirmé (0,504 $ ou 1,23 $ selon les agrégateurs). RPAR (−1,61 %) n'est pas plat et ne sert pas de contrôle. QAI n'est pas détenu.
3. **BTAL : distribution probable, en partie seulement démontrée.** Le fonds fait −4,61 %, contre −0,27 % pour USMV (17 fois). La direction est fausse pour un fonds à corrélation −0,71 un jour de baisse de SPY. Si le montant de l'an dernier se répétait (0,358 $, agrégateur), il expliquerait environ 2,7 pts. Le reste n'est pas expliqué. BTAL n'est pas détenu.
4. **KMLM (détenu, 0,29 %) n'est toujours pas rétro-ajusté.** Le 22/12, il fait −4,47 % contre −0,03 % pour DBMF dans le magasin. Le gel du 28/12 reste en place, et sa levée reste lisible contre DBMF, dont la séance du 22/12 est saine.
5. Aucune des trois n'est détenue : il n'y a pas de nouveau gel. **Aucun pari** ne portera sur elles ni sur leurs mesures à une semaine, un mois ou de tendance.

## Le débat

`volatility-tail-strategist` voit dans les taux le canal du scénario baissier : taux réel 10 ans au 99e percentile, MOVE à +2,78 pts sur une semaine, et une séance des minutes un peu plus forte que prévu (SPY à −0,64 % contre 0,48 % intégré, selon Apexvol le 28/12). Il estime lui-même à environ 0,3 la probabilité d'un VIX au-dessus de 20 au 15/01. C'est sous 0,5 et à la frontière de la queue, et ce pari doublerait son pari du 17/12 : la vue n'entre pas dans les poids. `cta-trend-strategist` note que sa condition d'abandon du 15/12 ne se teste plus que sur WTMF et CTA. Je défends le statu quo : l'OAS HY est à 3,51 (−17 pb sur un mois), le VIX sous sa médiane, et le pari MNA tient (+0,08 % depuis le 16/12). Deux points restent ouverts : le résidu de BTAL et RPAR à −1,6 %. Ce sont des données à recouper, pas des thèses.

## Propositions

```yaml
proposals: []
market: "VIX 16,30 (30/12) sous sa médiane de 20 ans, VIX 3 mois 18,45 (29/12) au-dessus, donc courbe en contango ; straddle SPY à 0,48 % pour la séance des minutes (Apexvol, 28/12), réalisé −0,64 % : le marché intègre le calme, et le desk n'a aucune preuve datée qu'un retour de la volatilité soit PLUS probable que l'histoire. Les trois baisses du jour des alternatifs sont des détachements, pas des prix de marché"
houses: "seule J.P. Morgan AM (19/10, DBMF +0,5), sur une série désormais faussée par sa distribution ; aucune maison de moins de 72 h sur QAI, BTAL ou les managed futures"
model: "seule ligne de why.csv : VNQ (tendance 99 %), sans lien avec ces stratégies ; les tendances de DBMF (−0,51) et de KMLM lisent des prix non ajustés et ne sont pas des signaux"
invalidation: "statu quo abandonné si le VIX clôture au-dessus de 20 deux séances de suite, si l'OAS HY dépasse 3,65, ou si, une fois DBMF, QAI et BTAL corrigés, leur séance du 30/12 reste à plusieurs fois celle de leurs voisins (mouvement réel) ; gel de KMLM levé selon la condition écrite le 28/12 (rendement du 22/12 corrigé dans snapshot/live/data.parquet), non modifiée ici"
```

## Pour le comité (signalé, rien n'est modifié)

- BTAL n'apparaît pas dans le bloc qualité des données du dossier : son seuil de 3 écarts-types laisse passer une distribution d'environ 4,6 %.
- Le scanner et le signal de tendance doivent lire des prix ajustés. KMLM, DBMF, QAI et BTAL sont touchés, et peut-être RPAR.
