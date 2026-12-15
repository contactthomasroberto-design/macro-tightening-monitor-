# Procès-verbal — Desk Quant et risque — 15/12/2026

*Réunion courte, tenue uniquement parce que le pari `2026-11-18-risk-manager-1` (AGG < 0 % au 18/12) arrive à échéance. Présents : `risk-manager` (responsable), `stress-testing-analyst`. Portefeuille modèle sur papier ; aucune recommandation, aucun pari, poids, décision ni paramètre modifié.*

**Rôles contraires imposés** : `stress-testing-analyst` défend le scénario baissier ; `risk-manager` rédige en plus la contre-thèse « statu quo ».

**Donnée suspecte, signalée d'entrée** : le scanner (docs/research/alerts/latest.md) affiche EWY −13,9 % (z −3,3) et EWT −11,0 % (z −2,5) le 15/12. Dans snapshot/live/data.parquet, le même jour : SOX +1,5 %, MU +4,5 %, TSM −0,45 %. SK Hynix et Samsung n'ont pas de cours au 15/12 dans le dépôt : dernier point le 14/12 (Hynix +2,2 %, Samsung −0,2 %). Les chiffres de −3,0 % (Hynix) et −2,2 % (Samsung) cités dans la convocation ne se retrouvent pas dans le dépôt. Dans tous les cas, un ETF pays qui perd 11 à 14 % pendant que ses principaux titres et le SOX tiennent ou montent ressemble à une **erreur de cotation** (ou à un problème d'ajustement de prix). Traité comme tel jusqu'à preuve du contraire.

---

## 1. Positions

### `risk-manager` — le pari AGG du 18/12 et le risque du livre (≈ 370 mots)

Le pari est perdu, sauf accident. AGG valait 95,19 $ le 18/11 et 96,36 $ le 15/12, soit **+1,23 %** (docs/dashboard/bets_live.csv). Depuis le 18/11, AGG n'est jamais passé sous son niveau de départ (rendement minimal 0,0 %, maximal +1,29 %). Pour gagner, il faudrait −1,23 % en trois séances (16, 17 et 18/12). Sur dix ans, AGG a fait −1,23 % ou pire en trois séances dans **1,3 %** des cas ; le pire repli sur trois séances de l'année écoulée est −1,41 % (calcul sur data.parquet, volatilité quotidienne 0,27 % sur un an, 0,32 % sur trois mois). Ma probabilité aujourd'hui : environ 2 %.

La moitié de la thèse s'est réalisée : la Fed a monté. La borne haute est passée de 4,00 % (18/11) à 4,25 % (DFEDTARU), le taux effectif de 3,89 % à 4,14 % le 10/12. La presse le confirme : hausse de 25 pb à l'unanimité le 09/12, avec des points de projection annonçant d'autres hausses en 2027, mais un 10 ans en baisse d'environ 5 pb après la réunion et une courbe aplatie (Truist, publié après le FOMC du 09/12/2026, https://www.truist.com/wealth/insights/economic-commentary/ec-6 ; investingLive, 09/12/2026, https://investinglive.com/news/investinglive-americas-fx-news-wrap-9-dec-fed-hikes-yields-fall-and-stocks-recover-late/). Dans le dépôt, le 10 ans passe de 5,07 % (18/11) à 4,88 % (11/12). Une Fed qui monte a fait baisser le haut de la courbe : c'est exactement ce que la thèse n'envisageait pas.

L'autre moitié de la thèse était fausse dès le départ. Corrélation hebdomadaire SPY-AGG sur 52 semaines au 18/11 : **−0,04** ; aujourd'hui −0,08. Sur trois mois, la corrélation quotidienne vaut −0,24 (mkt_corr.csv, 44e percentile sur dix ans) ; depuis le 18/11, −0,47. Je n'avais pas vérifié la prémisse dans les données.

Côté livre (docs/research/desk/risk-manager.md) : volatilité ex ante 8,0 % (contre 9,0 % pour le 60/40), VaR 95 % à une semaine 1,6 %, drawdown du carnet 3,8 %, overlay au niveau 0. La concentration est le vrai sujet : les semi-conducteurs pèsent 4,8 % net (9,7 % brut) mais **26,6 % du risque ex ante** (pf_risk_budget.csv) ; MU seul porte 17 % du risque, SK Hynix 7 %. Asie (Samsung, Hynix, TSM, EWT, EWY) : 6,0 % du livre en poids. Si les cotes EWY/EWT sont fausses, le carnet papier a enregistré une perte fictive d'environ 0,24 pt (0,80 % × −13,6 % + 1,17 % × −10,8 %).

### `stress-testing-analyst` — scénario baissier, rôle imposé (≈ 360 mots)

Je défends le scénario baissier, par obligation et avec les chiffres du dépôt.

Premier point : le crédit se tend vite. OAS haut rendement à 3,85 %, +62 pb en un mois, 98e percentile de son histoire disponible (depuis 2023, z +2,5) ; écart HY-IG à 2,84, 97e percentile. Le taux réel 10 ans à 2,79 % est au 99e percentile sur vingt ans, le taux hypothécaire 30 ans à 7,23 % aussi. VIX à 24,69 (81e percentile) avec une structure presque plate (VIX 3 mois 25,06) : le marché ne paie pas de prime pour attendre.

Deuxième point : le pire scénario du livre est justement le crédit. « Crise de crédit (2008 atténuée ; HY −20 %) » : livre **−13,7 %** dont +3,3 % de couverture, à 1,3 pt de la limite de −15 % (pf_forward_stress.csv). « Taux et actions ensemble (2022 rejoué) » : −11,8 %. Le livre fait mieux que le 60/40 dans ces deux cas, mais il fait pire dans 3 crises rejouées sur 8 (dévaluation du renminbi 2015, banques régionales 2023, débouclage du carry yen 2024).

Troisième point : les semi-conducteurs asiatiques. Le livre est long de MU, Samsung, Hynix, TSM, ASML, EWT et EWY, et court de NVDA (−2,4 %). Les semis représentent 26,6 % du risque pour 4,8 % de poids net. Krach IA/semis (SOX −45 %) : −6,7 % ; retournement mémoire (DRAM −50 %) : −3,9 %, **pire que le 60/40 (−2,6 %)**. Samsung est à −43 % de son plus haut, Hynix à −52 %, avec des volatilités de 68 % et 85 % (desk semis). Si le −13,9 % sur EWY n'était qu'en partie une erreur, la mémoire coréenne serait le canal de contagion le plus direct vers le livre.

Ma recherche web n'a trouvé aucun compte rendu daté du 15/12 sur le KOSPI ou le Taiex. Des baisses de 8 à 12 % en une séance sur Samsung et Hynix se sont déjà produites en 2026 (Korea Times, 23/06/2026, https://www.koreatimes.co.kr/economy/others/20260623/foreign-sell-off-in-chip-stocks-drags-kospi-down-10). Une baisse de cette taille n'est donc pas impossible ; elle reste invraisemblable avec SOX +1,5 % et MU +4,5 % le même jour. Mon pari Hynix (−15 % d'ici mi-février) est à +6,9 % depuis le 18/11, contre moi.

Confiance dans le scénario baissier à court terme : faible à moyenne. Ce qui me ferait changer d'avis : OAS HY de retour sous 3,60 et VIX sous 20.

**Question au quant** : le stress « retournement mémoire » tient-il compte de la corrélation entre MU et Hynix/Samsung en baisse, ou seulement de leurs bêtas moyens ?

### Contre-thèse « statu quo » — `risk-manager` (100 mots)

Rien ne change d'ici le 18/12 ni d'ici fin janvier. La Fed a monté le 09/12 sans casser le marché : le 10 ans a baissé, le MOVE recule (92, −6,6 pts sur un mois), les conditions financières restent accommodantes (NFCI −0,42, stress St. Louis −0,45). Le livre a une volatilité de 8 %, sous celle du 60/40, aucun stress ne dépasse la limite de −15 % et l'overlay reste au niveau 0. Le mouvement EWY/EWT est très probablement une erreur de cotation. La hausse du HY OAS part d'un niveau bas. Le scénario le plus probable reste une fin d'année calme, avec AGG stable.

---

## 2. Critique croisée (un tour)

**`stress-testing-analyst` sur `risk-manager`** (≈ 120 mots) : Le diagnostic du pari est honnête, mais la leçon doit aller plus loin. Une probabilité de 45 % contre une probabilité naïve de 41 % donnait un écart de 4 pts : ce n'était pas une opinion, c'était du bruit habillé en thèse. Ta contre-thèse statu quo s'appuie sur la NFCI au 04/12, vieille de onze jours, pendant que l'OAS HY a pris 22 pb en une semaine : elle sous-estime le crédit. Enfin, tu chiffres la perte fictive EWY/EWT à 0,24 pt sans vérifier si l'erreur vient de la source (Yahoo) ou d'un ajustement de dividende de fin d'année. Il faut le demander au quant, pas le supposer.

**`risk-manager` sur `stress-testing-analyst`** (≈ 130 mots) : Le scénario baissier est bien construit, mais il ajoute une neuvième voix pessimiste à une séance déjà en alerte de consensus (9 paris sur 9 côté risque, consensus_check.csv). Le crédit à 98 % de percentile repose sur une fenêtre ICE de seulement trois ans ; sur vingt ans, le spread Baa-Treasury est au 8e percentile et le spread GZ au 12e. Le crédit est donc cher, pas en crise. Le stress « crédit » à −13,7 % suppose un HY −20 % qui n'a pas de déclencheur daté. Et tu cites un article coréen de juin pour donner du poids à une séance du 15/12 que rien ne confirme : c'est plausible, pas une preuve. Accord sur un point : le risque semis est mal dimensionné par rapport à son poids.

---

## 3. Fiche à échéance

Complétée par `risk-manager` : docs/research/postmortems/upcoming/2026-11-18-risk-manager-1.md.

## 4. Sources web (une recherche par membre)

- Truist, « Fed hikes and see more in 2027; plus 6 takeaways », publié après le FOMC du 09/12/2026 (date exacte non vérifiée) : https://www.truist.com/wealth/insights/economic-commentary/ec-6
- investingLive, « Americas FX news wrap 9 Dec: Fed hikes, yields fall and stocks recover late », 09/12/2026 : https://investinglive.com/news/investinglive-americas-fx-news-wrap-9-dec-fed-hikes-yields-fall-and-stocks-recover-late/
- Korea Times, « Foreign sell-off in chip stocks drags KOSPI down 10 % », 23/06/2026 : https://www.koreatimes.co.kr/economy/others/20260623/foreign-sell-off-in-chip-stocks-drags-kospi-down-10 ; aucun article trouvé sur la séance coréenne ou taïwanaise du 15/12 (preuve faible).
