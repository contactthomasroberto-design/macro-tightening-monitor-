# PV — Macro et stratégie — 18/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Membres : `macro-strategist` (le plus ancien, rédige la synthèse), `us-economist` (défend le scénario baissier), `central-bank-watcher` (défend le statu quo). Entrée unique : dossier du jour (docs/research/meetings/2026-12-18/dossier-macro-et-strategie.md). Catalyseur : décision de la BoJ du 18/12. Les tableaux restent dans le dossier : le PV y renvoie par section. Aucun autre fichier ouvert, sauf deux vérifications ponctuelles : config/series.yaml (la série JGB 10 ans existe bien sous l'identifiant `JP_10Y`, source ministère des Finances) et archive/decisions.csv (aucun pari ni décision ouverts sur les JGB).*

## 0. Avant de commencer

- **Donnée suspecte.** BIL à +0,0 % le 18/12, à plus de 3 écarts-types (dossier, « Qualité des données ») : cote à recouper, non utilisée par aucun membre, non recherchée.
- **Données anciennes.** GDPNow et sentiment Michigan de la section 5 portent la période 10/2026 ; le CPI japonais de la section 5 date de 09/2026 (série BIS publiée avec environ deux mois de retard). Aucun n'est traité comme une lecture courante.
- **Artefact connu.** Le calendrier de la section 7 affiche un communiqué du FOMC chaque jour : ce n'est pas une réunion.
- **Consensus.** Pas d'alerte sur la séance du 17/12 (dossier, « Contrôle de consensus ») : pas de ligne de biais commun à écrire.
- **Fiches postmortems/upcoming.** Aucune au nom des trois membres (la seule fiche du dossier est celle de `risk-manager`) : rien à compléter.

## 1. Positions

### `macro-strategist` (≈ 330 mots)

**Recherches web.** Deux recherches (décision BoJ du 18/12 ; taux US et JGB du jour). Aucune source de moins de 72 h : les résultats portent sur la hausse BoJ de décembre 2025 ou celle de septembre 2026, avec des niveaux qui ne se recoupent pas. Non cités. Je m'en tiens au dossier, comme le veut ma leçon du 16/12.

**Le fait.** Trois titres de la revue de presse du dossier (Yahoo Finance, PrimeXBT, Bloomberg) disent que la BoJ a relevé son taux, à 1,50 % selon PrimeXBT. La série du call rate s'arrête au 16/12, à 1,23 % (section 2) : elle ne montre pas encore la hausse.

**Ce qui compte, c'est la suite.** Le 2 ans JGB, à 1,86 % le 17/12 (section 2), se tient au-dessus du nouveau taux directeur : d'autres hausses sont intégrées. Bloomberg titre sur un chemin « plus difficile » pour la BoJ face à une Fed restrictive et un yen faible. Le 10 ans JGB a pris 9 pb le 17/12 mais en a perdu 22 sur un mois. Le marché a donc acheté la hausse d'aujourd'hui, pas le cycle qui suit.

**Mon idée.** Le 10 ans JGB remonte d'ici le 22/01 : sortie progressive d'un taux réel japonais très négatif (CPI à +2,1 % sur un an, ancien), yen faible et Fed qui ne recule pas. Côté US, je garde ma thèse : le nominal baisse par le point mort. Michigan final en hausse avec des anticipations d'inflation en baisse (Kitco, revue de presse) va dans ce sens, même si le point mort a pris 4 pb le 17/12 (section 2). Les deux idées se rejoignent : l'écart de 10 ans entre États-Unis et Japon, au milieu de sa fenêtre (section 4 bis), se resserre. Mais je ne ferai pas de pari relatif. Je proposerais seulement la jambe japonaise.

**Mon biais.** L'histoire de 10 ans du 10 ans JGB est dominée par le contrôle de la courbe. Une hausse de 20 pb en cinq semaines y paraît rare, alors qu'elle ne l'est plus depuis la normalisation. Mon écart à la naïve sera donc en partie mécanique : je le dirai.

**Confiance.** Moyenne-faible. Ce qui me ferait changer d'avis : une conférence de presse qui écarte une hausse au premier trimestre, ou un 10 ans JGB sous 2,55 %.

### `us-economist` — scénario baissier (≈ 300 mots)

**Recherches web.** Deux recherches (sentiment Michigan final de décembre ; taux US et BoJ du 18/12). Aucune source de moins de 72 h : les résultats renvoient aux publications de décembre 2025 ou à septembre 2026. Non cités.

**La thèse.** Le scénario baissier n'est pas une récession US, c'est un resserrement mondial synchronisé. En une semaine, la BoE est passée à 4,00 % le 17/12 (section 5 ter) et la BoJ a monté le 18/12 (revue de presse). Reuters parle de « signaux restrictifs de la Fed » et d'un dollar fort qui fait baisser l'or. Dans le même temps, l'activité US surprend à la baisse (panier à −0,25, section 5 bis) et le Weekly Economic Index recule (section 5). La revue de presse montre aussi des contrats à terme US en baisse après les prévisions de Micron, qui cite la Chine et les contrôles à l'export. Le CLI chinois de l'OCDE est le plus faible du tableau (section 5 quater).

**Le canal pour le livre.** Quand la BoJ normalise, les JGB offrent un rendement local plus attractif, ce qui peut pousser des investisseurs japonais à rapatrier leurs capitaux. Ce risque pèse sur la prime de terme mondiale : un 10 ans JGB qui monte est un obstacle pour le pari IEF du desk. Actions et obligations baisseraient ensemble, ce qui est ma thèse stagflation du 15/12.

**Ce qui va contre moi, honnêtement.** Michigan final à 56,4, en hausse, avec des anticipations d'inflation en baisse (Kitco, revue de presse) : c'est le contraire de la stagflation. Les inscriptions au chômage sont à 181 000 (section 5). VIX et MOVE sont au milieu de leur histoire (section 4 bis) : pas de stress. Le cœur du CPI est stable sur un an (section 5).

**Leçon de la veille.** Mon pari DGS2 a été retiré le 17/12 : à 0,60 pour une naïve de 0,87, il pariait en fait sur une baisse des taux (lessons.md, 17/12). Je ne propose rien sur le front end US aujourd'hui. Je soutiens la direction de l'idée JGB.

**Confiance.** 25 % pour la stagflation, inchangée. Abandon si le PCE core de novembre (23/12) est sous +0,25 % sur un mois.

### `central-bank-watcher` — statu quo (≈ 290 mots)

**Recherches web.** Deux recherches (décision BoJ ; réaction des JGB). Aucune source de moins de 72 h : uniquement des avant-papiers et des articles sur la hausse de septembre 2026, avec des dates et des niveaux incohérents. Non cités. Comme le dit ma leçon du 15/12, je n'ai pas trouvé de source officielle du jour.

**Le statu quo s'est réalisé.** Ma thèse du 15/12 était : la BoJ monte à 1,50 %, puis rien ne bouge jusqu'à fin janvier. La première moitié est faite. La seconde tient : Fed à 4,25 % (section 2), sans réunion avant le 22/01 (le calendrier quotidien est un artefact) ; BCE à 2,50 % ; 10 ans US à 4,90 %, dans ma fourchette 4,75-5,00 %.

**Contre l'idée JGB.** La hausse était entièrement anticipée, et le 10 ans JGB a reculé de 22 pb sur un mois en l'attendant (section 2). Après une hausse annoncée, le scénario par défaut est que la nouvelle soit vendue une fois connue, pas un nouveau saut. La BoJ espace ses hausses : le marché n'a aucune raison de payer la suivante dès janvier. Sur un mois de fêtes, avec peu de liquidité, le 10 ans JGB devrait osciller autour de son niveau. Un pari de hausse de 20 pb perdrait dans mon scénario, et c'est bien ce qui le rend informatif.

**Mon pari BoJ.** Call rate au-dessus de 1,40 % fin décembre (p=0,70) : il devrait se réaliser une fois la hausse en vigueur. La série s'arrête au 16/12 (1,23 %) : à vérifier au post-mortem. Sa naïve de 0,05 ne convient pas à un événement annoncé, et un succès ici ne mesure aucun talent.

**Conditions.** VIX à 18,22, MOVE à 88,18 : au milieu de leur histoire (section 4 bis). OAS haut rendement et IG au haut d'une fenêtre courte, depuis 2023 seulement. Rien qui force un mouvement avant le PCE du 23/12.

**Confiance.** Élevée pour le statu quo des banques centrales ; moyenne pour le niveau des JGB.

## 2. Critique croisée

**`us-economist` → `central-bank-watcher` (≈ 110 mots).** « La nouvelle vendue une fois connue » décrit le premier jour, pas les cinq semaines qui suivent. Un recul de 22 pb sur un mois avant la réunion, c'est une position déjà allégée, pas une protection. Avec une BoE et une Fed qui montent, la BoJ reste la seule grande banque centrale avec un taux réel très négatif : c'est la jambe qui a le plus de chemin à faire. Le statu quo des taux directeurs n'est pas un statu quo des taux longs.

**`central-bank-watcher` → `macro-strategist` (≈ 120 mots).** Tu reconnais toi-même que l'écart à la naïve sera mécanique, parce que la période de contrôle de la courbe fera paraître ton pari audacieux à peu de frais. Le comité doit lire ton opinion face au régime récent, pas face à dix ans. Ensuite, la jambe JGB que tu proposes va contre ton propre pari IEF, si la prime de terme se transmet aux États-Unis. Dis-le comme une couverture ou comme un désaccord, pas comme une cohérence. Enfin, le CPI japonais date de septembre : ton argument sur le taux réel repose sur une donnée vieille de trois mois.

**`macro-strategist` → `us-economist` (≈ 100 mots).** Le canal du rapatriement des capitaux est plausible, mais rien dans le dossier ne le mesure : c'est un mécanisme, pas une donnée. Ta thèse stagflation perd un appui aujourd'hui avec Michigan, et tu le dis : bien. Pour la proposition, je retiens que tu valides la direction mais pas l'horizon. Je réduis donc la conviction plutôt que d'élargir le seuil.

## 3. Issue

Une proposition, signée `macro-strategist` : `JP_10Y` au-dessus de 2,90 % le 22/01, à p=0,30 (désaccord de `central-bank-watcher` consigné). Le détail et le bloc YAML sont dans la synthèse. Les paris en cours restent inchangés.
