# Synthèse pour le CIO — Desk Macro et stratégie — 15/12/2026

*Rédigée par `macro-strategist`. Procès-verbal : `pv-macro-et-strategie.md`. Portefeuille modèle sur papier, aucune recommandation à quiconque.*

**En bref** : le desk s'accorde sur un ralentissement de l'activité US, mais pas sur l'inflation. Une seule proposition : IEF au-dessus de +1 % au 22/01. C'est un pari de baisse des taux longs, contre les +47 pb de hausses Fed que la courbe intègre. Écart à l'historique : environ +9 points, selon une estimation locale à confirmer.

## Accords

- **Activité US en perte de vitesse** : emplois −6 k en novembre (moyenne 3 mois +47 k), consommation réelle −0,03 %, Philadelphie −14,6, surprises d'activité à −0,17. Le régime « croissance en hausse » du modèle est en retard sur ces données.
- **Politique restrictive là où elle mord** : taux réel 10 ans 2,79 % (percentile 99, z +2,0), taux hypothécaire 7,23 % (percentile 99).
- **BoJ** : une hausse à 1,50 % les 17-18/12 est quasi certaine (sondage Reuters, 70 économistes sur 70, FXStreet du 09/12, source de plus de 72 h). Le pari `central-bank-watcher` sur le call rate au-dessus de 1,40 % (p=0,70, naïve 0,05, « contre » aujourd'hui) devrait passer du bon côté. La naïve, purement historique, ne voit pas un événement annoncé.
- **Données suspectes** : EWY −13,9 % et EWT −11,0 % le 15/12 ne collent pas avec SK Hynix −3,0 %, Samsung −2,2 % et le won −1,2 %. Le desk n'en tient pas compte. Le calendrier du dossier affiche aussi un communiqué du FOMC chaque jour. Les deux points sont à signaler à l'ingénierie (`docs/engineering/bugs.md`, non modifié par le desk).

## Désaccords

- **Inflation, le point central.** Pour `us-economist` (rôle baissier imposé), le cœur réaccélère : CPI core +3,6 % annualisé sur 3 mois, PCE core +3,6 %, services au-dessus de leur tendance. Dans ce cas, la Fed remonte, actions et obligations baissent ensemble (corrélation positive sur 52 semaines) et une position longue en duration ne protège pas le livre. Ma lecture va dans l'autre sens : les surprises d'inflation sont passées de +0,62 à +0,16 en un mois, le PPI est à −1,7 écart-type, le point mort 10 ans a perdu 16 pb. Rien ne permet de trancher avant le PCE du 23/12 et le CPI de mi-janvier.
- **Statu quo contre retrait des hausses intégrées.** `central-bank-watcher` (statu quo imposé) voit le 10 ans entre 4,75 et 5,00 % jusqu'à fin janvier : IEF ne ferait alors que porter son rendement, soit environ +0,5 %. Il ajoute qu'on achète après −13 pb en une semaine, pendant des fêtes peu liquides. Je retiens l'objection sur le point d'entrée, pas sur le fond : le marché n'est pas statique, il intègre +47 pb à 12 mois (4,61 % contre 4,14 % effectif).

## Consensus

Le desk penche aussi vers le pessimisme sur la croissance. Sa proposition n'est pourtant pas un pari de baisse des actifs risqués. C'est un pari de baisse des taux, qui se range probablement du côté risk-on tant que la corrélation actions-obligations reste positive (à vérifier par le calcul GitHub). Il repose sur une valeur statistiquement extrême (taux réel au percentile 99), pas sur un récit partagé. Le risque de biais commun demeure : un seul modèle tient les trois rôles. Le desk a donc écarté toute proposition baissière sur les actions et le crédit.

## Proposition

| | IEF > +1 % au 22/01 |
|---|---|
| Probabilité du desk | 0,46 |
| Fréquence historique (estimation locale) | ≈ 0,37 |
| Écart | ≈ +9 points |

La fréquence historique vient de `naive_probability` appliquée au snapshot local, dont les séries s'arrêtent au 30/09/2026. GitHub recalculera la naïve exacte. Si elle dépasse 0,41, l'écart tombe sous 5 points et la proposition est à retirer.

Lien avec mon pari ouvert (taux réel 10 ans au-dessus de 2,70 % mi-février) : les deux sont compatibles si la baisse du nominal passe en partie par le point mort.

```yaml
proposals:
  - ticker: IEF
    direction: above
    threshold: 0.01
    horizon: 2027-01-22
    probability: 0.46
    vehicle: IEF
    invalidation: "Treasury 10 ans (DGS10) au-dessus de 5,05 % en clôture, ou CPI core de décembre (publication mi-janvier) à +0,4 % ou plus sur un mois"
    rationale: "Taux réel 10 ans 2,79 % (percentile 99), emplois −6 k, consommation réelle négative, surprises PPI et énergie négatives, point mort −16 pb sur un mois ; catalyseurs : PCE et PIB du 23/12, emploi début janvier, CPI mi-janvier. Fréquence historique ≈ 0,37 (estimation locale à confirmer par GitHub), soit ≈ +9 points"
    market: "la courbe intègre +47 pb de hausses Fed à 12 mois (4,61 % contre 4,14 %, note desk du 15/12) ; deux hausses intégrées d'ici fin 2027 selon Business Today (13/12, seconde main). Le pari suppose le retrait partiel de ces hausses, soit environ −7 pb sur le 10 ans au-delà du portage"
    houses: "d'accord : Goldman Sachs IEF +0,5 (16/11), PIMCO IEF +0,5 (10/06, au-delà de 6 mois), J.P. Morgan AM IEF +0,5 (19/10, stratégique) ; contre : ING taux IEF −0,5 (04/11), BlackRock TLT −0,5 et préférence pour le court (09/11) ; neutre : Morgan Stanley IEF 0 (16/11) ; config/house_views.yaml"
    model: "IEF absent des poids (why.csv) ; sur AGG, le facteur macro est pour (+0,86) et la tendance contre : le pari suit la macro du modèle et va contre sa tendance, qui retarde sur les données d'activité de novembre"
```


> **Contrôle GitHub (15/12, 20h)** : probabilité naïve recalculée par `forecast_check.naive_probability` sur les prix dIEF