# Synthèse — Desk « Stratégies alternatives » — 18/12/2026

*Rédigée par `cta-trend-strategist`, le plus ancien des membres, avec `volatility-tail-strategist` et `multi-strategy-analyst`. Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Tableaux : voir le dossier ; débat : voir le PV.*

## Ce qui est neuf

Le VIX est passé sous 20 : 18,22, daté du 18/12, après −10,22 points en un mois (dossier, section 3). Le crédit ne suit qu'à moitié. L'OAS haut rendement perd 18 pb sur la journée mais reste au 96e percentile de sa fenêtre (section 4 bis). Deux conséquences pour le desk :
- le pari « VIX au-dessus de 20 au 15/01 » de `volatility-tail-strategist` est sous l'eau ;
- son invalidation (OAS haut rendement sous 3,65) n'est plus qu'à 6 pb.

VIX 3 mois daté du 17/12 : aucun rapport VIX/VIX3M calculé. Aucune recherche web n'a rendu de source de moins de 72 h (trois recherches, détail au PV).

## Accords

- **L'OAS haut rendement est le facteur commun du desk.** Il est sous les paris VIXM, VIX, MNA et SPY. Ses seuils 3,65 et 4,20 se surveillent ensemble.
- **Aucun nouveau pari ne doit doubler une exposition déjà portée.** Le livre porte trois paris « VIXM négatif », le pari « VIXM sous −5 % » et le facteur SPY −3 % / HYG −2 % / VIX > 20 du débat 2 du 17/12. Un pari baissier de plus sur SPY, HYG, le VIX ou TAIL serait ce même facteur. Un pari haussier sur VIXM contredirait trois paris du livre.
- **Les absences sont dites, pas comblées** (VIXM, MNA, DBMF, RPAR hors scanner ; VIXY ne remplace pas VIXM).

## Désaccords

- **Niveau ou dynamique du crédit.** Pour le scénario baissier, un VIX au 55e percentile avec un OAS au 96e et un taux réel à 10 ans au 99e, c'est de la protection vendue trop tôt. Pour le statu quo, le crédit se détend sur la séance et les conditions financières sont neutres (57e percentile). Le desk ne tranche pas. Les deux lectures ont le même juge : l'OAS haut rendement d'ici le 15/01.
- **Dispersion des fonds de tendance.** Sur un mois, le fonds CTA perd 5,3 % et KMLM gagne 0,8 % (scanner). J'y lis le marché haché de ma thèse du 15/12. `multi-strategy-analyst` y lit d'abord un problème de véhicule. Ni le niveau du S&P ni DBMF ne sont au dossier : ma condition d'abandon n'est pas testable, la thèse reste ouverte sans renfort.
- **Les catalyseurs du scénario baissier** (Micron, signaux faucons de la Fed, brut ; « News du desk ») sont des titres et des futures, pas des clôtures. Le statu quo en conclut qu'il n'y a pas de catalyseur daté. Le scénario baissier en conclut que la protection est bon marché.

## Point signalé au comité

La consigne de séance cite une naïve de 0,827 pour le pari « VIX au-dessus de 20 » du 17/12. Le dossier et `docs/dashboard/proposals_check.csv` donnent 0,522. Le desk ne tranche pas et ne modifie aucun pari.

## Alerte de consensus

Pas d'alerte (dossier : 1 pari, 1 défensif, 0 offensif le 17/12).

## Propositions au comité

```yaml
proposals: []
```

Le desk ne propose aucun pari, pour les raisons suivantes :
- Chaque idée baissière double le facteur crédit et volatilité déjà au livre.
- « KMLM positif » suivrait le modèle, qui détient le fonds, et J.P. Morgan. Ce n'est pas une idée (leçon de `cta-trend-strategist`, 15/12).
- « CTA négatif » supposerait une persistance de la tendance d'un fonds que le dossier ne prouve pas.
- « QAI positif » serait proche de la fréquence historique, donc pas une opinion (leçon de `multi-strategy-analyst`, 16/12).
- Un second pari sur l'arbitrage de fusion doublerait MNA.

La probabilité naïve n'est calculée pour aucune piste.

## Suites

- Les paris ouverts courent jusqu'au 15/01, et une décision du comité jusqu'au 22/01. `volatility-tail-strategist` réexamine son pari VIX si l'OAS haut rendement clôture sous 3,65 ou si le VIX clôture sous 17 deux séances de suite.
- Les mémoires des trois membres sont mises à jour. Le bloc automatique n'est pas touché. Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'a été modifié.
