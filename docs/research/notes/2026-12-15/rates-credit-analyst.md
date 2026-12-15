# Taux et crédit : note de comité du 2026-12-15 (rates-credit-analyst)

Portefeuille modèle sur papier, aucune recommandation à quiconque. Chiffres du dépôt (snapshot/live/data.parquet, dernière observation 11 ou 14/12) sauf mention.

## Thèse en trois lignes
Après la hausse de la Fed du 9/12 (4,00-4,25 %), la courbe s'aplatit et le portage court (SHY) est la meilleure expression risque/rendement : il paie presque autant que le 10 ans pour une fraction du risque de duration. Le crédit IG est payé au plus bas de sa fourchette historique (OAS 0,99, percentile 90 sur 5 ans) face à une offre record annoncée pour 2027 : nos signaux positifs sur LQD reposent sur des familles faibles. Horizon 2 à 6 semaines, confiance 55 %.

## Ce qui a changé
Pas de note précédente de ma part sur ce dépôt (dossier du 18/11 sans note taux). Depuis le 18/11 : 10 ans 5,07 -> 4,88, 2 ans 4,80 -> 4,74, ACMTP10 0,69 -> 0,56, OAS HY 3,80 (+0,50 sur un mois), OAS IG 0,99 (+0,10), AGG +1,3 %.

## Réponses aux points de l'agenda

| Point | Constat chiffré | Verdict |
|---|---|---|
| LQD : signaux (+) contre vues (-0,2) | Familles : trend -0,4, macro +0,3, regime +0,4, carry +0,1, house -0,2. Rendement BBB 6,13 % (6,16 % le 18/11). Vues : Marlborough, Morningstar IM, Amundi prudents sur le crédit (Reuters 11/12) | Les vues publiées l'emportent : le « positif » vient de regime et macro, dont l'IC 52 s est respectivement -0,018 et +0,023 (non significatifs). Pari faible conviction (voir proposals) |
| IEF : signaux (-) contre vues (+0,1) | 10 ans 4,88, percentile 95 ; réel 2,79, percentile 98 ; ACM 0,56 contre Kim-Wright 0,90 | Pas de pari : portage 7-10 ans à peu près égal au point mort (+4 pb de hausse annulent un mois de portage) ; les stratèges sont partagés (voir views) |
| BWX : signaux (-) contre vue (+0,5, une seule) | 12 mois -4,4 %, vol 7 % ; Bund 10 ans à un plus bas de 4 mois vers 3,15 % (11/12), BoJ le 17-18/12 | Pas de pari : une vue unique, et la hausse BoJ ou la baisse des Bund jouent pour BWX contre notre signal négatif ; nous sommes déjà longs USD (7,6 %) |
| SHY : corrélation S&P en rupture (-0,33 sur 3 mois) | Corrélation niveau 0,00, bêta 0,00, vol 1,8 % | Bruit statistique : SHY est quasi cash. Le point utile est que SHY monte (+0,7 % sur un mois) quand le S&P perd 608 points |
| Pari Fed borne haute > 4,10 (0,93) | DFEDTARU = 4,25 depuis le 10/12 | Gagné en pratique ; reste à confirmer au 31/12 (la Fed a voté 12-0, source Fed ci-dessous) |
| Pari AGG < 0 au 18/12 (0,45) | AGG 96,42 contre 95,19 le 18/11 : +1,3 % | Perdu sauf baisse de 1,3 % en trois séances (improbable) ; la corrélation actions-obligations s'est inversée en novembre |
| ACMTP10 en quotidien | 0,558 au 11/12, -0,13 en 4 semaines alors que Kim-Wright est stable à 0,90 | La baisse est spécifique à ACM ; ne pas lire une compression de la prime de terme sans confirmation |

## Les données

| Série | Dernier | Variation | Source |
|---|---|---|---|
| DGS2 / DGS10 / DGS30 | 4,74 / 4,88 / 5,26 | 2 ans -0,06 depuis 18/11, 10 ans -0,19 | dépôt (FRED) |
| 2s10s / 3m10 ans | 0,14 / 0,47 | -0,10 / -0,31 sur un mois | dépôt |
| Point mort 10 ans | 2,08 (percentile 1 %) | -0,16 sur un mois | dépôt |
| OAS IG / HY | 0,99 / 3,80 | +0,10 / +0,50 sur un mois | dépôt |
| Fed, borne haute | 4,25 | +0,25 le 10/12 | dépôt, [Fed](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf) |
| Positionnement 10 ans (CFTC) | fonds à effet de levier -2,62 M, asset managers +3,22 M (percentile 99 %) | levier -316 k sur un mois | dépôt |

## Analyse
- **Fed et courbe** : hausse unanime à 4,00-4,25 % le 9/12, médiane des projections à 4,6 % fin 2027 ([Yahoo Finance](https://finance.yahoo.com/economy/policy/articles/instant-view-fed-unanimously-raises-191427709.html), 9-10/12, secondaire). Le marché price 4,63 % à 12 mois : la hausse est déjà intégrée, d'où le point mort faible sur IEF.
- **Inflation** : le CPI de novembre à 3,7 % selon un article secondaire ([Yahoo](https://finance.yahoo.com/economy/policy/articles/kevin-warsh-fed-defied-white-163619049.html)) ; je n'ai pas vérifié ce chiffre sur le BLS. Le point mort 10 ans à 2,08 (percentile 1 %) dit que le marché croit la Fed : c'est le taux réel (2,79) qui porte les rendements.
- **Crédit** : Reuters (11/12) cite un spread HY ICE BofA à 377 pb fin novembre, +117 pb en trois mois, plus haut depuis avril 2025 ([lien](https://globalbankingandfinance.com/analysis-ai-debt-binge-starting-rattle-credit-markets)). Deutsche Bank attend environ 320 Md$ d'émissions hyperscalers en 2027, comme en 2026. Les flux HY sont en sortie mensuelle continue. Contre-argument (BlackRock, Brownback) : c'est un effet d'offre, pas de qualité de crédit.
- **Valorisation** : OAS HY à 3,80 reste modeste (percentile 98 % sur 5 ans seulement parce que la période est étroite). Le portage de HYG (rendement environ spread + 10 ans) couvre un mois de vol : P(rendement 20 jours < 0) = 29 % depuis mi-2023, 41 % pour LQD, 21 % pour SHY (calcul sur les séries du dépôt).
- **Signaux** : carry IC 52 s +0,077 (t 1,18, non significatif), IC complet +0,062 (t 3,6, solide). Trend 52 s +0,072 (t 1,5). Macro 52 s +0,023, regime -0,018 : je ne fonde aucun pari sur ces deux familles seules.

## Consensus et notre écart
Goldman (9/12) voit le 10 ans à 4,6 % fin 2027 et préfère le front end ; la revue de stratégistes citée par ROIC (11/11, hors fenêtre) plaçait la médiane autour de 4,8 % avec risque haussier. Nous rejoignons Goldman sur le front end, pas sur la duration longue.

## Scénarios (4-6 semaines)

| Scénario | Prob. | SHY | IEF | LQD |
|---|---|---|---|---|
| Central : Fed en pause, 10 ans 4,75-5,05 | 55 % | +0,3 à +0,4 % | 0 à +0,5 % | +0,2 % |
| Haussier obligataire : CPI doux, actions en baisse | 20 % | +0,6 % | +2 % | +1,5 % si spreads stables |
| Baissier : CPI 3,5 %+ ou offre IG, 10 ans > 5,15 | 25 % | -0,1 % | -2 % | -2 % |

(Estimations d'ordre de grandeur à partir de la duration approximative ; non calibrées sur un modèle du dépôt.)

## Risques et ce qui me ferait changer d'avis
- SHY : DGS2 > 5,05 % en clôture, ou un discours Warsh évoquant 50 pb.
- LQD : OAS IG > 1,10 valide le pari baissier ; OAS IG < 0,90 et HY < 3,40 l'invalide.
- Pari rentable sur la duration : DGS10 < 4,70 avec point mort 10 ans > 2,20 (baisse des réels sans inflation).
- BoJ le 17-18/12 : hausse (probabilité > 80 % selon Nomura RI via une source secondaire) puis chute des JGB/Bund, favorable à BWX.

## Implication pour le portefeuille
AGG pèse 29,1 % (-10,9 points contre le 60/40) ; SHY, LQD, HYG, IEF, TLT, BWX à 0 %. La poche taux est donc une seule position AGG, de duration moyenne (environ 6 ans) et d'IC macro faible. SHY comme complément de portage est la seule modification que je défends.

## Expression et dimensionnement
SHY long : contribution à la vol du livre négligeable (vol 1,8 %) ; une position de 10 % ajoute environ 0,2 point de vol et vaut environ +0,04 % de la VL par mois de portage : l'intérêt est le rôle de réservoir de liquidité, pas le rendement. Coût 2 pb. Position non encombrée (le positionnement CFTC concerne le 10 ans). LQD short : borrow 40 pb/an, taille maximale 1 % de VL en risque ; asymétrie médiocre (portage contre nous : environ 0,45 %/mois).

## Pour l'ingénierie
1. IEF : le desk affiche des vues publiées de +0,1 (4 vues) alors que le rapport du jour (section 4) donne un consensus de -1,0 et notre score de -0,01. Les deux lectures sont incompatibles ; vérifier l'agrégation des vues.
2. OAS HY : +0,50 sur un mois dans le desk, +0,60 dans la section 2 ter du rapport ; fenêtres différentes ou erreur ?
3. Bulletin des familles : IC 13 semaines de carry à +0,308 contre +0,077 sur 52 s : valeur aberrante possible (peu de semaines ?).
4. Performance : « paper book depuis l'origine +27,0 % annualisé » contre +8,7 % pour le backtest : confirmer le calcul de l'annualisation.
5. ACMTP10 s'arrête au 11/12 quand les taux vont au 14/12 : retard attendu (publication NY Fed) mais à étiqueter dans le rapport.

## Question à l'équipe quant
Quel est l'IC de la famille carry restreinte aux seuls instruments de taux et de crédit (SHY, IEF, TLT, LQD, HYG, BWX), et la prime de portage de SHY sur AGG ajustée de la duration prédit-elle mieux les 4 semaines suivantes que le portage brut ?

## Limites des preuves
Mes recherches web n'ont rien donné de plus récent que le 11/12 en source primaire exploitable (aucune publication de moins de 72 h citable) ; les chiffres Fed et CPI sont de seconde main. Aucun prix cible de LQD n'est publié dans mes sources.

```yaml
proposals:
  - ticker: SHY
    direction: above
    threshold: 0.0025       # rendement total depuis la clôture du 14/12 ; portage environ 0,37 %/mois moins 1,9 x variation du 2 ans
    horizon: 2027-01-15
    probability: 0.58
    vehicle: SHY
    invalidation: "DGS2 > 5,05 % en clôture, ou Fed qui signale une hausse de 50 pb au FOMC du 27-28/01 (hors horizon) ou dans un discours avant"
    rationale: "Portage court, hausse de la Fed déjà intégrée (4,63 % à 12 mois), Goldman préfère le front end ; 21 % de rendements 20 jours négatifs depuis 2023 ; carry IC complet +0,062 (t 3,6), IC 52 s non significatif donc taille modeste"
  - ticker: LQD
    direction: below
    threshold: 0.0
    horizon: 2027-01-22
    probability: 0.46
    vehicle: LQD
    invalidation: "OAS IG < 0,90 en clôture (BAMLC0A0CM), ou DGS10 < 4,70 %"
    rationale: "OAS 0,99 en hausse de 10 pb sur un mois, offre IG record attendue (Deutsche Bank, 320 Md$ hyperscalers en 2027), vues prudentes de Marlborough, Morningstar IM et Amundi ; base 41 % de rendements 20 jours négatifs : edge faible, conviction faible"
views:
  - institution: Goldman Sachs Research
    date: 2026-12-09
    url: https://investinglive.com/central-banks/goldman-sachs-sees-a-shallow-fed-hiking-cycle-and-10-year-treasuries-easing-to-4-6-by-end-2027
    target: SHY
    stance: positive      # préfère le front end, 10 ans à 4,6 % fin 2027
  - institution: Marlborough (James Athey)
    date: 2026-12-11
    url: https://globalbankingandfinance.com/analysis-ai-debt-binge-starting-rattle-credit-markets
    target: LQD
    stance: negative      # stance négative sur le crédit corporate
  - institution: Amundi (Vincent Mortier)
    date: 2026-12-11
    url: https://globalbankingandfinance.com/analysis-ai-debt-binge-starting-rattle-credit-markets
    target: LQD
    stance: negative      # attend un élargissement des spreads des emprunteurs
```

## Sources
- Fed, conférence de presse Warsh, 2026-12-09 : https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20261209.pdf
- Reuters via Global Banking and Finance, 2026-12-11 : https://globalbankingandfinance.com/analysis-ai-debt-binge-starting-rattle-credit-markets
- Goldman Sachs via investinglive, 2026-12-09 : https://investinglive.com/central-banks/goldman-sachs-sees-a-shallow-fed-hiking-cycle-and-10-year-treasuries-easing-to-4-6-by-end-2027
- Yahoo Finance, 2026-12-10 : https://finance.yahoo.com/economy/policy/articles/instant-view-fed-unanimously-raises-191427709.html
- Yahoo Finance (CPI 3,7 %, secondaire) : https://finance.yahoo.com/economy/policy/articles/kevin-warsh-fed-defied-white-163619049.html
- Moody's, perspectives crédit 2027 : https://www.moodys.com/web/en/us/insights/credit-risk/outlooks/2027-global-credit-outlook-credit-will-weaken-as-higher-rates-and-energy-costs-offset-the-ai-tailwind.html
- ROIC, revue des prévisions 10 ans (2026-11-11, hors fenêtre de vues) : https://www.roic.ai/news/wall-street-sees-us-10-year-yield-falling-to-475-by-late-2027-but-upside-risks-dominate-11-11-2026
