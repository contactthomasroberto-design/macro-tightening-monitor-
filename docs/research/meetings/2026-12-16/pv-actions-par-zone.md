# PV — Réunion « Actions par zone » — 16/12/2026

*Fonds modèle, portefeuille sur papier. Ce document n'est pas une recommandation d'investissement.*

- **Entrée** : [dossier-actions-par-zone.md](dossier-actions-par-zone.md), seule source interne. Les tableaux ne sont pas recopiés ici, on y renvoie par section.
- **Présent** : `us-equity-analyst`. Absents : `europe-analyst`, `japan-asia-analyst`, `emerging-markets-analyst` (leurs paris en cours ne sont pas discutés).
- **Qualité des données** : le dossier ne signale rien, toutes les clôtures sont à jour. Point suspect relevé en séance : une page Kalshi qui cite FRED donne une clôture du S&P 500 à 7 046,57 le 10/12, ce qui ne colle pas avec les autres sources. Le chiffre n'est pas utilisé.
- **Fichiers ouverts hors dossier**, chacun pour trancher un point précis : `docs/research/quant/models.md` (IC des familles value et trend, comme l'exige le fichier de rôle), `docs/dashboard/why.csv` (QUAL n'y figure pas) et `config/portfolio.yaml` (QUAL est bien dans l'univers).

## 1. Contre-thèses imposées (rédigées par le membre)

**Scénario baissier (100 mots).** Le S&P 500 a clôturé à 6 984,58 le 14/12 (−1,2 %), plus bas depuis le 20/11, déjà sous les 7 000 du pari du 18/11. L'activité américaine surprend à la baisse (−0,21, bulletin § 5 bis) : emplois, ventes au détail et consommation réelle sous leur tendance. La hausse ne tient qu'à Nvidia et Micron pendant que « la plupart du marché baisse » (news du desk). L'invalidation à 6 910 n'est qu'à environ 1,1 %. Si le crédit suit, le pari à −8 % cesse d'être une queue : il faut tout réduire.

**Statu quo, « rien ne change » (100 mots).** Le dossier n'apporte presque rien de neuf depuis le 15/12. Le modèle reste sous-pondéré sur SPY, les maisons restent positives ou neutres (cf. « Ce que pense le modèle », « Maisons publiées »). Les trois paris US couvrent déjà le scénario central, la baisse modérée et la queue, tous au 15/01 : une nouvelle proposition sur SPY doublerait un risque déjà porté. Le rebond tech des dernières 24 h compense le 14/12 sans rien changer. Ajouter un pari serait de l'activité pour l'activité : mieux vaut ne rien proposer.

## 2. Position du membre (`us-equity-analyst`)

Je ne propose pas de quatrième pari directionnel sur SPY, et sur ce point je rejoins la contre-thèse du statu quo. Les trois paris en cours (cf. « Paris en cours du desk ») ont la même échéance et le même sous-jacent : en ajouter un concentrerait le risque sans rien nous apprendre. Je prends acte de deux faits datés. Le S&P 500 a clôturé à 6 984,58 le 14/12 ([La Nacion/AP, 14/12/2026](https://www.lanacion.com.ar/usa/how-major-us-stock-indexes-fared-monday-12142026-nid14122026/)). C'est sa plus basse clôture depuis le 20/11 ([Finviz, 14/12/2026](https://finviz.com/news/433394/dow-extends-losing-streak-as-tech-rally-fades)). Le pari du 18/11 (au-dessus de 7 000) est donc perdant à ce jour, et celui du 15/12 reste à environ 1,1 % de son invalidation à 6 910. Je n'ai trouvé aucune clôture datée du 15/12/2026.

Il y a en revanche un point neuf sur la composition du marché.
- **Ce que dit le modèle.** Sa sous-pondération de SPY repose à 45 % sur la famille value. Or, d'après `docs/research/quant/models.md`, value a un IC négatif sur tout l'historique (−0,019, t −2,41) et négatif à l'intérieur de la poche actions (−0,022). Trend, l'autre moteur, a un IC positif sur l'historique mais négatif sur 13 semaines (−0,044). Le signal qui porte la sous-pondération est donc le plus faible du modèle.
- **Les données macro.** Les surprises d'inflation américaines retombent de +0,62 à +0,16 en un mois : énergie, prix à la production et moyenne tronquée sont sous leur tendance. Pendant ce temps, l'activité reste sous la sienne (bulletin § 5 bis).
- **Le marché.** La hausse est étroite : le jour, Nvidia et Micron mènent pendant que la majorité des titres recule (news du desk).

Ce mélange de données faibles, d'un marché étroit et d'un choc sur le thème IA plaide pour un pari **relatif** : la qualité (QUAL) contre le marché pondéré par les capitalisations (SPY). Le pari est neutre sur le niveau du marché, ce qui répond aussi à l'alerte de consensus. Merrill CIO est à +1 sur QUAL (09/11). Aucune maison du dossier n'est explicitement contre. QUAL n'apparaît pas dans why.csv : le modèle n'a pas de position sur ce facteur.

Les preuves restent minces : je n'ai aucune donnée de prix sur l'écart entre la qualité et le marché, ni de volatilité implicite. Ma conviction est donc modeste, juste au-dessus de 0,5.

## 3. Tour de critique (auto-critique face aux contre-thèses, 150 mots au plus)

- **Face au scénario baissier.** Mes trois paris US penchent déjà défensifs (toutes les probabilités sont sous la probabilité naïve). Si le scénario baissier se réalise, QUAL ne protège pas forcément : le facteur détient aussi de grandes valeurs technologiques exposées au thème IA, et je n'ai pas vérifié sa composition. Le pari relatif peut perdre des deux côtés.
- **Face au statu quo.** La contre-thèse est solide. Le seul élément nouveau est un constat sur la composition du marché, appuyé sur une seule dépêche et sur l'IC du modèle, pas sur un prix. Je retiens donc une probabilité basse et une invalidation serrée.
- **Ce que je n'ai pas.** Je n'ai ni la clôture du 15/12 ni l'historique de QUAL contre SPY. Si les données du dépôt montrent que QUAL fait moins bien que SPY dans les replis récents, je retire la proposition.

## 4. Décisions

Aucune. Les paris, les décisions, les paramètres et la configuration sont inchangés. Une proposition est transmise au comité dans [synthese-actions-par-zone.md](synthese-actions-par-zone.md). Aucune fiche de `docs/research/postmortems/upcoming/` ne concerne le membre.
