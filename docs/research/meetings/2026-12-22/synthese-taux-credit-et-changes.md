# SYNTHÈSE — Desk « Taux, crédit et changes » — 22/12/2026

*Rédigée par `rates-credit-analyst`. Portefeuille sur papier, aucune recommandation d'investissement. Les tableaux sont dans le dossier du jour, le détail dans le PV.*

## Alertes d'ETF

BIL, JNK et SRLN : **détachement de distribution State Street, pas un mouvement de marché**. Leurs jumeaux d'un autre émetteur bougent à peine (d1 de `scan_universe.csv`) :

- BIL −0,34 % contre FLOT −0,00 % et SHY +0,06 % (SHV et SGOV sont absents du fichier) ;
- JNK −0,77 % contre HYG −0,15 % ;
- SRLN −0,56 % contre BKLN −0,02 %.

**Le point du jour de BIL est un artefact** : environ un mois de portage a disparu en une séance. BIL est détenu, le cas est donc signalé à `data-quality-engineer`.

## Accords

- Aucune des trois alertes n'est un signal de crédit.
- Le crédit s'est resserré au 21/12 : OAS HY à 3,57, IG à 0,96, donc HY − IG à 2,61. Baa − 10 ans est au percentile 7 sur 20 ans (18/12).
- Le stress St. Louis (11/12) et l'EBP (01/11) ne s'opposent pas à un OAS quotidien.
- Aucune source web de moins de 72 h en quatre recherches.
- **Aucun nouveau pari.** Le livre porte déjà SHY, l'OAS HY et LQD, et IEF (décision du 15/12) porte la duration. Tout pari sur l'OAS HY, HYG, JNK, les prêts ou le front court en doublerait un. Un pari relatif est exclu.

## Désaccords

- **Le sens du resserrement.** Pour moi, c'est un retour au calme, avec VIX et MOVE en baisse sur la semaine. Pour `high-yield-credit-analyst`, ces −28 pb se font sur des volumes de fin d'année, alors que le fond se dégrade (stress St. Louis +0,47 pt sur un mois, au 11/12). Aucune donnée quotidienne ne tranche.
- **Comment le livre lit le pari OAS.** Avec p 0,60, « OAS HY sous 4,20 » juge l'événement **MOINS** probable que sa fréquence historique : son intention est baissière. Mais sa probabilité dépasse 0,5 dans le sens « reste sous », il entre donc dans les poids comme une vue **favorable**. J'accepte l'objection, qui part au comité.
- **SHY.** La ligne est portée à 81 % par la tendance, dont l'IC obligataire est négatif sur toute l'histoire (−0,030, t −1,8). Pour moi, la thèse tient sur le taux réel (2,84, percentile 99, 18/12). La question reste ouverte.

## Surveillance du livre

- **Le pari LQD négatif est à 6 pb de son invalidation** (OAS IG à 0,96 contre un seuil de 0,90). Le 10 ans (4,98 au 18/12) s'est éloigné de son autre seuil, 4,70.
- Pari SHY : DGS2 à 4,81 contre un seuil de 5,05. Ce taux date du 18/12.
- Pari OAS HY : 63 pb de marge, et 39 pb pour son invalidation HY − IG.
- La paire LQD/HYG de ma mémoire, non inscrite, est à 7 pb de son seuil d'abandon (OAS HY 3,50).

## Propositions

```yaml
proposals: []
# Aucune proposition. La vue baissière n'a ni véhicule qui ne double les paris SHY, OAS HY,
# LQD ou la décision IEF, ni déclencheur daté de moins de 72 h. Règle du 17/12 tenue.
# market : OAS HY 3,57 et IG 0,96 au 21/12 ; MOVE 86,86 au 22/12 (dossier).
# houses : contre le crédit, Goldman Sachs (16/11) HYG -1 et LQD -0,5 ; Morgan Stanley (16/11)
#   LQD 0 ; BlackRock (09/11) SHY +1.
# model : HY positif (macro +0,6), mais IC macro crédit de 0,019 sur toute l'histoire (t 0,99).
# invalidation : le desk rouvre la question si HY - IG dépasse 3,00, si le stress St. Louis
#   passe au-dessus de 0, ou dès qu'un des trois paris est noté ou invalidé.
```

## Questions au comité

1. À la prochaine notation, faut-il présenter « OAS HY sous 4,20 » (0,60) dans le sens de son intention, soit « au-dessus de 4,20 » à 0,40, pour que les poids le lisent comme baissier ?
2. Faut-il suivre chaque jour le pari LQD, à 6 pb de son invalidation ?
3. Pour l'équipe quant : peut-on dater les distributions mensuelles dans le scanner, pour que les z d'ETF obligataires arrivent déjà corrigés ?

Pas d'alerte de consensus (séance du 18/12) : aucune ligne de biais commun n'est requise.
