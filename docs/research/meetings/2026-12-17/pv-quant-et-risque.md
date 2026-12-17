# PV — Desk Quant et risque — 17/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*

- **Présent** : `risk-manager`. Absents : `quant-researcher`, `signals-researcher`, `portfolio-construction-quant`, `execution-trading-analyst`, `stress-testing-analyst`.
- **Objet** : le pari 2026-11-18-risk-manager-1 (AGG négatif depuis le 18/11) arrive à échéance demain, le 18/12.
- **Entrée** : dossier-quant-et-risque.md du jour. Pour les tableaux (modèle, maisons, bulletin), on y renvoie. Un seul fichier a été ouvert en plus, pour trancher un point : les clôtures d'AGG et du 10 ans dans snapshot/live/data.parquet.

## Contre-thèses imposées (écrites par `risk-manager`)

### Scénario baissier

Le taux réel à 10 ans est à 2,77 %, au 99e percentile sur 20 ans (bulletin, section 4 bis). Si la glissade des Treasuries du jour (Bloomberg, News du desk) devient un choc de taux, actions et obligations baissent ensemble, comme en 2022. Dans ce cas, ma lecture « mes trois paris ouverts sont un seul pari risk-off » est fausse. Mon pari AGG au-dessus de +0,5 % perdrait, mais SPY −3 % et HYG −2 % pourraient gagner : mes paris se couvriraient entre eux au lieu de se cumuler. Ce scénario pourrait même sauver le pari qui expire, à condition qu'AGG perde 0,68 % en une séance.

### Statu quo

Rien ne casse avant la fin de l'année. Le VIX recule à 20,83 (−2,94 pt sur la journée), le MOVE est à 86,62 (59e percentile) et l'OAS haut rendement est stable (3,89, −2 pb). Le pari du 18/11 expire perdu, sans bruit. Le portage remet AGG en hausse lentement et découple ce pari de SPY et de HYG, qui ne bougent pas assez pour atteindre −3 % et −2 %. Dans ce cas, mon alerte de concentration est exagérée : en marché calme, mes paris ne perdent pas ensemble, ils perdent un par un, et rien n'impose de changer quoi que ce soit.

## Position de `risk-manager`

1. **Pari qui expire (AGG sous 0 %, p 0,45).** Dans les données du dépôt, AGG vaut 95,19 à la clôture du 18/11 et 95,83 le 17/12. Ce dernier point a été relevé à 17 h 11 UTC, en séance : il est provisoire. Cela fait +0,68 %. Pour gagner, il faut une baisse d'au moins 0,68 % demain. Sur 10 ans, une telle baisse arrive dans 2,2 % des séances (volatilité quotidienne de 0,27 % sur 250 séances). Ma probabilité est d'environ 2 % : le pari est perdu.
2. **Fait nouveau.** Bloomberg : « Treasuries Extend Slide as Stock Rebound Saps Haven Demand ». Ce jour-là, actions et obligations vont en sens contraire. C'est l'hypothèse qui rend cohérents mes paris SPY −3 %, HYG −2 % et AGG +0,5 %. Son revers : les trois forment un seul pari risk-off, et un rebond du marché les fait tous perdre. AGG +0,5 % (base : clôture du 16/12) est déjà à −0,37 % à mi-séance. Il lui faut +0,87 % d'ici au 22/01.
3. **Correction de ma mémoire.** Le 10 ans vaut 4,84 % au 15/12 dans les données ; 4,88 % était le niveau du 11/12. L'invalidation (5,07 %) est à 23 pb. Les clôtures du 16/12 et du 17/12 manquent encore.
4. **Statu quo** : la thèse tient (OAS HY 3,89 sous 4,20, VIX 20,83 sous 30). **Semis** : non revue, la part de risque n'est pas dans le dossier.
5. **Aucune proposition.** Un pari sur le VIX ou le crédit ajouterait au même facteur. Un pari de duration doublerait IEF et AGG (rejeté le 16/12). Un pari risk-on ne servirait qu'à couvrir mon registre, ce qui n'est pas une opinion.
6. **Web** (2 requêtes : 10 ans au 17/12, séance obligataire du 16/12) : aucune source de moins de 72 h, rien n'est retenu. Les seules sources du jour viennent du dossier : [Bloomberg, Treasuries Extend Slide](https://news.google.com/rss/articles/CBMipwFBVV95cUxNYXhKWS1GaEltZDBKa3lRS1dSc0xOeEVjVm5pVXRwNll5dXdVbms1Z0dpMjRPWlBDTXBLWDU5bTR6dExGTFB3ZXp4NGVzdzZYblFRR0oxZnVmbkpmOWdyOW1hbHl0YTE4S0d5X1RIVHBJWEdCUTJqcXdZdnhSaGpOSW9NaVRpVWNsNVZ2SWdvOHctVGlCNXJ5VnVIXy0tb2J6bXZrbzRCZw?oc=5) (17/12) et [Reuters, Dollar retreats from 21-month peak](https://news.google.com/rss/articles/CBMirgFBVV95cUxON0dDYUZ2LVYtTWI5R2h3aFdKblR6a1UzMEVQakFSdkJZczJzdUM0ODlab2ptd1dKMnZjdThHV0dtYVBfTHBUTVFHZGNyQ0ZaV2dBTTVjY1ZYVVBrenNkZDJGQ0FYN3lmSU9XWnRiMDBTdkw5VF9hWXc3bjVrSUNGUkhaOVY3eHFack01UWp4OXhDYTBXVW9EWjBJbTc3N0pYOFkyQ19sV3BlTEc2cVE?oc=5) (17/12).

**Question aux quants** : quelle est la probabilité que mes trois paris ouverts perdent ensemble, comparée au produit de leurs probabilités séparées ?

## Tour de critique (auto-critique, seul membre présent)

Une seule séance ne mesure pas une corrélation. Une journée où les actions montent et les obligations baissent ne prouve pas le régime : la corrélation à 52 semaines était de −0,04 au 18/11, ce qui veut dire en pratique aucune. Mon argument de concentration repose donc sur une hypothèse aussi peu vérifiée que celle du 18/11. Il faut la mesurer, pas l'affirmer : c'est l'objet de la question posée aux quants. Second point : le +0,68 % est un point de mi-séance, et la probabilité de 2 % pourrait bouger à la clôture. Elle ne changera pas d'ordre de grandeur. Enfin, ne rien proposer est cohérent seulement si le comité ne lit pas ce choix comme une conviction.
