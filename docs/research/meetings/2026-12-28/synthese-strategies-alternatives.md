# SYNTHÈSE — Desk « Stratégies alternatives » — 28/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Membre présent : `volatility-tail-strategist` (seul). Les chiffres renvoient au dossier `dossier-strategies-alternatives.md` et au PV `pv-strategies-alternatives.md`. Aucun tableau n'est recopié.*

## Données

Données à jour après la panne du 23 au 28/12 : le scanner est daté du 28/12. **KMLM : la séance du 22/12 apparaît toujours non ajustée de la distribution** (−4,70 % sur une semaine, contre environ 0 % pour DBMF et WTMF). La distribution définitive de l'émetteur est de 1,449543 $ au 22/12, et non l'estimation de 1,084 $. Le VIX et le VIX 3 mois ne sont pas de la même date : pas de rapport calculé.

## Accords

- **Régime calme confirmé en clôture.** Le VIX est à 15,91 (38e percentile sur 20 ans) et l'OAS HY à 3,53 (−24 pb sur un mois). Les deux contre-thèses partent du même constat : la détente est déjà faite.
- **Le livre gagne dans le calme et seulement dans le calme.** Les trois paris VIXM négatif, le SPY au-dessus de −4 % et le MNA positif sont tous du bon côté. La concentration signalée le 23/12 demeure.
- **Pari VIX > 20 (VIXCLS) invalidé une seconde fois.** Après l'OAS HY sous 3,65 le 21/12, le VIX clôture sous 17 deux séances de suite (15,91 le 28/12 ; veille déduite à 14,82). Le pari n'est plus défendu. Il est signalé au comité et n'est pas modifié.
- **Anti-doublon.** Une vue baissière sur SPY, HYG ou le VIX doublerait le facteur SPY/HYG et le pari invalidé. Une vue haussière sur VIXM contredirait trois paris du livre. Un pari relatif ou de queue est exclu par les règles.
- **KMLM est un problème de données, pas d'investissement.** Le signal de tendance du modèle sur KMLM (−0,50 au scanner) lit un prix non ajusté. La ligne est détenue (0,29 %). Ce point est renvoyé à l'équipe données et au comité ; aucune action de portefeuille n'en découle.

## Désaccords

- **Couvrir ou non.** La contre-thèse baissière voit une protection bon marché face à des catalyseurs datés du jour : frappes à Cuba, puces jusqu'à −4 %, réserve stratégique de pétrole au plus bas (News du dossier). Le statu quo répond que ni la volatilité actions ni le crédit n'ont bougé en clôture. Le desk tranche pour le statu quo, faute d'un véhicule qui ne double pas le livre, et remonte la concentration au comité.
- **Le MOVE.** Il prend +7,56 pts sur la séance, à 90,29 (63e percentile), alors que la volatilité actions baisse. Pour la contre-thèse baissière, c'est un premier signal. Pour le statu quo, c'est une séance de fin d'année peu liquide. Il n'y a pas de proposition : sur une seule séance, rien ne permet de dire qu'un MOVE durablement plus haut est PLUS probable que l'histoire. Le point est à suivre aux prochaines séances.
- **Preuve sur KMLM.** Le recoupement avec les fonds voisins et le document de l'émetteur donne une forte présomption de non-ajustement, pas une preuve dans le code de collecte.

## Rien de neuf (5 lignes)

1. Paris SPY au-dessus de −4 % et VIXM négatif : du bon côté, invalidations loin (VIX à 15,91 contre 30).
2. Pas de nouvelle note Cboe ni de recherche volatilité de moins de 72 h exploitable (247 Wall St, 25/12, titre seul).
3. Maisons : seule J.P. Morgan AM (19/10, DBMF +0,5), hors du champ de la volatilité.
4. Modèle : seule la ligne VNQ (portée par la tendance) dans why.csv, sans lien avec la protection.
5. Veille baissière maintenue. Elle sera abandonnée si le VIX reste sous 20 et l'OAS HY sous 3,65 à la mi-janvier : c'est le cas aujourd'hui.

## Propositions

Aucune. Tout pari de volatilité ou de baisse doublait une exposition déjà portée, et le MOVE ne repose que sur une séance.

```yaml
proposals: []
```

## Signalements au comité (sans modification)

- Pari `volatility-tail-strategist` VIX > 20 au 15/01 : invalidé selon ses deux conditions.
- KMLM : série non ajustée de la distribution du 22/12 (1,449543 $, et non 1,084 $). La tendance du modèle sur KMLM est faussée tant que la série n'est pas ajustée.
- Concentration du livre sur le scénario calme : inchangée depuis le 23/12.

## Sources

- 247 Wall St, 25/12/2026 (titre seul) : https://247wallst.com/investing/2026/12/25/the-vix-just-fell-59-in-five-weeks-the-biggest-five-week-drop-on-weekly-closes-since-1990/
- KraneShares, « Distribution Report… December 2026 », as of 22/12/2026 (au-delà des 72 h, document de l'émetteur, retenu pour le seul point KMLM) : https://kraneshares.com/resources/2026_12_30_kraneshares_cap_gain.pdf
