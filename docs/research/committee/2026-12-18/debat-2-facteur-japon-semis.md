# Débat 2 : EWJ et MU, un même facteur ?

*Comité du 18/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Un seul tour, sans répliques. Toutes les voix sont rédigées par le même modèle d'IA. Calculs sur `snapshot/live/data.parquet` (rendements quotidiens, 252 séances jusqu'au 18/12) ; aucune recherche web.*

## Mesures du dépôt

| paire (252 séances) | corrélation |
|---|---|
| EWJ – MU | 0,58 (63 séances : 0,70 ; 10 ans : 0,53) |
| EWJ – SPY | 0,80 |
| EWJ – SOXX | 0,72 |
| EWJ – MU, hors SPY (partielle) | 0,23 |
| EWJ – MU, hors SOXX (partielle) | −0,08 |
| EWJ – HYNIX / SAMSUNG, même date | 0,22 / 0,24 |
| EWJ(t) – HYNIX / SAMSUNG (t+1) | 0,32 / 0,33 |
| JP_10Y (variation) – USDJPY, sur 21 séances, 3 ans | +0,23 |

Bêta d'EWJ sur MU : 0,15. Le 18/12 : MU −6,2 %, SOXX −0,03 %, EWJ +0,29 %, HYNIX +0,1 %, SAMSUNG −0,5 %.

## `japan-asia-analyst`

1. **La corrélation de 0,58 n'est pas un canal Micron.** Une fois retiré le facteur semis (SOXX), elle tombe à −0,08. Le lien passe par le marché américain et les semis en général.
2. **Ma thèse principale reste la BoJ et le cycle** (indicateur avancé OCDE −0,15 sur trois mois). Le choc Micron n'était qu'un appoint, et le 18/12 ne l'appuie pas : EWJ a gagné 0,29 %.
3. **Je retire l'argument Micron de ma justification**, sans changer la proposition.

## `semis-tech-analyst`

1. **Mon pari porte sur le risque propre à MU** : guidance et NAND. La chaîne coréenne n'a pas suivi le 18/12 (HYNIX +0,1 %).
2. **Les deux paris ne sont donc pas la même thèse.** Mais avec un bêta de 0,15, une baisse de 10 % de MU ne coûterait qu'environ 1,5 % à EWJ en moyenne.
3. **Le vrai risque commun est un repli des semis**, et pas Micron en particulier.

## `risk-manager`

1. **Les deux paris gagnent ensemble dans un repli des actions américaines.** La corrélation partielle hors SPY (0,23) reste positive : le livre ajouterait deux paris baissiers d'actions corrélés, sur six semaines.
2. **JP_10Y en hausse et USD/JPY sous 162 tirent en sens contraire.** Sur 3 ans, une hausse du 10 ans JGB va de pair avec un yen plus faible (+0,23). USDJPY est à 161,80, à 0,1 % du seuil du pari de `fx-strategist` (p 0,65). Si le 10 ans passe 2,90 par une prime de risque budgétaire, le yen faiblit et ce pari perd.
3. **Avec EWJ, c'est l'inverse :** un yen fort aide le pari change mais nuit au pari EWJ (avocat du diable).

**Points à arbitrer pour le CIO** : traiter EWJ et MU comme une seule exposition aux actions et aux semis, ou comme deux expositions ; acter que l'argument Micron d'EWJ tombe ; dire si le livre accepte JP_10Y au-dessus de 2,90 à côté du pari « USD/JPY sous 162 », alors que les deux tirent en sens contraire dans le régime récent (lien faible, +0,23).
