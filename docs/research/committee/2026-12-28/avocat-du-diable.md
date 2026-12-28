# Avocat du diable — « geler UUP et KMLM pour une donnée douteuse »

Comité du soir du 28/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `rates-credit-analyst`, qui n'est pas l'auteur de l'action. Aucun desk n'a fait de proposition ce soir. La décision la plus importante de la séance est une action du CIO : geler UUP (8,0 % du livre) et KMLM (0,3 %) jusqu'au 11/01, parce que leurs séries portent une distribution de fin d'année non ajustée (UUP −2,62 % le 21/12 contre −0,12 % pour le DXY ; KMLM −4,47 % le 22/12 contre −0,03 % pour DBMF ; snapshot du 28/12).

## Thèse contraire

1. **Un gel bloque aussi les vrais mouvements.** Pendant deux semaines, si le dollar se retourne vraiment, ou monte vraiment, le livre ne bougera pas sur sa plus grosse ligne hors indice. Le gel remplace un biais connu de 2,6 % par une immobilité de durée inconnue.
2. **L'effet sur le signal est sans doute petit.** UUP est porté à 62 % par la tendance, une moyenne sur plusieurs mois (why.json, 28/12). Une fausse baisse de 2,6 % un jour donné décale peu une tendance longue. Le comité n'a pas mesuré combien la cible d'UUP bouge à cause de l'artefact, et il gèle peut-être pour rien.
3. **La correction vient d'elle-même.** BIL, touché le 22/12, est déjà rétro-ajusté dans le snapshot du 28/12 (+0,02 % ce jour-là, contre −0,33 % lu le 22/12). UUP et KMLM le seront probablement aussi avant le rééquilibrage du 04/01.
4. **Le bon remède est dans les données, pas dans le livre.** Le bug est déjà signalé (docs/engineering/bugs.md, 17-23/12) ; un gel traite le symptôme.

## Preuve contre moi

- Le gel ne coûte rien tant qu'aucun rééquilibrage n'a lieu : le prochain est le 04/01, et si la série est corrigée avant, la condition de levée s'applique ce jour-là.
- La correction n'est pas garantie : sept jours après le détachement, UUP et KMLM ne sont toujours pas ajustés, alors que BIL l'a été en six jours.
- Le gel ne prend aucun risque nouveau : il garde le poids actuel, que le modèle avait lui-même fixé le 28/12.

**Recommandation de l'avocat : geler, mais lever dès que le rendement du jour de détachement redevient comparable à celui du jumeau, sans attendre le 11/01.**

## Suite donnée par le CIO

Le gel est maintenu, avec la condition de levée de l'avocat : elle est déjà écrite dans archive/committee_actions.csv. Le comité qui constate la correction d'une des deux séries enregistre un `lift` sur cette ligne le jour même. Le point 2 est retenu comme question pour le laboratoire : mesurer de combien la cible d'une ligne bouge sous l'effet d'une distribution non ajustée.
