# Financières, crédit IG et immobilier : note de comité du 2026-12-15

*`financials-analyst`, 15/12/2026. Première note de cet auteur au dépôt : aucune note précédente à comparer. Portefeuille modèle sur papier, aucune recommandation à quiconque.*

## 1. Thèse en trois lignes
- Les banques américaines sont en marché baissier (KBW à plus de 21 % sous son pic d'août) après la hausse de la Fed du 9/12 ; le mouvement est lent et persistant, pas un krach de liquidité. Le crédit IG, lui, ne signale pas de stress : l'OAS s'écarte de 10 pb en un mois mais reste proche de ses plus bas historiques.
- Horizon 4 à 6 semaines, confiance faible (40 %) : un rebond technique de XLF est plausible (z -2,3, relâchement du capital), mais la tendance et la politique monétaire jouent contre. Je ne tiens pas le « +1,0 » du consensus pour fiable (voir 5).
- LQD « positif » dans le desk repose sur la duration (10 ans -10 pb), pas sur le spread. Une surprise négative viendrait du spread ou d'une remontée des taux.

## 2. Réponses aux points de l'agenda

| Point | Réponse | Confiance |
|---|---|---|
| LQD : signaux positifs contre vues publiées -0,2 | Le +1,3 % du mois vient des taux. L'OAS IG est passé de 0,89 à 0,99 % (+10 pb) et l'OAS HY de 3,20 à 3,80 % (+60 pb). Les deux vues « -0,2 » sont à vérifier (voir ingénierie). Je donne raison aux vues sur la direction du spread, tort sur le niveau de conviction. | moyenne |
| XLF : mouvement d'un mois à z -2,3 | Confirmé par mes calculs : 53,66 $ le 14/12 contre 58,21 $ un mois plus tôt, soit -7,8 %. Cause identifiée : Fed (9/12), inflation, rumeurs de crédit. Ce n'est pas un artefact de données. | haute sur le chiffre |
| LQD : corrélation à SPY -0,30 sur 3 mois | LQD se comporte comme un proxy Treasuries pendant la baisse des actions. Pas un signal en soi. | moyenne |
| XLF : consensus +1,0 contre nos +0,15 | Je soupçonne une erreur d'attribution : la seule publication Goldman sur les banques dans le rapport du jour concerne les banques chinoises (ICBC). Voir « Pour l'ingénierie ». Je ne retiens aucune vue publiée sur XLF. | moyenne |
| Stress « crise de crédit » -15,6 % (> 15 %) | Les pertes listées sont SPY -7,2 %, VGK -2,7 %, MU -1,9 % : le dépassement vient du bêta actions, pas de la poche financières ou crédit (XLF 0 %, LQD 0 %). Réduire le bêta ou monter les puts relève du risk-manager. Je n'ai pas recalculé le test. | moyenne |

## 3. Les données

| Série (dépôt, snapshot/live/data.parquet) | Dernier | Il y a ~1 mois | Lecture |
|---|---|---|---|
| XLF (14/12) | 53,66 $ | 58,21 $ | -7,8 % ; -9 % du plus haut |
| LQD (14/12) | 104,00 $ | 102,61 $ | +1,3 %, portée par la duration |
| VNQ (14/12) | 94,82 $ | 96,44 $ | -1,7 % ; 12 mois +10,0 % |
| OAS corporate IG, BAMLC0A0CM (11/12) | 0,99 % | 0,89 % | plus haut des 40 dernières séances |
| OAS HY, BAMLH0A0HYM2 (11/12) | 3,80 % | 3,20 % | +60 pb en un mois |
| Pente 10 ans - 3 mois (14/12) | 0,47 | 0,78 | aplatissement : marges bancaires sous pression |
| NFCI (04/12) | -0,42 | -0,52 | conditions encore souples |
| Rendement BBB, BAMLC0A4CBBBEY (11/12) | 6,13 % | 6,18 % | stable |
| Fed, taux effectif / attendu à 12 mois | 4,14 % / 4,63 % | | environ deux hausses supplémentaires dans les prix |

Sources externes datées :
- Marché baissier bancaire : KBW à plus de 21 % sous son pic, 24 valeurs sur 24 en baisse le 10/12, huit des dix plus grandes banques à -20 % ou pire (ZeroHedge, 11/12/2026, chronique d'opinion de Phoenix Capital Research, donc seconde main) : [lien](https://www.zerohedge.com/news/2026-12-11/bank-stocks-enter-bear-market).
- Capital : les régulateurs allègent les exigences des grandes banques le 10/12 ; l'analyse de la Fed citée donne -4,1 % de Tier 1 pour les catégories I et II. Le statut final ou proposé diffère selon les sources et reste à confirmer sur le communiqué de la Fed : [Insurance Journal, 11/12](https://www.insurancejournal.com/news/national/2026/12/11/895537.htm), [ABA Banking Journal, 12/2026](https://bankingjournal.aba.com/2026/12/banking-regulators-approve-revised-capital-requirements/).
- Crédit privé : Fitch, taux de défaut des prêts privés américains de 6,3 % sur 12 mois à fin T3 2026, record ; la plupart des événements sont des PIK ou des extensions de maturité, les faillites pures ne représentent que 0,3 % ([résumé](https://inforcapital.com/news/private-credit-defaults-hit-record-63-in-q3-fitch/), date de publication non vérifiée).
- Spreads IG : OAS « au plus serré depuis près de 30 ans » en août ([Schwab, août 2026](https://www.schwab.com/learn/story/corporates-or-treasuries-shrinking-credit-spreads)) ; spreads USD, EUR, GBP à 5 pb les uns des autres, émetteurs tech environ 25 pb au-dessus de l'indice USD ([Allianz Trade, mis à jour 3/12/2026](https://www.allianz-trade.com/en_global/news-insights/economic-insights/The-great-credit-divergence.html)).

Preuve faible : je n'ai trouvé aucune publication de moins de 72 h chiffrant les spreads IG ou donnant une vue explicite sur XLF ou LQD. Les recherches web ont renvoyé surtout des perspectives de début 2026.

## 4. Analyse
- **Fondamentaux bancaires.** L'aplatissement 10 ans - 3 mois (0,47 contre 0,78) et une Fed qui monte sans que le long bout suive réduisent la marge d'intermédiation. La chronique citée pointe aussi moins de crédit nouveau et plus de défauts ; je n'ai pas de série officielle de défauts bancaires à jour pour le confirmer.
- **Crédit privé.** Le record Fitch (6,3 %) est dominé par des défauts « doux » (PIK, extensions) ; exposition des grandes banques de plus de 185 Md$ d'après Bloomberg en avril 2026 (source de seconde main, non revérifiée). Canal de transmission réel mais lent, à surveiller aux résultats de mi-janvier.
- **Valorisation.** Pas de P/E ni de P/B vérifié dans le dépôt : je ne chiffre pas la valorisation relative. Un commentaire de marché (Bespoke, via recherche web) parle de retour à la juste valeur, sans donnée exploitable ici.
- **Technique.** XLF à son plus bas des 40 dernières séances, sous sa moyenne des 40 jours ; volatilité 18 %. LQD, à 104,00 $, est près de son plus haut de 40 jours (104,23 $).
- **Catalyseurs.** Résultats des grandes banques américaines à la mi-janvier 2027 (dates exactes à confirmer), prochaine réunion de la Fed, CPI de janvier, finalisation de la règle de capital.

## 5. Consensus et écart
Le rapport du jour affiche un consensus XLF de +1,0 sur 30 jours. Je ne le retrouve pas dans les publications que j'ai lues : la ligne « Goldman Sachs → US financials sector + » pointe vers une note sur les banques chinoises. Tant que l'attribution n'est pas corrigée, l'écart « consensus +1,0 contre nos +0,15 » n'est pas un désaccord utilisable. Pour LQD, je n'ai pas pu relire les deux vues « -0,2 ».

Fiabilité des familles (docs/research/quant/models.md) : trend IC 52 semaines 0,072 (t 1,5), macro 0,023 (t 0,5), regime -0,018 (t -0,6), value 0,026 (t 1,0 ; IC historique négatif -0,019, t -2,4), carry 0,077 (t 1,2), micro 0,158 (t 2,1). Aucune famille ne suffit seule : regime est négative et value a un IC historique négatif, donc je n'appuie aucun pari sur elles. Le « positif » de XLF (trend +0,1, macro +0,3, value +0,2) repose sur des familles faibles.

## 6. Scénarios à 5 semaines

| Scénario | Prob. | XLF | LQD | VNQ |
|---|---|---|---|---|
| Central : stabilisation, rebond partiel des banques, spreads stables | 45 % | +2 % | +0,3 % | 0 % |
| Haussier : détente des taux, capital allégé, résultats solides | 20 % | +7 % | +1,5 % | +4 % |
| Baissier : provisions en hausse, spreads IG vers 1,15 %, Fed plus dure | 35 % | -7 % | -1,5 % | -5 % |

Les effets en pourcentage sont mes estimations de jugement à partir des volatilités du dépôt (XLF 18 %, LQD 6 %, VNQ 16 %), pas une sortie de modèle.

## 7. Ce qui me ferait changer d'avis
- Haussier sur XLF abandonné si XLF clôture sous 50,50 $ ou si l'OAS HY dépasse 4,50 %.
- Baissier sur LQD abandonné si l'OAS IG revient sous 0,90 % avec un 10 ans sous 4,60 %.
- Une publication officielle de la Fed ou de la FDIC montrant une hausse des défauts bancaires m'obligerait à revoir XLF à la baisse.
- Une vue explicite d'une institution identifiable sur XLF ou LQD, datée et sourcée.

## 8. Implication pour le portefeuille
XLF 0 %, LQD 0 %, VNQ +2,9 % : le livre n'a pas d'exposition directe aux financières ni au crédit IG. Les paris ci-dessous sont des paris de recherche.

## 9. Expression et dimensionnement
- Pari 1 : XLF directement. Un pari de 1 % de la VL représente environ 0,18 pt de volatilité autonome et environ 7 pb de VL dans le scénario baissier. Pari encombré : probablement non (marché baissier, positionnement non vérifié, pas de donnée CFTC pour XLF).
- Pari 2 : LQD, contraire au signal du desk. Perte maximale limitée par la portée (environ +0,35 % par mois, estimation).
- Asymétrie : faible sur les deux, d'où des probabilités proches de 0,5 que je ne fais pas passer pour de la conviction.

## 10. Propositions

```yaml
proposals:
  - ticker: XLF
    direction: above
    threshold: 0.02          # rendement depuis la clôture du 14/12 (53,66 $), soit environ 54,73 $
    horizon: 2027-01-22
    probability: 0.42
    vehicle: XLF
    invalidation: "XLF clôture sous 50,50 $ (-6 %), ou OAS HY FRED BAMLH0A0HYM2 au-dessus de 4,50 %"
    rationale: "Rebond après un mouvement à z -2,3 et allègement du capital ; résultats bancaires de mi-janvier. Preuve faible : tendance et Fed contre, sigma à 5 semaines environ 5,6 %, donc seuil +2 % atteint avec un peu moins d'une chance sur deux."
  - ticker: LQD
    direction: below
    threshold: 0.0           # rendement total nul : prix sous 104,00 $ le 22/01 (hors coupon, à vérifier dans les données)
    horizon: 2027-01-22
    probability: 0.45
    vehicle: LQD
    invalidation: "OAS IG (BAMLC0A0CM) sous 0,90 % avec 10 ans sous 4,60 %, ou LQD clôture au-dessus de 106,50 $"
    rationale: "Spreads en élargissement (+10 pb IG, +60 pb HY en un mois) et deux hausses de Fed attendues ; le +1,3 % du mois vient de la duration. Faible conviction : le coupon pèse environ +0,35 % par mois."
```

```yaml
views: []
```

Aucune vue publiée explicite et récente (moins de 30 jours) sur XLF, LQD ou VNQ n'a pu être vérifiée.

## Pour l'ingénierie
1. Section 4 du rapport du jour : la ligne « Goldman Sachs → US financials sector + » renvoie à un article sur les banques chinoises (ICBC). Le consensus XLF +1,0 en dépend peut-être.
2. Même section : la ligne « Citi » pointe vers un article sur Jefferies et l'Inde ; la ligne « Amundi » vers un article de presse coréenne sans recommandation. L'attribution de l'institution semble faite sur des mots-clés du titre.
3. La note de desk affiche « -0.0 pt/an » pour LQD (signe négatif sur zéro), cosmétique. Les deux vues « -0,2 » de LQD ne sont pas listées avec leur source : impossible à auditer.
4. Séries FRED (OAS) datées du 11/12, prix du 14/12 : décalage normal, à garder en tête.

## Question pour l'équipe quant
La famille trend donne XLF à +0,1 alors que le titre est à son plus bas des 40 séances, -9 % du plus haut, après quatre mois de baisse : quelle fenêtre produit ce signe, et le score tient-il compte du plus bas relatif ?

## Sources
- [ZeroHedge, 11/12/2026](https://www.zerohedge.com/news/2026-12-11/bank-stocks-enter-bear-market) (opinion, seconde main)
- [Insurance Journal, 11/12/2026](https://www.insurancejournal.com/news/national/2026/12/11/895537.htm)
- [ABA Banking Journal, 12/2026](https://bankingjournal.aba.com/2026/12/banking-regulators-approve-revised-capital-requirements/)
- [Fitch via Infor Capital, T3 2026](https://inforcapital.com/news/private-credit-defaults-hit-record-63-in-q3-fitch/)
- [Allianz Trade, 3/12/2026](https://www.allianz-trade.com/en_global/news-insights/economic-insights/The-great-credit-divergence.html)
- [Schwab, août 2026](https://www.schwab.com/learn/story/corporates-or-treasuries-shrinking-credit-spreads)
- [Bank of Canada, rapport de stabilité financière 2026](https://www.bankofcanada.ca/publications/financial-stability-report/financial-stability-report-2026/rapid-growth-in-private-credit-has-created-vulnerabilities/)
