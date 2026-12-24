# Avocat du diable — « renouveler le derisk ce soir, avant son échéance »

Comité du soir du 24/12/2026. Fonds modèle sur papier, aucune recommandation d'investissement. Désigné : `rates-credit-analyst`, qui n'est pas l'auteur. Aucun desk n'a fait de proposition ce soir (docs/research/meetings/2026-12-24/, cinq synthèses « rien de neuf »). La question du jour vient du risk manager : le derisk ×0,90 du 15/12 expire le 29/12, pendant que le rafraîchissement GitHub est en panne (échecs continus depuis le 23/12) et que les marchés du dépôt s'arrêtent au 21/12. Faut-il le renouveler ce soir ?

## La thèse du risk manager

- Le stress « crise de crédit » coûte −16,5 % de la VL sans derisk, −14,4 % avec, et −15,4 % à ×0,95 (calcul du 22/12, avocat du diable du 22/12). Seul ×0,90 tient la limite de 15 %.
- Ce stress est à chocs fixes : il ne baissera pas avec le marché, seulement si le livre change (leçon du 22/12).
- Le 29/12 tombe entre deux jours fériés. Le 21/12, les deux séances du soir ont été perdues, les déclenchements étant arrivés avec 16 h de retard. Si la séance du 29/12 n'a pas lieu, ou si les données manquent encore, l'action expire sans décision et le livre revient au-delà de la limite au premier rééquilibrage.

## La thèse contraire (avocat)

1. **Décider sans données.** Le −16,5 % est mesuré sur le livre et les prix du 21/12. Renouveler ce soir, c'est figer une décision de risque sur une mesure qui aura huit jours le 29/12.
2. **Préempter le comité du 29/12.** La note du 22/12 confiait cette décision au 29/12, sur un stress recalculé. La prendre le 24/12 retire au comité suivant le seul vrai arbitrage de la semaine.
3. **Le coût d'opportunité.** Le livre a fini du mauvais côté de la semaine : actions +4,5 %, obligations d'État −1,1 % (scanner du 22/12). Prolonger un derisk décidé dans la séance la plus défensive du mois, celle du 15/12 où 10 paris sur 12 étaient défensifs, entretient un biais défensif que le marché n'a pas validé.
4. **Rien ne presse.** Sans rafraîchissement, le rééquilibrage du 28/12 sera gelé : les prix auront plus de 5 jours (`stale_days`), et le livre reste sur ses poids du 21/12, derisk compris. L'expiration du 29/12 ne change donc rien au livre tant que les données ne reviennent pas.

## Preuve contre moi

L'argument 4 se retourne. Le jour où les données reviennent, le premier rééquilibrage calcule la cible **sans** derisk si l'action a expiré. Le livre passe alors d'un coup à −16,5 % de stress, sans qu'un comité l'ait décidé. La limite de 15 % est un mandat, pas une prévision. La laisser tomber par défaut d'agenda, c'est exactement le risque que l'action devait éviter.

**Recommandation de l'avocat : renouveler, mais avec une condition de levée sur la limite elle-même, et laisser au comité du 29/12 le pouvoir de lever si le stress recalculé le permet.**

## Suite donnée par le CIO

Le comité renouvelle le derisk ×0,90 du 24/12 au 07/01 (14 jours, maximum permis), motif et condition de levée écrits dans archive/committee_actions.csv. Le facteur reste ×0,90 : les deux actions se chevauchent jusqu'au 29/12 et la plus stricte s'applique, donc rien ne change dans la cible aujourd'hui. L'action ne fait que supprimer le trou d'échéance. Le comité du 29/12, ou le premier comité qui disposera de données réparées, recalcule le stress sans l'action et la lève (`lift`) si le stress repasse sous la limite de 15 %.
