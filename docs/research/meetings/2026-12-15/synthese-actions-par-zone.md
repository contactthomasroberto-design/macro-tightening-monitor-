# Synthèse — Desk « Actions par zone » — 15/12/2026

*Rédigée par `emerging-markets-analyst` (responsable) avec `japan-asia-analyst`. PV : [pv-actions-par-zone.md](pv-actions-par-zone.md). Portefeuille modèle sur papier, aucune recommandation.*

## Statut de la donnée suspecte : EWY −13,9 %, EWT −11,0 %

**Très probablement une erreur de cotation, pas une baisse réelle de cette ampleur. Ce n'est pas confirmé par une clôture officielle.**

- **Incohérence avec les sous-jacents.** SK Hynix fait −3,0 %, Samsung −2,2 % et le won −1,3 % (USD/KRW de 1 323 à 1 341). Cela donne environ −4 % attendu pour EWY. Côté Taïwan, l'ADR TSMC fait −0,4 % (323,20 → 321,75) alors qu'il pèse environ la moitié d'EWT.
- **Instabilité.** Le chiffre a bougé dans la journée : −13,9 %/−11,0 % dans le dossier, puis −18,1 %/−16,7 % dans `scanner/latest.md`. C'est une cotation Yahoo en séance, pas une clôture.
- **Détachement de dividende.** Market Chameleon et Dividendmax datent le prochain détachement d'EWY au **15/12/2026**. Le montant estimé est d'environ 2 à 3 $, soit environ 2 % du cours ; l'an dernier, le détachement avait coûté −1,3 % au cours d'EWY dans le dépôt. Aucune source trouvée pour EWT. Je n'ai trouvé aucune clôture du KOSPI datée du 15/12.
- **Lecture du desk.** Baisse réelle d'environ −4 à −6 % en prix, dividende compris. Le reste, environ 8 à 12 points, est un artefact.
- **Conséquences.**
  - Les z-scores des alertes d'EWY (−3,3) et d'EWT (−2,5) ne doivent pas être lus tels quels.
  - Tout calcul de rendement qui part du cours du 15/12 est contaminé.
  - À recontrôler sur la clôture du 16/12.

## Accords

1. On n'utilise pas le chiffre du jour pour EWY et EWT ; on attend la clôture du 16/12.
2. **Indépendamment de l'artefact, l'Asie du Nord est faible** :
   - EWT −26,4 % sur un mois (tendance −1,45) et EWY −15,9 % (−0,67) ;
   - Samsung −14,1 % sur un mois, SK Hynix à −52 % de son plus haut ;
   - indicateur avancé OCDE en baisse pour la Corée (−0,89 sur 3 mois) et pour la Chine (96,49, −1,22).
3. **Cette faiblesse dépend surtout du pari IA américain**, pas d'un facteur régional propre. Elle doit être arbitrée au comité avec les paris SPY, pas en double.
4. **Les voix externes ne suivent pas le pessimisme du desk** :
   - Goldman surpondère la Corée (15/11) et reste à l'achat sur Samsung et SK Hynix (10/11) ;
   - HSBC surpondère Taïwan ;
   - le modèle est positif sur HYNIX et SAMSUNG (docs/dashboard/why.csv, config/house_views.yaml).
5. **Le complexe émergent est hétérogène, pas en capitulation** :
   - médiane à −7,3 % sur un mois, contre −7,7 % pour les actions monde ;
   - INDA à +3,6 % sur un mois (tendance +0,83) et QAT à +4,7 %.

## Désaccords

- **Lecture de la faiblesse en Asie.** `japan-asia-analyst` (rôle baissier imposé) y voit le début d'une sortie des capitaux étrangers de l'Asie de la mémoire IA. Ses arguments : un won plus faible et la contagion du jour (EWS −3,0 %, KSA −2,7 %, TUR −5,1 %). `emerging-markets-analyst` répond que :
  - le won n'est pas en stress (+7 sur un mois, z +0,2) ;
  - aucune source n'explique TUR ou KSA ;
  - trois alertes au-delà de z −2,5 sur une soixantaine d'instruments restent proches du hasard.
- **Âge des vues publiées.** Les vues de Goldman et HSBC datent de mi-novembre, avant le décrochage de décembre. Le desk baissier les juge en voie de péremption ; le desk « statu quo » les garde comme référence tant qu'elles n'ont pas été révisées.

## Consensus pessimiste du jour

Les 9 paris de la séance sont pessimistes (docs/dashboard/consensus_check.csv). Le desk refuse d'en ajouter un dixième fondé sur une donnée probablement fausse.

## Paris en cours du desk

EWZ sous 28 $ au 29/01 : p=0,25 pour une probabilité naïve de 0,20, soit un écart de +0,05. EWZ cote 28,79. Rien de neuf, pas de changement.

## Propositions

**Aucune.** Les deux idées examinées ne s'écartent pas assez de l'histoire. Les probabilités naïves sont calculées sur 10 ans de données du dépôt, pour un horizon de 22 séances.

| Idée testée | Probabilité naïve | Probabilité du desk | Écart | Verdict |
|---|---|---|---|---|
| EWY au-dessus de −5 % | 0,80 | ~0,78 | −2 points | pas d'idée |
| EWT au-dessus de 0 | 0,62 | ~0,60 | −2 points | pas d'idée |

De plus, ces deux idées partent d'un cours contaminé par l'artefact.

```yaml
proposals: []
```

## Questions pour le comité et l'équipe quant

1. Ajouter au scanner un contrôle de cohérence ETF / sous-jacents. Exemple : signaler tout écart de plus de 5 points entre EWY et la moyenne Samsung/Hynix convertie en dollars, ou entre EWT et TSM.
2. Neutraliser les détachements de dividende dans les z-scores, en utilisant un rendement total plutôt que le cours.

## Sources (consultées le 15/12/2026)

- [Market Chameleon, dividendes d'EWY](https://marketchameleon.com/Overview/EWY/Dividends/) : détachement le 15/12/2026, montant estimé 2,67 à 2,95 $.
- [Dividendmax, dividendes d'EWY](https://www.dividendmax.com/united-states/nyse-arca/exchange-traded-funds/blackrock-btc-ishares-msci-south-korea-capped-etf/dividends) : détachement le 15/12/2026, paiement le 18/12/2026.
- Recherche sur la clôture du KOSPI du 15/12/2026 : aucun résultat daté ; le plus récent est un article du [Korea Times du 28/10/2026](https://www.koreatimes.co.kr/economy/20261028/sk-hynix-eases-ai-peak-fears-pushing-kospi-above-6000), sans valeur pour le jour.
