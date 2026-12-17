# PV — Réunion de desk « Taux, crédit et changes » — 17/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*
*Présent : `rates-credit-analyst` (seul). Absents : `high-yield-credit-analyst`, `em-debt-analyst`, `fx-strategist`.*
*Entrée : `dossier-taux-credit-et-changes.md` du jour. Les tableaux ne sont pas recopiés : voir le dossier (modèle, scanner, bulletin sections 2, 3, 4 et 4 bis).*

## 0. Contrôle préalable : VTIP (z −6,6), BNDX (z −6,3), EDV (z −2,5)

- **Section qualité des données du dossier** : « Rien à signaler : toutes les clôtures du desk sont à jour. » Elle ne dit rien d'un détachement de coupon ou de dividende ni d'une clôture suspecte. VTIP et BNDX ne figurent même pas dans le scanner du desk. **Le dossier ne tranche pas.**
- **Point précis vérifié dans `docs/research/alerts/latest.md`** (fichier source des z) : les z portent sur des variations de prix d'ETF (VTIP −1,5 %, BNDX −2,2 %, EDV −2,9 % sur la journée). La partie « Séries macro et marchés » du même fichier indique « Aucun mouvement inhabituel ».
- **Mise en regard** : le taux réel 10 ans varie de −1 pb (au 15/12) et le 10 ans AAA zone euro de −1 pb (au 16/12). Ces taux ne sont pas datés du même jour que les prix des ETF, donc la comparaison ne prouve rien. EDV (−2,9 %) recule davantage que TLT (−1,2 %), dans le même sens que la news Bloomberg « Treasuries Extend Slide ».
- **Web (2 recherches)** : le calendrier Vanguard 2026 ([DIVDAT_2026](https://investor.vanguard.com/content/dam/retail/us/en/pdfs/taxes/DIVDAT_2026.pdf), document non daté à moins de 72 h) liste des dates ex-dividende en décembre, mais sans les rattacher à un fonds. Un calendrier tiers ([dividendvision, mis à jour en novembre](https://www.dividendvision.com/dividends/bndx-dividend-calendar)) donne pour BNDX un ex-dividende au 01/12, ce qui va plutôt contre l'hypothèse du détachement. Aucune des deux sources ne règle la question.
- **Verdict : NON VÉRIFIÉ.** Pour VTIP et BNDX, l'artefact (distribution de fin d'année ou clôture erronée) reste l'hypothèse la plus plausible : les séries de taux ne montrent aucun choc, alors que ces prix auraient dû en subir un. Pour EDV, le mouvement est en partie réel (glissade des Treasuries). **Aucune thèse n'est construite sur ces trois mouvements.**

## 1. Contre-thèses imposées (écrites par le membre)

### Scénario baissier

Les Treasuries prolongent leur glissade parce que le rebond des actions draine la demande refuge (Bloomberg, 24 h). La borne haute de la Fed est à 4,25 après +25 pb en un mois, et le 2 ans à 4,67 (15/12) intègre encore des hausses. Le 30 ans est à 5,24 et le taux hypothécaire à 7,15 (percentile 98). L'OAS HY est à 3,89 (+46 pb sur un mois) et HY − IG à 2,86 (16/12), soit 14 pb sous mon seuil d'invalidation de 3,00. Le stress St. Louis remonte de +0,47 pt sur un mois (−0,22 au 11/12). Dans ce scénario, mes trois paris perdent ensemble : ils reposent sur un seul facteur.

### Statu quo

Rien ne bouge d'ici le 15/01. Le Baa − 10 ans est à 1,65 (15/12, percentile 11 sur 20 ans). Le spread GZ est à 1,08 (01/11, mensuel, percentile 12). Le NFCI est à −0,43 (11/12, hebdomadaire). Les mesures larges ne valident donc pas l'élargissement local des OAS, qui ne remontent qu'à 2023. Le MOVE est à 86,62 (percentile 59) et le VIX perd 5,40 pts sur la semaine. La BCE maintient son taux à 2,50 (17/12) et la BoE surprend par un statu quo. La pente 10 − 2 ans reste plate, à 0,19. Le livre est déjà sous-pondéré en AGG (−11,4 pts). Un pari de plus doublerait le même risque sans rien apprendre de nouveau.

## 2. Position

**Thèse : rien de neuf à proposer. Je maintiens les trois paris ouverts et je surveille les seuils d'invalidation.**

1. **Front de courbe.** Le 2 ans est à 4,67 (15/12), en baisse de 21 pb sur un mois alors que la Fed a monté de 25 pb. Le marché garde un écart d'environ 42 pb au-dessus de la borne haute. Mon pari SHY (> +0,25 % au 15/01) va dans le bon sens. Il reste 38 pb avant l'invalidation, fixée à DGS2 > 5,05 %.
2. **Long de courbe.** Le 10 ans est noté à 4,84 au 15/12 dans le dossier. Le web le situe à 4,852 % après un plus haut de 4,899 % en séance ([Journal Arta, 15/12/2026](https://journalarta.com/en/2026/12/15/us-10-year-treasury-yield-mortgage-rates-outlook/)). La prime de terme (0,54, percentile 59) n'est pas extrême. Le taux réel (2,77, percentile 99) soutient le portage court plus que la duration.
3. **Crédit.** L'OAS HY à 3,89 se situe au percentile 98, mais sur 3 ans seulement. Croisé avec le Baa − 10 ans au percentile 11 sur 20 ans (leçon du 15/12), ce n'est pas un spread extrême. Le vrai signal, c'est HY − IG : 2,86 au 16/12 (3,89 − 1,03), au plus haut de sa courte histoire, à 14 pb de mon invalidation.
4. **Maisons.** Goldman Sachs (16/11 : HYG −1, LQD −0,5, IEF +0,5) et BlackRock (09/11 : SHY +1, TLT −0,5) vont dans le sens du livre. Morgan Stanley (16/11) est neutre sur AGG, IEF et LQD.
5. **Modèle.** AGG à −11,4 pts et SHY à +6,1 pts par rapport au 60/40 : le livre exprime déjà le front court contre la duration.
6. **Recouvrement.** Le pari « OAS HY < 4,20 » (p=0,60 contre une naïve de 0,86) dit en réalité plus de risque d'élargissement que l'histoire, comme le pari « LQD négatif » et la thèse long LQD / short HYG. Un quatrième pari sur ce même facteur serait de la concentration, pas une idée.

Les mouvements VTIP, BNDX et EDV ne sont pas vérifiés et n'entrent pas dans l'argument.

## 3. Critique (un tour)

Avocat du diable : « rien de neuf » peut être un statu quo confortable. La borne haute de la Fed a pris +25 pb en un mois et le SOFR +27 pb en une semaine. Si VTIP et BNDX traduisent un vrai choc de taux réels plutôt qu'un artefact, le pari SHY est le premier exposé. Autre point : l'étiquette « statu quo » du pari HY du 16/12 contredit sa probabilité, qui est sous la naïve et donc baissière sur le crédit. Réponse : les deux remarques sont exactes. Je ne modifie aucun pari (hors mandat). La contradiction est consignée en mémoire. Les clôtures VTIP et BNDX sont à revoir à la prochaine séance avant toute lecture en taux réels.
