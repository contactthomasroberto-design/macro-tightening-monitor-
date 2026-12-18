# PV — Desk Quant et risque — 18/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Présents : `quant-researcher` (président de séance, rédige la synthèse), `risk-manager` (scénario baissier), `stress-testing-analyst` (statu quo). Entrée : dossier-quant-et-risque.md du jour, auquel ce PV renvoie pour tous les tableaux. Calculs du desk sur snapshot/live/data.parquet (manifeste du 18/12, 16 h 50 UTC ; points du 18/12 relevés à 16 h 36 UTC, donc en séance et provisoires).*

## Ordre du jour

1. Échéance du pari 2026-11-18-risk-manager-1 (AGG < 0 % au 18/12).
2. Question du comité (daily du 17/12 et mémoire de `risk-manager`) : probabilité que les paris SPY −3 %, HYG −2 % et AGG +0,5 % perdent ensemble.
3. Propositions.

## Qualité des données

Le dossier signale BIL à +0,0 % le 18/12 (plus de 3 écarts-types). Dans data.parquet, BIL vaut 91,54 le 16/12 et le 17/12, puis 91,58 le 18/12 : le point du 17/12 semble figé, et le mouvement du 18/12 porte deux jours de portage. Aucun argument du jour ne repose sur BIL ; la série n'est pas utilisée.

## Positions

### `risk-manager` (scénario baissier)

- **Pari 2026-11-18-risk-manager-1 : perdu.** AGG vaut 95,19 le 18/11 et 95,54 au point de 16 h 36 UTC du 18/12, soit +0,37 %. Il faudrait une chute de plus de 0,37 % dans les dernières heures de séance. La note définitive suivra la clôture, mais le résultat ne fait guère de doute.
- **Ce que la séance confirme de mes leçons.** Le pari reposait sur la Fed ; ce sont les taux longs qui décident. Le 10 ans est à 4,90 % au 16/12 (DGS10, dernier point du dépôt), après 4,84 % le 15/12 : la remontée est réelle mais trop tardive, et loin des 5,07 % de départ.
- **Le scénario baissier tient encore sur le fond.** Le taux réel à 10 ans est au 99e percentile sur 20 ans et le taux hypothécaire au 98e (dossier, section 4 bis). Le Micron du 17/12 (News du desk : Bloomberg, Reuters, Yahoo Finance) montre qu'un seul résultat peut faire reculer la poche semis, qui portait 26,6 % du risque ex ante au 15/12.
- **Mais mon registre est mal placé.** SPY a gagné 5,5 % depuis le 15/12 ; mon pari SPY −3 % demande maintenant une baisse de 8,1 % en 18 séances. HYG est à plat depuis le 15/12 (il faut −2,0 % en 22 séances). AGG +0,5 % est à −0,67 % depuis le 16/12 (il faut +1,18 %). L'OAS HY a perdu 18 pb le 17/12, à 3,71, et le VIX est à 18,22.
- **Ma lecture du 17/12** : mes trois paris formeraient un seul pari risk-off, que perdrait un rebond. J'ai conditionné tout nouveau pari défensif à la mesure des quants, et je m'engage à abandonner cette lecture si les pertes conjointes ne dépassent pas le produit des probabilités.
- **Pas de nouvelle proposition de ma part.** Un pari baissier sur le crédit ou les actions doublerait HYG ou SPY ; un pari de duration doublerait IEF, comme le comité l'a dit le 16/12.
- Recherches web : deux (taux US et Micron du 18/12 ; spreads HY du 17/12). Aucune source de moins de 72 h : les résultats datent d'août, septembre ou du début de décembre. Je m'en tiens aux News du desk et à data.parquet.

### `stress-testing-analyst` (statu quo)

- **Le marché a fait le contraire du stress.** Sur la semaine, le VIX perd 5 pt et le VIX à 3 mois 3,8 pt ; le MOVE reste au 61e percentile sur 20 ans. Le stress financier de St. Louis (−0,22) et le NFCI (−0,43) sont au milieu de leur histoire.
- **Le crédit n'est pas en tension sur longue période.** Le percentile ICE de l'OAS HY (96e) ne couvre que 3 ans ; le Baa-Treasury est au 11e percentile sur 20 ans et le spread GZ au 12e (section 4 bis). C'est ma leçon du 15/12, et elle vaut toujours.
- **Ma thèse baissière du 15/12 est à moitié abandonnée.** Elle tombait si l'OAS HY repassait sous 3,60 et le VIX sous 20. Le VIX y est (18,22), l'OAS HY pas encore (3,71, à 11 pb). Je la garde ouverte, sans conviction.
- **Ce que le statu quo implique pour les paris du desk.** Dans les données du dépôt, sur 10 ans, la fréquence historique d'une perte de SPY de 8,1 % en 18 séances est de l'ordre de 3 %, celle d'une perte de HYG de 2 % en 22 séances de l'ordre de 8 %. Le statu quo ne demande rien : il suffit que le calme de fin d'année dure.
- **Risque que je ne nie pas.** Le Micron du 17/12 et la règle d'export touchent mon propre pari SK Hynix −15 % ; Hynix a un jour de retard dans data.parquet et je ne le relis pas ce soir. Le taux réel au 99e percentile reste le seul canal capable de faire baisser actions et obligations ensemble.
- **Pas de proposition.** Un pari « VIX bas » ne serait que le miroir des paris SPY et HYG de `risk-manager`, pas une opinion propre, et le desk n'a aucune source de moins de 72 h pour l'appuyer.
- Recherches web : aucune (les deux de `risk-manager` couvraient le même terrain sans résultat récent).

### `quant-researcher` (mesure demandée par le comité)

- **Méthode.** SPY, HYG et AGG en clôtures dans data.parquet, 10 ans glissants jusqu'au 18/12. Pour chaque date de départ, je calcule le rendement sur la durée de chaque pari (21 séances pour SPY, 26 pour HYG, 25 pour AGG) et je compare la fréquence d'une perte conjointe des trois paris au produit des fréquences de perte. Puis je refais le calcul à partir d'aujourd'hui, avec les seuils qui restent à franchir (18 et 22 séances). Les fenêtres se chevauchent : je contrôle avec un échantillon sans chevauchement (un départ toutes les 26 séances, 96 fenêtres).
- **Résultat : les pertes conjointes ne dépassent pas le produit.** Sur les paris entiers, les trois perdent ensemble dans 46,5 % des cas, contre 46,0 % pour le produit (rapport 1,01). Sans chevauchement : 50 % contre 48 %, dans la marge d'erreur. Sur les trois dernières années : 46,7 % contre 46,5 %. À partir d'aujourd'hui : 72,6 % contre 72,2 %.
- **Pourquoi.** SPY et HYG sont bien un même pari : ils gagnent ensemble dans 5,5 % des cas, contre 1,2 % s'ils étaient indépendants (4,6 fois plus). Mais AGG joue contre eux : quand HYG perd 2 %, AGG gagne 0,5 % dans 10 % des cas seulement, contre 41 % en moyenne. Le pari AGG couvre la paire risk-off dans les chocs de crédit, au lieu de l'amplifier.
- **Corrélations quotidiennes.** Sur 52 semaines : SPY-HYG 0,69, HYG-AGG 0,65, SPY-AGG 0,18. Sur 3 mois, SPY-AGG passe à −0,26 : c'est le régime récent que `risk-manager` a vu le 17/12, mais il ne dure pas sur 10 ans.
- **Conclusion pour `risk-manager`.** Selon sa propre règle, la lecture « un seul pari risk-off à trois jambes » est à abandonner ; la bonne lecture est « un pari risk-off à deux jambes (SPY, HYG) et une couverture partielle (AGG) ». La concentration réelle est la paire SPY-HYG.
- **Limites.** Fréquences historiques, pas des prévisions ; le régime de taux réels élevés est peu représenté sur 10 ans.
- **Pas de proposition.** Je n'ai pas d'idée qui se démarque du marché, des maisons et du modèle sans doubler SPY, HYG ou IEF.

## Critique croisée

- **`risk-manager` à `quant-researcher`.** Le rapport de 1,01 est une moyenne sur dix ans dominés par une corrélation actions-obligations négative. Si le taux réel au 99e percentile pousse les deux dans le même sens, AGG cesse de couvrir et le rapport monte. Vous ne mesurez pas le régime dans lequel mon scénario se réalise. — Réponse : juste ; mais la règle d'abandon était écrite sur cette mesure, et sur 3 mois la corrélation SPY-AGG est négative, pas positive.
- **`stress-testing-analyst` à `risk-manager`.** Vous citez le taux réel au 99e percentile comme menace, mais il y est depuis des semaines sans que l'OAS ou le VIX ne suivent. Une menace qui ne se matérialise pas n'est pas un signal ; c'est un niveau.
- **`quant-researcher` à `stress-testing-analyst`.** Votre thèse à moitié abandonnée ne vaut rien sans date de fermeture. Fixez-la : OAS HY sous 3,60 à la clôture, ou fermeture au 17/02 avec votre pari Hynix.

## Décisions de séance

- Aucune proposition. Aucun pari, décision, paramètre ni fichier de configuration modifié.
- La fiche 2026-11-18-risk-manager-1 reçoit une ligne datée du 18/12 ; les mémoires des trois membres sont mises à jour hors bloc automatique.
