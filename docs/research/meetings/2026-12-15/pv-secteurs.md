# Procès-verbal — Desk Secteurs — 15/12/2026

*Portefeuille modèle sur papier de T. Capital, aucune recommandation. Présents : `financials-analyst` (responsable), `metals-analyst` (rôle imposé : scénario baissier), `semis-tech-analyst` (rôle imposé : statu quo ; présent pour la poche semi-conducteurs). Lectures : dossier-secteurs, notes calculées du desk, mémoires, alerts/latest.md, why.csv, house_views.yaml, bets_live.csv, consensus_check.csv.*

## Point préalable : donnée suspecte EWY / EWT

Le scanner affiche EWY −13,9 % (z −3,3) et EWT −11,0 % (z −2,5) le 15/12. Contrôles dans `snapshot/live/data.parquet` :
- TSM (ADR) 323,20 → 321,75 $ (−0,4 %) le même jour, alors que TSMC est la première ligne d'EWT ; SOXX +1,4 %, MU +4,5 % ;
- USD/KRW 1 341 (+7 sur un mois), sans choc de change ;
- SK Hynix et Samsung : dernière cote du parquet au 14/12 (1 191 000 et 175 500 KRW, +2,2 % et −0,2 % sur le 11/12) ; le brief signale −3,0 % et −2,2 % le 15/12, séance de Séoul absente du parquet. Dans les deux versions, rien ne ressemble à −11/−14 %.
- Recherche web : aucune couverture du 15/12 trouvée (Korea Times, dernier article pertinent du 28/10).

**Décision du desk** : probable erreur de cotation (ou de dividende/ajustement) ; on ne la traite pas comme réelle, aucun pari ni argument ne s'appuie dessus. Question au quant : vérifier la source des clôtures EWY/EWT du 15/12 avant le recalcul des poids.

## Positions

### financials-analyst (responsable) — ~330 mots

Le secteur financier américain a perdu 9,6 % en un mois (XLF 53,02 $, z −2,7, −10 % du plus haut), KRE −16,5 % et REM −6,0 % le jour même (z −3,4). Le modèle reste **positif** sur XLF (macro +0,3, value +0,2, accord 75 %, poids 0 %), mais la famille value a un IC complet négatif (−0,019, t −2,4) et macro un IC 13 semaines de −0,115 : je ne m'appuie pas sur ce signal.

Ce qui pèse : la pente 3 mois-10 ans tombe à 0,47 (−0,31 sur un mois, z −1,6), donc moins de marge d'intérêt ; la prime de risque obligataire (excess bond premium) monte de +0,19 (z +1,6) ; taux hypothécaire 30 ans 7,23 % (percentile 5 ans 94 %). La Fed est à 4,25 % de borne haute (DFEDTARU) après la hausse du 9/12. Ce qui rassure : OAS HY 3,85 % au 14/12 et IG 1,01 %, loin de mes invalidations (4,50 % et 0,90 %) ; NFCI −0,42, stress de St Louis −0,45 : pas de crise de financement mesurée.

Web (2 recherches) : le règlement final de capital (Fed, FDIC, OCC, [communiqué Fed du 10/12/2026](https://federalreserve.gov/newsevents/pressreleases/bcreg20261210a.htm), plus de 72 h, contexte seulement) baisse les exigences mais n'entre en vigueur que le **1/1/2028** : l'allègement que j'invoquais pour XLF ne joue pas à 5 semaines. KRE a enchaîné 7 baisses jusqu'au 8/12 ([24/7 Wall St, 09/12](https://247wallst.com/investing/2026/12/09/regional-bank-stocks-just-fell-7-days-in-a-row-heading-into-the-fed-decision/), plus de 72 h). Aucune source de moins de 72 h trouvée : preuve web mince.

Position : je garde mes deux paris (pas de modification). Mais mon pari XLF > +2 % à 0,42 contre une naïve de 0,49 est déjà un pari baissier déguisé en « rebond ». Je propose d'expliciter la queue basse : XLF sous −3 % au 22/01, fréquence historique 0,20 sur 10 ans, ma probabilité 0,27. Ce qui me ferait changer d'avis : OAS HY sous 3,50 %, pente qui se repentifie au-dessus de 0,8, XLF au-dessus de 55,50 $.

### metals-analyst (rôle imposé : scénario baissier) — ~320 mots

Je défends la baisse, quelle que soit ma conviction (j'ai moi-même CPER > 0 à 0,55).

Cuivre : CPER 31,48 $, −13,8 % en un mois, −24 % du plus haut, beta au S&P 0,74. Les gérants spéculatifs COMEX restent **acheteurs nets** (+23 426 contrats, 8,1 % de l'intérêt ouvert, percentile 36 au 08/12) : il reste des positions à liquider, contrairement à l'argent (percentile 3). Dollar large 125 (z +1,8), DXY 105,87 (+2,4 % sur un mois) : vent contraire. Côté Chine, les importations de minerai de novembre baissent de 11,1 % sur un an et de 4,4 % sur onze mois ([JM Financial, via recherche, date de publication non vérifiée](https://www.jmfinancialservices.in/market-news-and-insights/1753692)) ; Mysteel décrit des commandes finales limitées en décembre. Le LME fixait le cash à 12 195 $/t le 9/12 ([MELT Value](https://meltvalue.com/lme-prices), plus de 72 h). Le soutien du modèle sur CPER (+0,6 pt/an) vient surtout de value (+0,5), famille dont l'IC complet est négatif. Si SPY casse, mon invalidation CPER 29,5 $ (−6,3 %) est à portée.

Or : GLD 338,81 $, −32 % du plus haut, taux réel 10 ans 2,79 % (percentile 5 ans 98 %), le modèle est **négatif** (trend −0,6, value −0,5) contre des maisons positives (+0,5 : Morgan Stanley +1, GS +0,5). La position spéculative reste longue (28 % de l'intérêt ouvert) malgré un percentile 18. Scénario baissier : un 10 ans réel au-dessus de 3,00 % invaliderait ma stabilisation.

Honnêteté sur la preuve : aucune source de moins de 72 h trouvée sur le cuivre ; tout est daté du 9/12 ou antérieur. Ce qui ferait tomber le scénario : dollar large qui recule sous 122, position CFTC cuivre ramenée sous le percentile 10 (capitulation faite), données chinoises de décembre en hausse.

### semis-tech-analyst (rôle imposé : statu quo) — ~300 mots

Je défends « rien ne change » pour la poche.

1. **La baisse asiatique n'est pas prouvée** : TSM ADR −0,4 %, SOXX +1,4 %, MU +4,5 % le 15/12, won stable à 1 341. Le parquet arrête Hynix et Samsung au 14/12 ; même avec −3,0 % et −2,2 % (chiffres du brief), on est très loin de −13,9 % sur EWY. Réagir à une cotation douteuse serait l'erreur.
2. **Le modèle ne bouge pas** : HYNIX, SAMSUNG et MU **positifs avec 100 % d'accord** des familles ; poids 1,6 %, 1,7 % et 2,8 %, proches des planchers de 1,5 % pour les deux coréens. La famille micro a l'IC 52 semaines le plus solide du bulletin (0,163, t 2,2) dans la poche semis.
3. **Les maisons** : vendeurs mémoire (+1 sur HYNIX, SAMSUNG, MU, 13/11) et Goldman « selloff overdone » (10/11). Contre : le consensus publié sur 30 jours est −1,0 sur MU et −0,6 sur Hynix (rapport du jour) — désaccord connu, pas nouveau.
4. **Catalyseur daté** : résultats de Micron le **17/12** ; guidance de la société 61,5 Md$ ±1,5 contre un consensus de 56,6 Md$ ([Earnings Whispers / annonce Micron du 19/11](https://www.earningswhispers.com/article/MU/2611191719), plus de 72 h). Le titre a pris +16,2 % en 5 séances : une partie est déjà dans le prix.

Ce que je ne défends pas : mon pari NVDA (au-dessus du cours du 17/11 fin décembre, p 0,55) est à −19 % ; il sera très probablement perdu. Pas de nouvelle proposition : sur MU au 22/01, la fréquence historique est 0,58 et je ne m'éloigne pas de plus de 2 points. Changerait mon avis : une cotation EWY/EWT confirmée par une source primaire, ou une guidance Micron sous 60 Md$.

## Critique croisée (un tour)

**financials → metals (~90 mots)** : ton scénario baissier cuivre est cohérent mais il contredit ton propre pari (CPER > 0 à 0,55, déjà sous la naïve de 0,57). Tu ne peux pas défendre la baisse ici et garder une neutralité là sans le dire. Et l'argument CFTC « encore long » vaut peu : au percentile 36, la position est déjà dans le tiers bas de la fenêtre de 3 ans.

**metals → financials (~110 mots)** : ta proposition XLF sous −3 % rejoint une séance où 9 paris sur 9 sont déjà pessimistes. Tes indicateurs de stress (NFCI, OAS HY 3,85 %) disent l'inverse de ta thèse, et un z −2,7 sur un mois précède souvent un rebond. Ta pente 3 mois-10 ans à 0,47 reste au percentile 69 sur 5 ans : pas exceptionnelle. Montre que l'écart de 7 points n'est pas le biais du jour.

**semis-tech → financials (~70 mots)** : d'accord pour écarter EWY/EWT. Mais ton allègement de capital était l'argument central de ton pari XLF ; s'il ne joue qu'en 2028, ton pari « rebond » n'a plus de catalyseur. Dis-le dans ta mémoire.

**financials → semis-tech (~60 mots)** : la hausse de 16 % de MU avant les résultats rend l'asymétrie défavorable au statu quo ; ton rôle t'empêche de le dire, je le note.

## Décisions de séance

- EWY/EWT du 15/12 : traités comme probable erreur ; question au quant.
- Une proposition retenue (XLF, queue basse) ; MU et CPER examinés et écartés (écart à l'histoire inférieur à 5 points).
- Aucun pari, décision ou paramètre modifié.
