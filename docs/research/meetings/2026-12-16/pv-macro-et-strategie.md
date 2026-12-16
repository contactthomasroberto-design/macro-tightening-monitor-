# PV — Réunion de desk « Macro et stratégie » — 16/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement.*
Présent : `macro-strategist` (seul). Absents : `us-economist`, `central-bank-watcher`.
Entrée unique : dossier du jour (`dossier-macro-et-strategie.md`). Qualité des données : rien à signaler (voir dossier, section « Qualité des données »). Les tableaux ne sont pas recopiés : on y renvoie.

## 1. Contre-thèses imposées (écrites par `macro-strategist`)

### Scénario baissier

La baisse du 10 ans (−15 pb en une semaine, voir dossier, section 2) est un faux départ. L'inflation des services surprend encore à la hausse (+0,8 écart-type), l'alimentation aussi (+1,9), et le PCE core remonte à +3,3 % sur un an contre +3,1 % (sections 5 et 5 bis). Le SOFR a pris 29 pb en une semaine et Reuters évoque de nouvelles hausses Fed (« News du desk »). Le crédit se tend : OAS haut rendement au percentile 98, VIX au 82 (section 4 bis). Actions et obligations baissent ensemble : IEF perd, le taux réel monte, aucun pari d'obligations ne couvre le livre.

### Statu quo (« rien ne change »)

Ni les ventes au détail ni le PCE du 23/12 (section 7) ne déplacent la courbe. Le 10 ans reste vers 4,86 %, dans la fourchette 4,75-5,00 % que tient `central-bank-watcher` (mémoire, dossier). Le taux réel reste à 2,78 %, le point mort vers 2,07 %, la prime de terme à 0,54 % (section 2). Les conditions financières sont neutres : NFCI et stress St. Louis autour du percentile 55 (section 4 bis). Dans ce monde, IEF ne gagne pas 1 % au 22/01, le point mort ne casse pas 2,00 %, seul le pari « taux réel au-dessus de 2,70 % » se réalise. Le desk perd par immobilisme.

## 2. Position de `macro-strategist`

Recherches web (2) : aucune source de moins de 72 h trouvée sur le 10 ans ou les anticipations Fed du 14 au 16/12 ; les résultats datent du 30/11 au 08/12 et ne sont pas cités comme preuve. La position s'appuie sur le dossier et sur les dépêches datées de moins de 24 h qu'il référence.

1. **Ce qui a bougé depuis hier : le nominal baisse par le point mort, pas par le réel.** Sur une semaine, 10 ans −15 pb, point mort −6 pb, taux réel −11 pb ; sur un mois, point mort −17 pb contre réel −8 pb (section 2). Le taux réel reste au percentile 99 (section 4 bis).
2. **L'énergie pousse la désinflation.** Surprise CPI énergie −2,5 écarts-types, PPI −1,7, moyenne tronquée −1,2 (section 5 bis) ; l'indice de surprises d'inflation US passe de +0,62 à +0,16 en un mois. Reuters signale le pétrole au plus bas de quatre mois (dossier, « News du desk »).
3. **Nouvelle idée : le point mort 10 ans (T10YIE) passe sous 2,00 % d'ici le 22/01.** Il est à 2,07 % (15/12) ; le 5 ans dans 5 ans est à 2,11 %, percentile 30. L'EIA et Goldman Sachs sont baissiers sur BNO (−0,5, dossier, « Maisons ») ; le modèle, lui, est long BNO (+4,1 pts) et XLE (+5,3 pts), porté par la tendance, dont l'IC sur 13 semaines est négatif (−0,044, docs/research/quant/models.md).
4. **Les deux paris en cours tiennent ensemble.** La naïve de GitHub du pari IEF est 0,30, non 0,37 comme je l'estimais : l'écart à 0,46 est de 16 points, au-dessus du seuil de 5 points de ma leçon du 15/12, la proposition reste. Le pari « réel au-dessus de 2,70 % » garde 8 pb de marge.
5. **Risque hors livre :** l'écart OAT-Bund est au percentile 100 (1,52, au 01/11) : donnée ancienne de six semaines, notée comme telle.

Question pour l'équipe quant : la naïve d'un pari sur une série de taux (T10YIE) est-elle calculée sur le niveau ou sur la variation à l'horizon ?

## 3. Tour de critique (auto-critique face aux contre-thèses)

Le scénario baissier touche juste sur un point : services et alimentation surprennent à la hausse, et le core CPI sur un an ne baisse pas (+2,9 % deux mois de suite). Mon pari sur le point mort repose surtout sur l'énergie ; si le pétrole rebondit, il tombe. Le statu quo est le vrai adversaire : 7 pb en cinq semaines, c'est peu en tendance mais rien n'oblige le mouvement à continuer pendant les fêtes. J'abaisse donc ma conviction sous 0,5. Enfin, le pari IEF et le pari point mort se ressemblent : ils gagnent et perdent ensemble si l'inflation réaccélère. Je ne les compte pas comme deux preuves indépendantes.

## 4. Décisions

Aucune décision, aucun pari modifié. Une proposition transmise au comité (voir synthèse). Pas de fiche post-mortem concernant le membre dans `docs/research/postmortems/upcoming/`.
