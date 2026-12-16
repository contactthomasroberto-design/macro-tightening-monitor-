# PV — Réunion de desk « Stratégies alternatives » — 16/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement.*

- **Présent** : `multi-strategy-analyst`.
- **Absents** : `cta-trend-strategist`, `volatility-tail-strategist`. Leurs trois paris en cours (échéance 15/01) figurent dans le dossier (section « Paris en cours du desk ») et n'ont pas été rediscutés.
- **Entrée unique** : `dossier-strategies-alternatives.md`. Aucun tableau n'est recopié ici : les renvois pointent vers les sections du dossier.

## Points de données relevés en ouverture

- Qualité des données : le dossier ne signale rien, toutes les clôtures sont à jour.
- La section « Ce que pense le modèle » ne contient qu'une ligne, VNQ (immobilier coté). Elle sort du périmètre des stratégies alternatives. L'anomalie de périmètre est notée et la ligne n'est pas exploitée.
- QAI et RPAR, deux véhicules de mon périmètre, sont absents du scanner. Aucune maison et aucun signal du modèle ne portent sur MNA ou BTAL. Ce sont des absences : elles sont notées et n'ont pas été recherchées.
- Le dossier signale une alerte de consensus (séance du 15/12 : 10 paris défensifs sur 12). La synthèse y répond.

## Contre-thèse imposée n° 1 : scénario baissier (écrite par le membre)

Le stress n'est pas un pic : c'est le début d'un régime. L'OAS haut rendement a pris 57 pb en un mois (98e percentile) et l'écart haut rendement–IG est au plus haut de sa fenêtre (dossier, section 4 bis). Avec un taux réel 10 ans au 99e percentile, le financement à levier des acquéreurs se renchérit. Des opérations sont renégociées ou abandonnées, et les spreads de fusion s'écartent d'un coup. MNA (+2,5 % depuis janvier) peut rendre en quelques séances des mois de portage. BTAL ne protège pas (−0,7 % sur un mois). Il faut rester hors du portage et garder TAIL et VIXM.

## Contre-thèse imposée n° 2 : statu quo, « rien ne change » (écrite par le membre)

Rien ne change. Le VIX reste vers 25 (82e percentile) : ce n'est ni une crise ni une détente. L'OAS haut rendement se stabilise sous 4,20. Dans ce cas, MNA continue comme depuis un an, à quelques dixièmes par mois (−0,1 % sur le dernier mois), et le résultat ne se distingue pas du bruit sur 30 jours. BTAL reste plat, DBMF aussi (−1,1 %). Le statu quo ne récompense aucune stratégie de mon périmètre. Un pari « MNA positif » serait un pile ou face présenté comme une opinion, et la leçon du desk du 15/12 s'applique : un pari placé à 2 points de la naïve n'est pas une opinion.

## Position de `multi-strategy-analyst`

**Recherches web (2, aucune source de moins de 72 h).** La première recherche (performance des hedge funds et de l'arbitrage de fusion en décembre 2026) ne remonte que des notes de décembre 2025 (HFR, UBS), sans utilité. La seconde (positionnement des prime brokers cette semaine) ne remonte que des articles d'octobre et de novembre 2026, plus un chiffre « début décembre » sans date précise ni source primaire vérifiable. Aucune de ces sources n'entre dans le délai de 72 h. Je n'en cite donc aucun chiffre. Pour mémoire, voici les deux sources écartées : [HFRX, notes de décembre 2025](https://www.hfr.com/media/performance-notes/hfrx-indices-december-2025-performance-notes/) et [Hedgeweek, novembre 2026](https://hedgeweek.com/news/hedge-funds-cut-equity-risk-at-fastest-pace-in-a-decade-amid-ai-selloff). Comme pour mes collègues le 15/12, je pars des chiffres du dépôt.

**Lecture du régime par style.**
- *Managed futures* : le style se scinde. DBMF est à +14,8 % depuis janvier, quand le fonds CTA est à −8,0 % sur un mois et −7,1 % depuis janvier (dossier, scanner). Le risque de marché haché signalé par `cta-trend-strategist` le 15/12 se voit déjà dans cette dispersion entre réplicateur et gérant.
- *Anti-bêta* (BTAL, −0,7 % sur un mois) : le stress de crédit n'a pas été payé, parce que le leadership reste concentré sur quelques valeurs à fort bêta (le dossier, section « News du desk », signale Nvidia et Micron en tête alors que la majorité du marché recule). BTAL n'est donc pas la couverture qu'il paraît être.
- *Arbitrage de fusion* (MNA, −0,1 % sur un mois, +2,5 % depuis janvier) : le style traverse sans dommage un mois où l'OAS haut rendement a pris 57 pb et où le VIX 3 mois a gagné 5,21 pts. Avec un taux réel au 99e percentile, le portage d'un spread de fusion inclut un taux sans risque élevé.

**Thèse.** Sur 30 jours, MNA finit positif. C'est un pari de portage, implicitement vendeur de queue : il ne va pas du côté défensif où le desk a penché le 15/12. Le pari est perdu si le stress de crédit franchit le seuil que mes collègues ont déjà retenu (OAS haut rendement au-dessus de 4,20) ou si le VIX dépasse 30.

**Ce qui manque.** Les spreads des opérations en cours, le flux d'opérations et les frais et le suivi d'indice de MNA ne figurent pas dans le dossier. Ce sont des données absentes, et la conviction reste modérée en conséquence.

## Tour de critique (auto-critique face aux contre-thèses)

La contre-thèse baissière touche juste sur un point : MNA est un vendeur de put sur les ruptures d'opérations, et la corrélation monte précisément quand l'OAS haut rendement accélère. D'où une invalidation à trois déclencheurs (perte de plus de 1,5 % sur MNA depuis le 16/12, OAS haut rendement au-dessus de 4,20, VIX au-dessus de 30). La contre-thèse du statu quo est plus gênante : sans la naïve, je ne sais pas si 0,60 diffère de la fréquence historique d'un mois positif pour MNA. Si la naïve calculée par GitHub tombe au-dessus de 0,60, le pari se révélera neutre, voire contraire à ma thèse, et je l'acterai au post-mortem. Je ramène la probabilité de 0,62 à 0,60. Je ne propose rien sur BTAL : je n'ai pas de thèse chiffrée.

## Décisions de séance

- Une proposition (MNA) est transmise au comité dans la synthèse. Aucun pari, aucune décision, aucun paramètre ni aucune configuration n'a été modifié.
- Post-mortems à venir : aucune fiche ne concerne `multi-strategy-analyst`.
