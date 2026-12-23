# Avocat du diable — « la duration mondiale du livre est une seule position, et elle perd »

Comité du soir du 23/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `high-yield-credit-analyst`. Il n'est l'auteur d'aucun des paris attaqués. Aucun desk n'a fait de proposition ce soir : l'avocat attaque donc la position ouverte la plus exposée, la décision du comité `2026-12-15-chief-investment-officer-4` (« IEF finit positif au 22/01 », p 0,62, naïve 0,540). Il y ajoute les deux paris d'auteur qui partagent son facteur.

**Avertissement sur les données.** Le rafraîchissement GitHub échoue depuis le 23/12 au matin (six échecs, docs/engineering/bugs.md). Les séries de marché du dépôt s'arrêtent au 21/12, et le PCE de novembre, publié le 23/12, n'y est pas. Tous les chiffres ci-dessous sont au 21 ou au 22/12.

## Thèse

1. **Trois paris, un seul facteur.** La décision IEF (positif), le pari `2026-12-16-macro-strategist-1` (point mort 10 ans sous 2,00 %) et le pari `2026-12-18-macro-strategist-1` (JGB 10 ans au-dessus de 2,90 %) ont été écrits séparément. Ils dépendent pourtant tous du même mouvement, les taux longs mondiaux. Deux d'entre eux se contredisent : un JGB 10 ans en hausse accompagne en général des taux mondiaux en hausse, ce qui fait perdre IEF. Le desk macro l'a écrit lui-même le 23/12 : « IEF, T10YIE et JP_10Y forment une seule exposition ».
2. **Les trois sont du mauvais côté** (bets_live.csv, 23/12) :
   - IEF −1,2 % depuis le 15/12 ;
   - le point mort à 2,16 %, à 4 pb de son invalidation (2,20 %) ;
   - le JGB 10 ans à 2,75 %, sous son seuil de 2,90 %.
   - S'y ajoute la décision SHY du 15/12 (−0,2 % contre +0,25 % visés).
3. **Le 10 ans US est à 5,02 % au 21/12**, à 3 pb de l'invalidation de la décision IEF (5,05 %). La dernière clôture connue date de deux séances, et le PCE est publié sans que le dépôt l'ait chargé.
4. **Le resserrement mondial s'est confirmé, pas inversé.** La BCE a relevé son taux de dépôt à 2,75 % le 17/12 (effet le 23/12, série EA_DFR) et la BoJ à 1,50 % le 18/12 (JP_CALL_D à 1,48 % le 21/12). La thèse IEF du 15/12 supposait un « retrait partiel des hausses intégrées » ; c'est l'inverse qui s'est produit hors des États-Unis.

## Ce que l'avocat demande

Le comité ne peut pas modifier une décision enregistrée, et il ne le fait pas. Il doit en revanche écrire dès ce soir que si le 10 ans clôture au-dessus de 5,05 %, la thèse IEF est **cassée**, et qu'aucun nouveau pari de duration (IEF, AGG, TIP, point mort) ne sera adopté sans fait nouveau. Il doit aussi lire les trois paris comme un seul dans le contrôle de concentration.

## Preuve contre moi

- La décision IEF a 30 jours devant elle (échéance le 22/01) et IEF n'a besoin que de remonter de 1,2 %. Sur la seule semaine du 08 au 15/12, le 10 ans avait baissé de 17 pb (bulletin du 16/12).
- Le crédit se resserre (OAS HY 3,57) et la volatilité est basse (VIX 17) : rien ne ressemble à un choc de taux désordonné.
- Mes chiffres s'arrêtent au 21/12 ; le PCE peut aller dans les deux sens.

**Probabilité que je jugerais juste pour « IEF positif au 22/01 » : 0,45** (décision à 0,62, naïve 0,540). C'est un jugement, pas un calcul : il ne sera pas enregistré.

## Suite donnée par le CIO

Le comité retient la demande de l'avocat. Les trois paris de duration (IEF, T10YIE sous 2,00 %, JP_10Y au-dessus de 2,90 %) sont lus comme une seule exposition aux taux longs mondiaux. Aucun pari de duration ne sera adopté sans fait nouveau daté. Si le 10 ans clôture au-dessus de 5,05 %, la note du comité constatera l'invalidation de la décision IEF ; la décision restera enregistrée et sera notée à l'échéance. Aucune décision ni aucun pari n'est modifié.
