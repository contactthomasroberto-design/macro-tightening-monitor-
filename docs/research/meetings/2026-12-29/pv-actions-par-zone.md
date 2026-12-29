# PV — Réunion de desk « Actions par zone » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement.*

- **Présent :** `europe-analyst` (seul). Absents : `us-equity-analyst`, `japan-asia-analyst`, `emerging-markets-analyst`.
- **Entrée :** `dossier-actions-par-zone.md` du 29/12 (les tableaux y sont ; ce PV y renvoie sans les recopier).
- **Autres fichiers ouverts, chacun pour un point précis :** `docs/research/desk/europe-analyst.md` (niveau du jour de l'Euro Stoxx 50, de l'EUR/USD et du taux de dépôt) et `snapshot/live/data.parquet` (série `SX5E`, pour dater la clôture qui franchit 6 154, ce que la note calculée ne fait pas).
- **Contre-thèses imposées :** rédigées par le membre présent, faute de contradicteur.

## Point préalable : l'invalidation du pari de queue VGK du 17/12 est-elle confirmée ?

Le pari `europe-analyst` « VGK perd plus de 6 % d'ici le 28/01 » (p = 0,20, naïve 0,08) a pour première invalidation « Euro Stoxx 50 au-dessus de 6 154 en clôture ». Le 23/12, la note calculée donnait 6 160 sans date de clôture, et le point avait été laissé au comité.

Lecture de la série `SX5E` (source yahoo) dans le magasin : 6 120,59 le 18/12, puis **6 160,26 le 21/12**, première clôture au-dessus de 6 154. Toutes les clôtures suivantes restent au-dessus : 6 173,03 le 22/12, 6 241,50 le 23/12, 6 290,64 le 28/12 et 6 296,88 le 29/12. Le magasin n'a pas de séance le 24/12. Le jour du pari, le 17/12, la clôture était à 6 051,28 : le seuil n'était donc pas franchi à la création.

**Verdict : invalidation confirmée, sur la clôture du lundi 21/12/2026 (6 160,26).** Les deux autres conditions ne sont pas remplies : l'EUR/USD est à 1,06 (bulletin, 29/12), loin de 1,10, et aucune annonce de fin de cycle de la BCE n'est datée dans le dossier. Une seule condition suffit. Le point est signalé au comité ; le pari n'est pas modifié.

## Position de `europe-analyst`

Le marché européen en monnaie locale a effacé ma thèse de queue. L'Euro Stoxx 50 est à 6 297 le 29/12, en hausse de 282 points sur un mois, au 96e percentile sur cinq ans (note calculée du 29/12, 17:10 UTC). VGK, lui, fait −1,4 % sur un mois. Le constat du 17/12 et du 23/12 tient donc encore : l'écart entre l'indice et l'ETF vient de l'euro. L'EUR/USD est à 1,06, en baisse de 0,03 sur un mois, et perd encore 0,5 % sur la seule séance du 29/12 (bulletin, section 4).

Ma prémisse monétaire était fragile, et l'erratum du 23/12 l'a confirmé : le taux de dépôt est bien à 2,75 % (+0,25 sur un mois), mais une BCE qui monte n'a pas fait baisser les actions en euros. L'inflation se détend : HICP à +3,7 % sur un an en novembre, contre +4,0 % le mois précédent, et cœur à +2,4 % contre +2,6 %. La surprise d'inflation de la zone euro est à −0,50 (bulletin, 5 bis), et cela plaide pour une fin de cycle plus proche. L'écart OAT-Bund reste au percentile 100 sur cinq ans (1,52), mais c'est une moyenne mensuelle BCE arrêtée au 01/11 : elle ne dit rien de décembre.

Reste mon pari du 18/11, « VGK positif au 17/02 » : à p = 0,55 contre une naïve de 0,69, il est en fait baissier sur VGK. Je ne le modifie pas.

Le modèle met VGK à 6,8 % (−2,2 pts contre le 60/40). Cette sous-pondération repose à 77 % sur value, dont l'IC hebdomadaire sur actions est négatif (−0,023, `docs/research/quant/models.md`) : ce n'est pas un appui. Les maisons sont partagées : Goldman Sachs à −1 (16/11), Morgan Stanley à +1 (16/11), UBS à +0,5 (10/11), Amundi à 0 (05/11).

Aucune proposition. Une nouvelle ligne VGK ou Euro Stoxx 50 doublerait le pari du 18/11. Un pari sur l'euro appartient au desk des changes et irait avec le modèle (euro négatif, accord 67 %) et la seule maison publiée (−1) : ce serait le consensus.

Recherche web (1 sur 2) : « European stocks close STOXX 600 December 29 2026 ». Rien de moins de 72 h (le plus récent : Trading Economics, 15/10/2026). Les niveaux viennent du dépôt.

## Contre-thèse imposée 1 — scénario baissier

L'Euro Stoxx 50 monte dans des volumes de fin d'année, au 96e percentile sur cinq ans : il est étiré. La BCE a monté à 2,75 % alors que l'inflation recule. C'est le schéma d'une erreur de politique monétaire qui pèse sur les bénéfices de 2027. L'OAT-Bund au plus haut de cinq ans laisse le risque France entier. Pour un investisseur en dollars, l'euro à 1,06 continue de baisser (−0,5 % le 29/12) : VGK peut perdre même si l'indice tient. Goldman Sachs est négatif. Une correction de 5 % ramènerait l'indice sous 6 000 avant le 28/01.

## Contre-thèse imposée 2 — statu quo

Rien n'impose d'agir. L'invalidation du pari de queue est un fait, et le seul à consigner : l'indice a clôturé au-dessus de 6 154 le 21/12 et n'est jamais revenu dessous depuis. Le pari restant (VGK positif au 17/02) porte déjà toute l'exposition européenne du desk, et le modèle tient VGK sous son poids neutre sur un signal de faible qualité. Les deux autres conditions d'invalidation (EUR/USD 1,10, fin de cycle BCE) ne bougent pas. Le dossier ne montre aucun choc européen dans les News du desk, toutes tournées vers les puces et la Chine. Ajouter une ligne doublerait une exposition.

## Tour de critique (auto-critique, membre seul)

La contre-thèse baissière a raison sur un point : l'euro reste le principal risque de VGK, et mon pari du 18/11 en est implicitement exposé. Mais elle ne repose sur aucune donnée nouvelle : « cher et étiré » n'est pas un catalyseur daté. Le statu quo a l'avantage des faits. Ma propre position a une faiblesse : j'avais posé le pari de queue sur une décision BCE non vérifiée, et son invalidation en quatre séances montre que p = 0,20, contre une naïve de 0,08, surestimait la queue. Enfin, la série `SX5E` vient d'une seule source (yahoo) : la date du 21/12 n'est pas recoupée par une seconde source de presse.
