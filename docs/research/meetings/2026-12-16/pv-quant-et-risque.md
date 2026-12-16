# Procès-verbal — Desk Quant et risque — 16/12/2026

*Présent : `risk-manager` (seul). Réunion convoquée pour l'échéance du pari `2026-11-18-risk-manager-1` (AGG < 0 % au 18/12). Portefeuille modèle sur papier, aucune recommandation d'investissement. Entrée unique : dossier-quant-et-risque.md (les tableaux cités sont dans le dossier, sections « Ce que pense le modèle », « Maisons publiées » et « Extraits du bulletin macro » ; ils ne sont pas recopiés ici). Aucun pari, poids, décision ni paramètre n'est modifié.*

## 1. Qualité des données

Le dossier ne signale rien : toutes les clôtures du desk sont à jour. Le dossier ne dit pas si la cotation suspecte EWY/EWT du 15/12 a été corrigée, ni si le retard d'un jour de Hynix et Samsung persiste ; ces deux points restent notés comme non vérifiés, sans recherche supplémentaire. La part de risque de la poche semis n'est pas dans le dossier : la thèse correspondante n'est pas mise à jour ce soir.

## 2. Contre-thèses imposées (rédigées par `risk-manager`)

**Scénario baissier.** Le 10 ans remonte, le dollar aussi, et l'or touche un plus bas de deux semaines sur la crainte d'une nouvelle hausse de la Fed (Reuters, News du desk du dossier). L'OAS HY gagne encore 6 pb à 3,91, soit +57 pb en un mois et le 98e percentile sur trois ans ; le VIX 3 mois (25,83 le 15/12) dépasse le VIX spot. Si la corrélation actions-obligations redevient positive, AGG, première ligne du livre, cesse de diversifier : SPY, HYG et AGG baissent ensemble, et la poche semis amplifie la perte.

**Statu quo (« rien ne change »).** La Fed a monté le 09/12 sans désordre : conditions financières de Chicago à −0,43 (57e percentile sur vingt ans), stress de St. Louis à −0,22, MOVE en baisse de 13 points sur un mois à 87,96. Le crédit s'élargit mais reste bon marché sur vingt ans : Baa-Treasury à 1,62 (10e percentile), spread GZ au 12e percentile ; le 98e percentile de l'OAS HY ne porte que sur trois ans d'histoire. AGG reste positif depuis le 18/11 et encaisse son portage. Les seuils d'abandon (OAS HY 4,20, VIX 30) ne sont pas atteints.

## 3. Position de `risk-manager`

**Le pari à échéance est perdu sauf accident.** Selon la fiche, AGG est à +1,07 % depuis le 18/11, contre +1,23 % la veille. La remontée des taux du jour va dans le sens du pari, mais pas assez : AGG devrait encore perdre plus de 1,07 % en trois séances au plus. Ma probabilité reste d'environ 2 %, comme hier. Le pari reste enregistré tel quel, et la fiche est complétée.

**Taux longs : la donnée du jour ne contredit pas la leçon d'hier.** Sur le web, le 10 ans était autour de 4,87 % le 14/12 (goldsilver.com, 14/12/2026, source secondaire : https://goldsilver.com/industry-news/goldsilver-news/treasury-yield-curve-flattens-gold-december-2026/), toujours sous les 5,07 % du 18/11. Une première recherche n'a rien rendu de daté de moins de 72 h, et je ne cite donc aucun niveau du 16/12. Kalshi a un marché sur le 10 ans au 18/12, mais je n'en ai pas lu le prix et je n'en tire aucun chiffre. Malgré la hausse du 09/12, la courbe reste plate (10 ans − 2 ans à 0,17, 19e percentile) et le 10 ans n'a pas remonté à son niveau du 18/11.

**Risques du livre.** Le crédit est le canal à surveiller : +6 pb sur la séance et +31 pb sur une semaine. Mes deux seuils de statu quo tiennent, puisque l'OAS HY est à 3,91 contre une limite de 4,20 et le VIX à 24,96 contre 30. Aucun nouveau stress n'est dans le dossier.

**Consensus.** Le dossier est en alerte : 10 paris défensifs sur 12 à la dernière séance. Mes trois paris ouverts sont du côté du risque. Je n'ajoute donc aucun pari de crise ce soir.

**Proposition.** AGG au-dessus de +0,5 % au 22/01/2027. C'est un pari de portage et de statu quo, qui va contre la sous-pondération d'AGG par le modèle (−10,9 pts contre le 60/40) et sur lequel les maisons sont partagées. Invalidation : 10 ans au-dessus de 5,07 % en clôture. Il gagne dans le scénario statu quo et perd dans le scénario baissier si celui-ci passe par les taux longs.

## 4. Tour de critique (auto-critique face aux contre-thèses)

Face au scénario baissier, je propose d'acheter de la duration au moment où Reuters rapporte que la crainte d'une nouvelle hausse revient. J'ai retenu la leçon (parier sur les taux longs, pas sur la Fed), mais le dossier ne donne ni OIS ni pricing de la prochaine réunion : je ne sais pas ce que le marché intègre déjà. Face au statu quo, je tiens en même temps SPY −3 % et HYG −2 %. Ces paris ne sont cohérents avec un AGG positif que si la corrélation actions-obligations reste négative, ce que le dossier ne mesure pas. Une probabilité de 0,55 est peut-être proche de la naïve : l'opinion serait alors faible, et c'est au CIO d'en juger.

## 5. Suite

Synthèse : synthese-quant-et-risque.md. Fiche complétée : docs/research/postmortems/upcoming/2026-11-18-risk-manager-1.md. Mémoire mise à jour : docs/research/memory/risk-manager.md.
