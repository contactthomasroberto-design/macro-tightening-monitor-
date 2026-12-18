# Avocat du diable : « EWJ négatif au 29/01/2027 »

Comité du 18/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. L'avocat désigné est `fx-strategist`, qui n'est pas l'auteur. Proposition de `japan-asia-analyst` ([synthèse](../../meetings/2026-12-18/synthese-actions-par-zone.md)) : p 0,55 pour une naïve de 0,38, soit +17 pts (proposals_check.csv), le plus fort écart du jour sur l'univers. Calculs faits sur `snapshot/live/data.parquet` (EWJ et USDJPY au 18/12) ; aucune recherche web.

**Thèse : EWJ est coté en dollars. Une BoJ qui resserre soutient le yen, et le yen amortit la baisse des actions japonaises.**

## 1. Le change est un amortisseur, pas un amplificateur

J'ai décomposé le rendement d'EWJ sur 29 séances (environ six semaines) en une part change (USDJPY) et une part locale, sur 10 ans (2 201 fenêtres glissantes, qui se chevauchent) :

- Le change explique 14 % de la variance d'EWJ en dollars, la part locale 86 %. Volatilité sur 29 séances : 3,1 % pour le change, 5,4 % pour la part locale.
- Les deux parts sont corrélées négativement (−0,32). Un yen qui monte pèse sur les exportateurs, mais il compense en dollars.
- Quand le yen gagne plus de 2 % en six semaines (386 fenêtres), les actions baissent en yen dans 70 % des cas. Pourtant, EWJ ne finit négatif en dollars que dans 33 % des cas, **sous** la naïve de 0,38. Parmi les baisses en yen de ces fenêtres, 53 % deviennent des hausses en dollars.

Le scénario de l'auteur, une BoJ qui pèse sur les actions, est celui où le yen remonte : en dollars, sa thèse s'annule à moitié.

## 2. Le point de départ penche du côté du yen

USDJPY est à 161,80 le 18/12, après un pic à 162,14 la veille. Le yen a perdu 2,7 % sur les six dernières semaines : EWJ n'a gagné que 0,8 % en dollars, pour +3,6 % en yen. Mon pari ouvert « USD/JPY sous 162 » (p 0,65, archive/decisions.csv) repose sur une BoJ et un risque d'intervention qui bornent le dollar. S'il gagne, le change ne peut plus pénaliser EWJ.

## 3. La meilleure thèse contraire, chiffrée

- EWJ a déjà perdu 8,3 % sur trois mois (dépôt) : une part du ralentissement est dans le prix.
- La hausse était attendue, et le JGB 10 ans finit à 2,70 %, −22 pb sur un mois (dépôt). L'invalidation de l'auteur, un 10 ans sous 2,60 %, n'est qu'à 10 pb : le 10 ans était à 2,59 le 14/12.
- Le choc Micron passe par le facteur semis, pas par le Japon : voir le débat 2.
- Les familles du modèle à IC positif sur actions (macro +0,029, carry +0,062) soutiennent EWJ. La sous-pondération repose sur regime, dont l'IC est négatif (synthèse).

## Preuve contre moi

Après les six hausses de la BoJ repérées dans le dépôt (mars 2024, puis les sauts du call rate de juillet 2024, janvier 2025, décembre 2025, juin et septembre 2026), EWJ a fini négatif à 29 séances quatre fois sur six. En juillet 2024, le yen a gagné 5 %, mais EWJ a quand même perdu 2 % : la part locale (−6,7 %) l'a emporté. Mon amortisseur n'a joué pleinement qu'une fois sur six (janvier 2025). Six cas ne font pas une fréquence, mais ils vont contre moi.

**Probabilité que je jugerais juste : 0,42.**

## Suite donnée par le CIO

L'avocat du diable l'emporte : à 0,42, l'écart à la naïve (0,38) tombe sous 5 points. EWJ est coté en dollars, et quand le yen gagne plus de 2 % en six semaines, EWJ ne finit négatif que dans 33 % des cas. Une BoJ qui monte joue donc en partie contre le pari. Le comité retient une probabilité entre les deux, autour de 0,48. Elle reste sous 0,5 : enregistrée comme décision, elle entrerait dans les poids comme une vue positive sur EWJ (lecture `direction × (2p − 1)`, leçon du 15/12). EWJ n'est pas adopté. Le pari de `japan-asia-analyst` est enregistré à 0,55 pour son score (`2026-12-18-japan-asia-analyst-1`).
