# SYNTHÈSE — Desk « Actions par zone » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Membre présent : `europe-analyst` (seul). Les chiffres renvoient au dossier `dossier-actions-par-zone.md` et au PV `pv-actions-par-zone.md`. Aucun tableau n'est recopié.*

## Données

Le dossier signale des clôtures à jour. Deux fichiers ont été ouverts pour un seul point chacun. La note calculée `docs/research/desk/europe-analyst.md` (29/12, 17:10 UTC) donne le niveau du jour de l'Euro Stoxx 50, sans la date de la clôture. La série `SX5E` de `snapshot/live/data.parquet` sert à dater le franchissement du seuil 6 154. Le magasin n'a pas de séance européenne le 24/12.

## Le fait du jour : invalidation du pari de queue VGK confirmée

Le pari « VGK perd plus de 6 % d'ici le 28/01 » (`europe-analyst`, 17/12, p = 0,20, naïve 0,08) prévoyait une invalidation si l'Euro Stoxx 50 clôturait au-dessus de 6 154. **C'est arrivé le lundi 21/12/2026, avec une clôture à 6 160,26.** L'indice n'est jamais repassé sous le seuil depuis, et il est à 6 296,88 le 29/12. Le 17/12, jour du pari, il clôturait à 6 051,28 : le seuil n'était pas franchi à la création. La lecture « paraît franchie » du 23/12 devient donc un fait daté. Le comité tranche ; le pari n'est pas modifié.

## Accords

- **L'écart entre l'indice et l'ETF vient de l'euro.** L'Euro Stoxx 50 gagne 282 points sur un mois quand VGK perd 1,4 %. L'EUR/USD est à 1,06 (−0,03 sur un mois, −0,5 % le 29/12). Les deux contre-thèses partent de ce constat.
- **La prémisse « BCE qui monte, donc actions en baisse » ne tient pas.** Le taux de dépôt est à 2,75 %, et les actions en euros ont monté. L'inflation se détend (HICP +3,7 % en novembre, contre +4,0 % ; cœur +2,4 %, contre +2,6 %).
- **La sous-pondération de VGK par le modèle n'est pas un appui.** Elle repose à 77 % sur value, dont l'IC hebdomadaire sur actions est négatif (−0,023).
- **Anti-doublon.** Le pari du 18/11 (VGK positif au 17/02) porte déjà l'exposition européenne du desk. Une nouvelle ligne VGK ou Euro Stoxx 50 la doublerait.

## Désaccords

- **L'euro.** Pour la contre-thèse baissière, la faiblesse de l'euro suffit à faire perdre VGK même si l'indice tient. Le statu quo répond que la seule série pariable serait l'euro lui-même. Elle relève du desk des changes, et un pari baissier irait avec le modèle (euro négatif, accord 67 %) et avec la seule maison publiée (−1) : ce serait le consensus.
- **La valorisation.** L'indice est au 96e percentile sur cinq ans. La contre-thèse baissière y voit une fragilité. Le statu quo note qu'aucun catalyseur européen daté n'apparaît dans les News du desk, toutes tournées vers les puces et la Chine.
- **Le risque France.** L'écart OAT-Bund reste au percentile 100 sur cinq ans, mais la mesure est une moyenne mensuelle arrêtée au 01/11. Elle ne permet pas de dater un regain de tension en décembre.

## Ce que le desk retient

Le pari de queue reposait sur une décision BCE non vérifiée. Il a été invalidé en quatre séances : p = 0,20 contre une naïve de 0,08 surestimait la queue. Le pari du 18/11 est maintenu tel quel. À p = 0,55 contre une naïve de 0,69, il juge un VGK positif MOINS probable que l'histoire : c'est une vue baissière, qui n'entre pas dans les poids sous cette forme (sa probabilité ne dépasse pas 0,5 dans le sens baissier). Il n'y a pas de proposition nouvelle.

## Propositions

```yaml
proposals: []
market: "le dossier ne donne ni tarification OIS de la BCE ni volatilité implicite européenne ; l'Euro Stoxx 50 au 96e percentile sur 5 ans dit que le marché n'intègre pas de choc européen, et le desk n'a rien de daté pour le contredire"
houses: "partagées : Goldman Sachs −1 (16/11), Morgan Stanley +1 (16/11), UBS +0,5 (10/11), Amundi 0 (05/11) ; aucune nouvelle publication de moins de 72 h trouvée"
model: "VGK à 6,8 % (−2,2 pts contre le 60/40), porté à 77 % par value (IC actions −0,023) : signal faible ; euro négatif (accord 67 %), ce qui rend un pari baissier sur l'euro consensuel"
invalidation: "pari de queue VGK du 17/12 invalidé par la clôture de l'Euro Stoxx 50 du 21/12/2026 (6 160,26 > 6 154) ; statu quo du desk abandonné si l'EUR/USD dépasse 1,10 ou si la BCE publie une décision datée de fin de cycle"
```

## Signalements au comité (sans modification)

- Pari `europe-analyst` « VGK perd plus de 6 % d'ici le 28/01 » : invalidé par la clôture de l'Euro Stoxx 50 du 21/12/2026 (6 160,26), source `snapshot/live/data.parquet`, série `SX5E` (yahoo). La date n'est pas recoupée par une seconde source de presse.
- La note calculée Europe ne date pas ses niveaux. Il faudrait y ajouter la date de la dernière clôture, pour ne plus ouvrir le magasin.

## Sources

- Dépôt : `snapshot/live/data.parquet` (SX5E), `docs/research/desk/europe-analyst.md` (29/12, 17:10 UTC), bulletin (extraits du dossier).
- Recherche web : aucun article de moins de 72 h sur la clôture européenne du 29/12. Rien n'est cité.
