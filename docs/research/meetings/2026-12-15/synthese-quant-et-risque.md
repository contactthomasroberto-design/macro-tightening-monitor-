# Synthèse pour le CIO — Desk Quant et risque — 15/12/2026

*Rédigée par `risk-manager`. Présents : `risk-manager`, `stress-testing-analyst`. Réunion courte, motivée par l'échéance du pari `2026-11-18-risk-manager-1` le 18/12. Portefeuille modèle sur papier ; aucun pari, poids, décision ni paramètre n'est modifié. Procès-verbal : pv-quant-et-risque.md.*

## 1. État du pari à échéance (AGG < 0 % au 18/12, p = 45 %)

Le pari est presque certainement perdu, mais le résultat n'est pas encore acquis. AGG est à **+1,23 %** depuis le 18/11 et n'a jamais clôturé sous son niveau de départ. Pour gagner, il lui faudrait perdre 1,23 % en trois séances, soit environ 2,6 écarts-types ; cela s'est produit dans 1,3 % des fenêtres de trois séances sur dix ans. Probabilité actuelle de l'auteur : environ 2 %.

La Fed a bien monté le 09/12 (borne haute de 4,00 % à 4,25 %), mais le 10 ans a reculé de 5,07 % à 4,88 %. La prémisse d'une corrélation actions-obligations positive sur 52 semaines était fausse dès l'origine (−0,04 au 18/11 ; −0,47 en quotidien depuis). L'écart à la probabilité naïve n'était que de 4 pts (45 % contre 41 %) et le pari n'avait pas d'invalidation écrite. Fiche complétée : docs/research/postmortems/upcoming/2026-11-18-risk-manager-1.md.

## 2. Risques du livre

Chiffres de la note calculée et des CSV du tableau de bord, au 15/12.

| Mesure | Livre | 60/40 |
|---|---|---|
| Volatilité ex ante | 8,0 % | 9,0 % |
| VaR 95 % à 1 semaine / ES | 1,6 % / 2,8 % | — |
| Drawdown du carnet | 3,8 % | — |
| Pire stress (crédit, HY −20 %) | −13,7 % (limite −15 %) | −20,8 % |
| Taux et actions ensemble (2022) | −11,8 % | −22,7 % |
| Retournement mémoire (DRAM −50 %) | −3,9 % | −2,6 % |

- **Concentration.** SPY porte 32 % du risque et MU 17 %. Les semi-conducteurs pèsent 4,8 % net (9,7 % brut, dont NVDA à −2,4 %) mais **26,6 % du risque ex ante**. C'est la poche la plus mal proportionnée du livre. Elle est portée par la tendance et les vues de maisons (why.csv), pas par la valeur.
- **Semi-conducteurs asiatiques.** Samsung 1,7 %, Hynix 1,6 %, TSM 0,7 %, EWT 1,2 % et EWY 0,8 %, soit environ 6,0 % du livre, auxquels s'ajoute MU (2,8 %), très corrélé. Samsung est à −43 % de son plus haut et Hynix à −52 %, avec des volatilités de 68 % et 85 %. Le stress « retournement mémoire » est le seul cas, avec trois crises rejouées sur huit, où le livre fait pire que le 60/40.
- **Corrélations.** La corrélation actions-obligations est négative (−0,24 sur trois mois, 44e percentile sur dix ans) : AGG (29 % du livre) diversifie actuellement. Le scénario qui casse le livre est celui où ce lien s'inverse (rejeu 2022 : −11,8 %).
- **Crédit.** L'OAS HY est à 3,85 % (+62 pb en un mois, 98e percentile sur trois ans). Sur vingt ans, en revanche, le spread Baa-Treasury est au 8e percentile : le crédit est cher, pas en crise. Désaccord non tranché sur ce point.
- **Donnée suspecte.** Le scanner affiche EWY −13,9 % et EWT −11,0 % le 15/12, alors que le même jour SOX fait +1,5 %, MU +4,5 % et TSM −0,45 %. Hynix et Samsung n'ont pas encore de cours au 15/12 dans le dépôt (dernier point au 14/12 : +2,2 % et −0,2 %). Les −3,0 % et −2,2 % cités en convocation ne figurent pas dans le dépôt. Très probablement une erreur de cotation (environ −0,24 pt de perte fictive sur le carnet), non confirmée par le web. L'équipe quant doit vérifier la source (Yahoo, ajustement de dividende) avant toute lecture par le comité.

## 3. Accords et désaccords

- **Accord** : le pari AGG est perdu selon toute vraisemblance, et sa leçon porte sur la méthode (prémisse non vérifiée, écart à la naïve négligeable). La poche semis est trop chère en risque pour son poids. Le mouvement EWY/EWT ne doit pas être traité comme un signal.
- **Désaccord** : `stress-testing-analyst`, dans son rôle baissier, voit le crédit et la mémoire coréenne comme les deux canaux de contagion probables. La contre-thèse statu quo répond que la Fed a monté sans casser le marché (MOVE en recul à 92, NFCI −0,42), qu'aucun stress ne dépasse la limite et que la fin d'année sera calme.

## 4. Consensus pessimiste du jour

Le contrôle de consensus est **en alerte** : 9 paris sur 9 de la séance penchent du côté du risque (consensus_check.csv). Ce desk n'ajoute donc aucun pari baissier ce soir, et l'avocat du diable du comité doit attaquer ce consensus en priorité.

## 5. Propositions

Aucune idée nouvelle qui diffère à la fois du marché, des maisons et du modèle. La vérification de la cote EWY/EWT est une tâche de données, pas un pari.

```yaml
proposals: []
```
