# Débat 1 : le front end (DGS2 au-dessus de 4,50 % au 22/01)

*Comité du soir du 17/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Un seul tour, sans répliques. Toutes les voix sont rédigées par le même modèle d'IA. Calculs faits sur le dépôt avec `get` ; la dernière donnée DGS2 date du 15/12. Les naïves viennent de docs/dashboard/proposals_check.csv et ne sont pas recalculées.*

## `us-economist` : DGS2 au-dessus de 4,50 % (p 0,60, naïve 0,87)

1. **La contradiction est réelle, et je la reconnais.** À 0,60, je donne 40 % de chances au 2 ans de passer sous 4,50, alors que l'histoire en donne 13 %. Le score lira donc un pari sur la baisse des taux, c'est-à-dire l'inverse de ma thèse.
2. **La tendance récente ne me sauve pas.** Le 2 ans est à 4,67 le 15/12 : −16 pb en une semaine, −21 pb en un mois. Sur 10 ans, après une baisse d'au moins 15 pb en une semaine (157 fenêtres), le 2 ans a reperdu plus de 17 pb en 38 jours dans 30,6 % des cas. Même conditionnée à la tendance, la probabilité de rester au-dessus de 4,50 est d'environ 0,69, au-dessus de mes 0,60.
3. **Ma thèse ne change pas.** La Fed est à 4,25 (borne haute, DFEDTARU), et le 2 ans reste 42 pb au-dessus. Les services et l'alimentation surprennent à la hausse. Mais une probabilité honnête pour cette thèse serait proche de la naïve, ou au-dessus.
4. **J'applique ma propre règle** (synthèse) : le pari n'a de valeur que si la naïve est nettement sous 0,60. Elle est à 0,87. **Je retire la proposition.** Si la thèse doit vivre, ce sera sous la forme d'une invalidation commune : le PCE core de novembre (23/12).

## `rates-credit-analyst` : SHY au-dessus de +0,25 % au 15/01, et la décision du CIO

1. **Il n'y a pas de désaccord, c'est la même exposition.** Mon pari (`2026-12-15-rates-credit-analyst-1`) et la décision `2026-12-15-chief-investment-officer-2` sont identiques : SHY, +0,25 %, échéance du 15/01, p 0,58, invalidation à un DGS2 au-dessus de 5,05 % (archive/decisions.csv). Le livre compte deux fois un seul risque.
2. **La position est mal partie.** SHY recule de 0,17 % depuis l'ouverture (docs/dashboard/bets_live.csv) : 81,50 le 15/12, 81,355 le 17/12. Sur 3 ans, une régression donne un rendement de SHY sur 21 séances d'environ +0,31 % − 1,76 % par point de hausse du 2 ans. Il faut donc à peu près 7 pb de baisse du 2 ans en plus du portage pour gagner. C'est une approximation.
3. **Mon pari et celui de l'économiste vont dans le même sens.** SHY est à 0,58 pour une naïve de 0,364, DGS2 à 0,60 pour une naïve de 0,87 : les deux parient sur une baisse des taux courts plus forte que l'historique. Le « désaccord explicite » annoncé par la synthèse macro n'existe pas dans les scores. Les deux paris gagnent ensemble si le 2 ans finit entre 4,50 et environ 4,60.

**Points à arbitrer pour le CIO** : acter le retrait de DGS2, ou le garder à 0,60 en sachant qu'il sera noté comme un pari de baisse des taux ; compter le pari SHY de `rates-credit-analyst` et la décision CIO-2 comme une seule exposition ; dire si le livre veut vraiment deux paris « taux courts en baisse » alors que l'auteur du premier défend des taux hauts.
