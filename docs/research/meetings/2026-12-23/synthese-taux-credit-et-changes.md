# SYNTHÈSE — Desk « Taux, crédit et changes » — 23/12/2026

*Rédigée par `rates-credit-analyst`. Portefeuille sur papier, aucune recommandation d'investissement. Tableaux : dossier du jour ; détail : PV.*

## UUP et UDN

**Artefact de distribution Invesco : UUP −2,62 % le 21/12 (d1, `scan_universe.csv`) contre DXY +0,1 % sur un jour au 23/12 (bulletin, section 4), et −0,1 % le 21/12 même (série DXY du dépôt).**

UDN, le fonds inverse, fait −3,64 % au lieu de monter ; FXE (+0,28 %) et FXY (+0,09 %) bougent à peine. L'ex-dividende Invesco du 21/12 est compatible avec la date, sans être confirmé pour ces deux tickers (PV, point 0). UUP est détenu à 8 % : le cas est signalé à `data-quality-engineer`.

## Accords

- Le dollar n'a pas cassé. Le DXY est à 106,26 au 23/12, près de ses plus hauts de 21 mois (FXStreet, 21/12).
- Le crédit reste serré au 21/12 : OAS HY à 3,57, IG à 0,96, HY − IG à 2,61. Baa − 10 ans est au percentile 6 sur 20 ans.
- **La décision IEF du 15/12 reste ouverte, mais à 3 pb de son invalidation.** Le 10 ans a clôturé à 5,02 % le 21/12, dernière clôture disponible, contre un seuil de 5,05 %. Le CPI core de décembre, son autre condition, n'est pas encore publié. Le PCE de ce jour est le catalyseur.
- **Aucun nouveau pari.** SHY, l'OAS HY, LQD, IEF, le DXY et USD/JPY sont déjà portés. Tout véhicule de taux, de crédit, de dollar, d'euro ou de yen en doublerait un, et un pari relatif est exclu. La règle du 17/12 tient.

## Désaccords

- **Ce que dit le livre.** Pour `high-yield-credit-analyst`, aucune vue baissière n'entre correctement dans les poids, faute d'avoir une probabilité supérieure à 0,5 dans son propre sens :
  - « OAS HY < 4,20 » (0,60) juge l'élargissement **PLUS** probable que sa fréquence historique, mais entre comme une vue favorable au crédit ;
  - « LQD négatif » (0,43) entre comme une vue LQD positive, en dépit d'une intention un peu plus baissière que sa naïve ;
  - « DXY > 106 » (0,55) juge un dollar ferme **MOINS** probable que sa fréquence historique, mais entre comme une vue haussière qui renforce la ligne UUP.

  J'accepte le constat ; corriger un pari n'est pas du ressort du desk, la question part au comité.
- **Le danger.** Pour moi, le resserrement du crédit et un VIX à 17,00 décrivent un marché calme. Pour `high-yield-credit-analyst`, le risque vient des taux : +16 pb sur le 10 ans en une semaine, et un taux réel à 2,87 au percentile 99, qui renchérissent le refinancement. Aucune donnée quotidienne de crédit ne tranche avant le PCE.
- **La tendance UUP.** `fx-strategist` craint qu'une tendance recalculée sur le cours détaché ne réduise la ligne de 8 % pour un simple dividende. Question aux quants.

## Surveillance du livre (clôtures du 21/12)

- IEF : 10 ans à 5,02 contre 5,05, soit 3 pb. **C'est le point chaud du jour.**
- LQD négatif : OAS IG à 0,96 contre 0,90 (6 pb). Le 10 ans s'éloigne de son autre seuil, 4,70.
- SHY : DGS2 à 4,86 contre 5,05 (19 pb).
- OAS HY : 63 pb de marge sous 4,20, et 39 pb avant l'invalidation HY − IG à 3,00.
- DXY : 106,26 (23/12), à 1,26 point de 105,0 ; USD/JPY : 161,69 (23/12), à 31 pips de 162.
- Paire LQD/HYG, non inscrite : 7 pb de son abandon (OAS HY 3,50).

## Propositions

```yaml
proposals: []
# Aucune proposition. La vue baissière (taux qui montent, crédit trop serré) n'a pas de véhicule
# qui ne double SHY, l'OAS HY, LQD, la décision IEF, le DXY ou USD/JPY, et n'a pas de
# déclencheur publié de moins de 72 h (le PCE sort ce jour). Pas de pari relatif ni de queue.
# market : 10 ans 5,02 et 2 ans 4,86 au 21/12 ; OAS HY 3,57, IG 0,96 (21/12) ; DXY 106,26
#   (23/12) ; MOVE 86,93 (21/12). Briefs (21/12) donne aussi le 10 ans à 5,016 %.
# houses : contre le crédit, Goldman Sachs (16/11) HYG -1, LQD -0,5 ; pour le dollar,
#   Morgan Stanley (16/11) UUP +0,5 ; neutre, ING (10/11) UUP 0 ; BlackRock (09/11) SHY +1.
# model : UUP +8,0 pts (tendance 61 %, IC 52 semaines devises 0,008) ; signal macro HY
#   positif non significatif (IC 0,019, t 0,99).
# invalidation : le desk rouvre la question si le 10 ans clôture au-dessus de 5,05 %
#   (décision IEF invalidée), si HY - IG dépasse 3,00, si le stress St. Louis passe
#   au-dessus de 0, ou dès qu'un pari du livre est noté ou invalidé.
```

## Questions au comité

1. Faut-il réécrire, à la prochaine notation, les trois paris dans le sens de leur intention (OAS HY, LQD, DXY), pour que les poids les lisent dans le bon sens ?
2. Si le 10 ans clôture au-dessus de 5,05 % après le PCE, la décision IEF est-elle fermée d'office, sans nouvelle réunion ?
3. Pour l'équipe quant : peut-on neutraliser le détachement UUP du 21/12 dans la tendance et la volatilité de la ligne, comme pour BIL le 22/12 ?

Pas d'alerte de consensus (séance du 18/12) : aucune ligne de biais commun n'est requise.
