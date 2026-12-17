# Débat 2 : la volatilité (VIX au-dessus de 20 au 15/01)

*Comité du soir du 17/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Un seul tour, sans répliques. Toutes les voix sont rédigées par le même modèle d'IA. Calculs faits sur le dépôt avec `get`. Les naïves viennent de docs/dashboard/proposals_check.csv et ne sont pas recalculées.*

**Attribution vérifiée dans archive/decisions.csv** : « VIXM perd plus de 5 % d'ici le 15/01 » est le pari de `cta-trend-strategist` (`2026-12-15-cta-trend-strategist-1`, p 0,38), pas celui de `volatility-tail-strategist`, dont le pari VIXM est « finit négatif » (seuil 0, `2026-12-15-volatility-tail-strategist-2`, p 0,58). La confusion vient probablement de la synthèse « Stratégies alternatives » du 15/12, qui portait la proposition à −5 % (proposals_check.csv).

## `volatility-tail-strategist` : VIX au-dessus de 20 (p 0,55, naïve 0,827)

1. **La contradiction existe.** À 0,55, je donne 45 % de chances à un VIX sous 20, contre 17 % pour la naïve. Le score lira un pari de détente, l'inverse de mon argument sur le crédit.
2. **Un point de départ à vérifier.** La série VIXCLS du dépôt s'arrête au 16/12, à 23,77. Le bulletin donne 20,83 le 17/12 (−2,94 pts, synthèse quant). Si la naïve part de 23,77, elle surestime la marge. Je ne la recalcule pas, mais je donne une autre référence : depuis 2011, quand le VIX part entre 20 et 26 (639 fenêtres de 30 jours), il finit au-dessus de 20 dans 50,9 % des cas. Mes 0,55 sont proches de ce chiffre.
3. **Le VIXM et le VIX vont en sens inverse.** Dans ces mêmes fenêtres, VIXM finit négatif dans 32 % des cas quand le VIX finit au-dessus de 20, contre 93 % quand il finit sous 20. Avec mes 0,55, cela donne environ 0,60 pour un VIXM négatif. C'est cohérent avec mon 0,58 et avec la décision CIO-3 (0,58), moins avec CIO-5 (0,67 au 22/01). Mais mon pari VIX couvre en partie les trois paris VIXM négatif. VIXM recule de 5,52 % depuis l'ouverture selon docs/dashboard/bets_live.csv, contre −3,7 % selon la série du dépôt (29,88 le 15/12, 28,78 le 17/12). Cet écart est à vérifier.

## `risk-manager` : SPY −3 % et HYG −2 %, un VIX haut les aide-t-il ?

1. **Oui, c'est presque une condition nécessaire.** Depuis 2011, quand le VIX part entre 20 et 26 et finit au-dessus de 20, SPY perd plus de 3 % sur 30 jours dans 37,8 % des cas. Quand il finit sous 20, cela n'arrive jamais (0 sur 314 fenêtres). Pour HYG sous −2 % sur 37 jours, les chiffres sont de 29,4 % et 0 %. Avec un VIX final au-dessus de 25, SPY perd plus de 3 % dans 68 % des cas.
2. **Le livre ne porte donc qu'un seul facteur.** Mon pari SPY (p 0,37), mon pari HYG (0,30) et le pari VIX au-dessus de 20 forment un même pari « volatilité haute ». Ils perdent ensemble si le VIX passe sous 20. Ils vont aussi contre les décisions CIO « VIXM négatif ».
3. **Aujourd'hui, le marché va contre moi.** SPY a pris 4,44 % et HYG 0,25 % depuis le 15/12 (bets_live.csv). Le VIX à 20,83 est déjà proche du seuil où mes paris n'ont historiquement plus aucune chance.

**Points à arbitrer pour le CIO** : enregistrer VIX au-dessus de 20 en sachant qu'il sera noté comme un pari de détente ; faire vérifier le point de départ de la naïve (23,77 au 16/12 contre 20,83 au 17/12) ; compter VIX au-dessus de 20, SPY −3 % et HYG −2 % comme un seul facteur, opposé aux trois paris VIXM négatif ; corriger la mémoire de `volatility-tail-strategist` sur le pari VIXM à −5 % ; expliquer l'écart de VIXM entre bets_live et la série.
