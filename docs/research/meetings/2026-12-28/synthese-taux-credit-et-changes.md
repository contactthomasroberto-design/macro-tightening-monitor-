# Synthèse — Réunion de desk « Taux, crédit et changes » — 28/12/2026

*Rédigée par `rates-credit-analyst` (statu quo) avec `em-debt-analyst` (convoqué pour CEW, baissier). Portefeuille sur papier, aucune recommandation d'investissement. Tableaux : voir le dossier et le PV.*

## CEW : artefact

CEW −3,42 % sur le jour contre EMLC −0,56 % (6,2 fois) et EMB −0,16 % (d1, `docs/dashboard/scan_universe.csv`, 28/12) ; sur la semaine, −2,9 % contre +0,07 %. Aucune série macro en alerte. **Distribution de fin d'année WisdomTree, pas un mouvement de marché** (ex-dividende au 28/12 projeté par un agrégateur non daté : compatible, pas confirmé). Signalé à `data-quality-engineer`.

## Accords

1. CEW ne porte aucune thèse ; la pression réelle sur l'émergent (DXY +0,4 % sur le jour, 106,46 au 28/12) est de l'ordre d'EMLC.
2. Le risque du livre est la duration, pas le crédit : 10 ans 5,02 (22/12), taux réel au percentile 99, MOVE +7,56 points (90,29, 28/12), OAS HY 3,53 (24/12).
3. Aucune source de moins de 72 h en quatre recherches.
4. Tout véhicule baissier double le livre : EMLC négatif double DXY et UUP ; EMB négatif double OAS HY et IEF ; EMB/EMLC est relatif.

## État du livre (DGS10 et DGS2 arrêtés au 22/12 dans le dépôt)

- **Décision IEF du 15/12** (IEF au-dessus de 0 au 22/01, p=0,62) : **ouverte, non invalidée**. Dernière clôture du 10 ans **5,02 % le 22/12**, à 3 pb de 5,05 %. Les clôtures des 23 et 24/12 manquent : l'invalidation a pu être touchée sans que le dépôt le voie. Au cours, IEF −1,28 % depuis le 15/12, du mauvais côté.
- **LQD négatif au 22/01** (p=0,43) : −0,75 % au cours depuis le 15/12, du côté de l'énoncé. OAS IG 0,96 (24/12), à 6 pb de 0,90 ; 10 ans à 32 pb au-dessus de 4,70. Sous 0,5 dans son sens, il entre dans les poids comme une vue LQD positive.
- **SHY > +0,25 % au 15/01** (p=0,58) : −0,15 % au cours depuis le 15/12 ; DGS2 4,85 (22/12), à 20 pb de 5,05. Baisse du 17/12 peut-être un détachement iShares.
- OAS HY : 67 pb sous 4,20 ; HY − IG 2,57, à 43 pb de 3,00.

## Désaccords

1. **Statu quo ou passivité.** `em-debt-analyst` : IEF et SHY sont du mauvais côté, USD/JPY (162,67) a franchi 162. Réponse : les invalidations sont écrites ; les changer sans donnée nouvelle serait une décision que ce desk ne prend pas.
2. **Baissier émergent.** Pour lui, dollar fort, taux réel au percentile 99 et trois banques centrales qui montent poussent à sortir de l'émergent local (EMLC −0,2 pt/an dans la note calculée). Pour moi, l'émergent ne fait que suivre le dollar (EMLC −0,1 %, EMB +0,1 % sur un mois) : c'est le dollar, déjà porté deux fois.

## Propositions

```yaml
proposals: []
# Aucune. Le baissier émergent n'a ni véhicule qui ne double DXY, UUP, OAS HY ou IEF,
# ni déclencheur de moins de 72 h. Pas de pari relatif ni de queue.
# market : 10 ans 5,02, 2 ans 4,85 (22/12) ; OAS IG 0,96, HY 3,53 (24/12) ; DXY 106,46 (28/12).
# houses : aucune maison sur EMB/EMLC au dossier ; Morgan Stanley (16/11) UUP +0,5 ;
#   ING (04/11) IEF -0,5 ; Goldman Sachs (16/11) IEF +0,5.
# model : EMLC -0,2 pt/an, EMB +0,1 pt/an, poids nuls ; IC portage devises 0,154 (t 1,49).
# invalidation : rouvrir dès qu'une clôture du 10 ans au-dessus de 5,05 % entre dans le dépôt,
#   si l'OAS IG clôture sous 0,90, si EMLC décroche du DXY hors détachement, ou dès qu'un
#   pari du livre est noté ou invalidé.
```

## Questions au comité

1. Si une clôture des 23-24/12 publiée en retard dépasse 5,05 %, la décision IEF est-elle fermée à cette date ?
2. Le pari SHY est-il noté sur le cours ou sur le rendement total ?
3. Pour les quants : neutraliser le détachement CEW du 28/12 dans sa tendance.

Pas d'alerte de consensus (séance du 18/12).
