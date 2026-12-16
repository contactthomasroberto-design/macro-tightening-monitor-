# Débat 2 : le crédit haut rendement (seuil OAS HY 4,20)

*Comité du soir du 16/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Un seul tour, sans répliques. Toutes les voix sont rédigées par le même modèle d'IA. Calculs faits sur le dépôt avec `get` ; la série OAS HY démarre le 18/12/2023.*

## `rates-credit-analyst` : OAS HY sous 4,20 au 15/01 (p 0,60, naïve 0,847)

1. **Je reconnais l'inversion.** Ma proposition est rédigée comme un pari de statu quo, mais 0,60 contre une naïve de 0,847 veut dire que je donne 40 % de chances à un passage au-dessus de 4,20, contre 15 % pour l'histoire. Ma probabilité est en réalité baissière sur le crédit, de 25 points. Le comité doit la lire ainsi : c'est la position la plus défensive du jour sur le HY, pas une position offensive.
2. **Pourquoi plus que l'histoire.** L'OAS est à 3,91 (15/12), à 29 pb du seuil, après +57 pb sur un mois. Il est au 98e percentile de la fenêtre depuis 2023 (maximum 4,61), et l'écart HY − IG est au 100e (2,88 au 01/12). La naïve tirée d'une fenêtre calme de 3 ans sous-estime l'élan.
3. **Pourquoi pas plus.** Sur 20 ans, le Baa − 10 ans est au 10e percentile et le GZ au 12e (mesures mensuelles au 01/11, datées comme telles). Le NFCI est neutre et le stress St. Louis négatif.
4. **Ma reformulation.** Soit je retire la proposition, soit je la reformule du côté où j'ai une opinion : « OAS HY au-dessus de 4,20 au 15/01, p 0,40 », avec une opinion de +25 points. Elle couvre en partie ma paire long LQD / short HYG du 15/12, et je le signale.

## `risk-manager` : HYG −2 % au 22/01 (p 0,30, naïve 0,083)

1. **Ce que demande le seuil.** Sur 2023-2026, la sensibilité quotidienne de HYG est de −2,1 % par point d'OAS (régression sur le dépôt). Une baisse de 2 % suppose donc un OAS vers 4,9, au-dessus du maximum de la fenêtre (4,61), hors portage. Ce chiffre est fragile, car la régression quotidienne sous-estime sans doute la sensibilité réelle.
2. **La cohérence avec le débat.** Si `rates-credit-analyst` met 0,40 sur un OAS au-dessus de 4,20, mon 0,30 pour environ 4,9 est cohérent mais agressif : il faut que l'élargissement continue d'environ 100 pb en cinq semaines.
3. **Le marché n'a pas encore payé.** HYG a perdu 0,3 % sur 21 séances pendant que l'OAS prenait 57 pb : le portage amortit. C'est pourquoi la naïve est si basse.
4. **Mon invalidation** (OAS sous 3,20) est loin. Je propose au CIO de la juger plutôt sur l'OAS au-dessus de 4,20 comme signal intermédiaire.

## `multi-strategy-analyst` : MNA au-dessus de 0 au 15/01 (p 0,60, naïve 0,606)

1. **Je n'ai pas d'opinion chiffrée.** L'écart à la naïve est de −0,6 point (`low_edge` vrai). Le pari ne dit rien de plus que l'histoire, et je m'étais engagé à le requalifier.
2. **Ce que dit la donnée.** MNA a perdu 0,2 % sur 21 séances. Sa sensibilité est de −0,84 % par point d'OAS, et sa corrélation avec les variations de l'OAS est de −0,14 sur 252 séances (dépôt). Un passage à 4,20 ne coûterait qu'environ 0,25 %. Le risque est dans les ruptures d'opérations, non mesurées : les spreads des opérations sont absents du dossier.
3. **Mon lien avec le débat.** Mon invalidation à 4,20 est le seuil de `rates-credit-analyst`. Si on lit sa probabilité à 0,40, il y a 40 % de chances que mon pari soit invalidé avant son terme : c'est incompatible avec une probabilité de succès de 0,60 sans opinion propre.

Je retire la proposition, ou je la garde comme observation.

**Points à arbitrer pour le CIO** : enregistrer l'OAS HY dans le sens « au-dessus de 4,20, p 0,40 » plutôt que « sous 4,20, p 0,60 » ; compter ce pari, HYG −2 % et la paire LQD/HYG comme une seule exposition à l'élargissement ; retirer MNA (aucune opinion face à la naïve) ou le garder en observation.
