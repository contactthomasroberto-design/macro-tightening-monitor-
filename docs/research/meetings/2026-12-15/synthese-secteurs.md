# Synthèse pour le CIO — Desk Secteurs — 15/12/2026

*Rédigée par `financials-analyst`. Portefeuille modèle sur papier, aucune recommandation. PV : `pv-secteurs.md`. Rôles imposés : `metals-analyst` baissier, `semis-tech-analyst` statu quo.*

## En bref

1. **EWY −13,9 % et EWT −11,0 % le 15/12 : probable erreur de cotation, non retenue.** TSM ADR −0,4 %, SOXX +1,4 %, MU +4,5 % et USD/KRW stable (1 341) le même jour ; SK Hynix et Samsung n'ont pas de séance du 15/12 dans le parquet (dernière cote au 14/12) et les chiffres signalés (−3,0 % et −2,2 %) restent loin de −14 %. Aucune source web du 15/12 trouvée. À faire vérifier par le quant avant le recalcul des poids.
2. **Financières : la faiblesse est réelle, le stress de crédit ne l'est pas encore.** XLF −9,6 % en un mois (z −2,7), KRE −16,5 %, REM −6,0 % le jour (z −3,4) ; mais OAS HY 3,85 %, IG 1,01 %, NFCI −0,42.
3. **Métaux** : cuivre −13,8 % en un mois, or −32 % du plus haut ; le modèle est positif sur le cuivre surtout via value, famille à IC complet négatif.

## Accords

- Ne rien construire sur EWY/EWT tant qu'une source primaire ne confirme pas la cotation.
- L'allègement du capital bancaire (règlement final du 10/12, [communiqué Fed](https://federalreserve.gov/newsevents/pressreleases/bcreg20261210a.htm)) n'entre en vigueur qu'au 1/1/2028 : ce n'est pas un catalyseur à 5 semaines. Mon pari XLF > +2 % (0,42 contre 0,49 historique) perd son argument principal ; il n'est pas modifié.
- Les signaux value soutenant CPER et XLF sont à décoter (IC complet −0,019, t −2,4).
- Aucune nouvelle idée sur la poche semis : MU au 22/01, fréquence historique 0,58, desk à 0,58-0,60 ; résultats Micron le 17/12 (guidance 61,5 Md$ contre consensus 56,6 Md$, source du 19/11), mais +16,2 % en 5 séances déjà acquis.

## Désaccords

- **Cuivre (principal)** : `metals-analyst`, dans son rôle baissier, voit encore de la liquidation possible (gérants COMEX nets acheteurs, 8,1 % de l'intérêt ouvert, percentile 36 ; dollar large z +1,8 ; importations chinoises de minerai −11,1 % sur un an en novembre). Ce scénario contredit son propre pari CPER > 0 à 0,55, déjà sous la naïve de 0,57. Non tranché ; pas de proposition, faute d'écart de 5 points défendable.
- **Financières** : `metals-analyst` estime que ma queue basse XLF rejoint le biais du jour et que les indicateurs de stress disent l'inverse ; je maintiens une probabilité modeste (+7 points), adossée à la pente et à la prime obligataire, pas au récit.
- **Semis** : `semis-tech-analyst` (statu quo) défend les poids actuels (modèle 100 % d'accord, micro IC 52 semaines 0,163, t 2,2) ; je note que l'asymétrie avant résultats est défavorable. Son pari NVDA (−19 % depuis le 17/11) est très probablement perdu.

## Consensus pessimiste du jour

Le desk y participe avec une proposition baissière (XLF), mais ce n'est pas le biais commun : elle s'appuie sur des séries mesurées et externes (pente 3 mois-10 ans 0,47, z −1,6 ; excess bond premium +0,19, z +1,6), son écart à l'histoire est limité à 7 points, elle va contre le modèle, et le desk a refusé deux pistes baissières de la séance (EWY/EWT sur donnée douteuse, cuivre). Le CIO doit lire cette proposition comme un dixième pari du même côté et lui appliquer l'avocat du diable en priorité.

## Proposition

Fréquence historique (10 ans, 38 jours calendaires, calcul sur `snapshot/live/data.parquet`) : XLF sous −3 % = 0,20. Probabilité du desk 0,27 : écart +7 points, au-dessus du seuil de 5.

```yaml
proposals:
  - ticker: XLF
    direction: below
    threshold: -0.03         # depuis 53,02 $ (clôture du 15/12), soit environ 51,43 $
    horizon: 2027-01-22
    probability: 0.27        # fréquence historique 0,20 sur 10 ans : +7 points
    vehicle: XLF
    invalidation: "XLF au-dessus de 55,50 $ en clôture, ou OAS HY (BAMLH0A0HYM2) sous 3,50 %, ou pente 3 mois-10 ans au-dessus de 0,80"
    rationale: "Pente 3m-10Y 0,47 (−0,31 sur un mois, z −1,6) : marges sous pression après la hausse Fed du 9/12 ; excess bond premium +0,19 (z +1,6) ; KRE −16,5 % et REM −6,0 % (z −3,4) ; allègement de capital effectif seulement en 2028. Cohérent avec le pari ouvert XLF > +2 % à 0,42 : queues plus épaisses que l'histoire, surtout à la baisse"
    market: "OAS HY 3,85 % et IG 1,01 % au 14/12, NFCI −0,42 : le crédit n'intègre pas de stress bancaire ; le pari suppose une dégradation que les spreads n'intègrent pas encore. Pas de volatilité implicite XLF dans le dépôt"
    houses: "aucune vue publiée sur XLF dans config/house_views.yaml ; d'accord indirectement : Goldman Sachs (16/11, élargissement des spreads, HYG −1, LQD −0,5) ; contre : Morgan Stanley (16/11, surpondération maximale des actions)"
    model: "contre le modèle : XLF positif (trend +0,1, macro +0,3, value +0,2, accord 75 %, docs/research/desk/financials-analyst.md) ; value a un IC complet négatif (t −2,4) et macro un IC 13 semaines de −0,115, d'où une décote du signal"
```

Question au quant : vérifier les clôtures EWY/EWT du 15/12 (source et ajustements) et ajouter la séance de Séoul du 15/12 au parquet.
