# PV — Réunion de desk « Taux, crédit et changes » — 29/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Entrée : `dossier-taux-credit-et-changes.md` (tableaux non recopiés, y renvoyer). Présents : `rates-credit-analyst` (rédige, rôle imposé : statu quo), `fx-strategist` (rôle imposé : scénario baissier).*

**Contrôle UUP (gel du comité).** Série non rétro-ajustée : le 21/12, UUP −2,62 % (30,49 → 29,69) contre DXY −0,12 % (106,29 → 106,16) dans `snapshot/live/data.parquet`. Le détachement Invesco reste dans la série ; UUP reste gelé.

## Position 1 — `rates-credit-analyst` (statu quo)

Rien dans ce dossier ne justifie un nouveau pari ; la tâche du jour est de dater les invalidations sur la dernière clôture du dépôt.

- **Front court.** DGS2 à 4,85 % à la clôture du 24/12, dernière datée (FRED sans 28-29/12) : 20 pb sous l'invalidation de mon pari SHY (5,05 %). SHY 81,12 au 29/12 contre 81,23 au 15/12, soit −0,14 % au cours, du mauvais côté du +0,25 % visé. La Fed (borne haute 4,25) et le SOFR (4,22) n'ont pas bougé depuis une semaine.
- **10 ans.** DGS10 5,04 % au 24/12 ; la décision IEF du 15/12 n'est pas invalidée à cette date (seuil 5,05 %), mais elle n'est plus qu'à 1 pb. Les news du dossier (Bloomberg, MarketWatch, 24 h) parlent de Treasuries en baisse sur des craintes budgétaires et d'adjudications faibles : le seuil a pu être touché hors du dépôt, je le signale. IEF 90,50 au 29/12, −1,45 % au cours depuis le 15/12.
- **Crédit.** OAS HY 3,52 au 28/12 (−13 pb sur la semaine), loin de 4,20 ; OAS IG 0,96, toujours à 6 pb du seuil de 0,90 de mon pari LQD. LQD 102,73 au 29/12 (du côté de l'énoncé). HY − IG calculé sur le 28/12 : 2,56, loin de 3,00. Stress St. Louis −0,24 au 18/12 (hebdomadaire, sous 0). Baa − 10 ans 1,58 au 23/12 (percentile 7 sur 20 ans) : pas de stress large.
- **Taux réel.** 2,87 % au 24/12, percentile 99 : le portage court reste rémunéré, c'est l'argument du statu quo.
- **Web.** Deux recherches, rien de moins de 72 h : Kalkine (24/12, https://kalkine.com/news/general-news/is-the-10-year-treasury-yield-stuck-near-503-after-a-quiet-christmas-eve) et l'aperçu de l'adjudication 2 ans du 28/12 (https://kalkine.com/news/general-news/what-does-a-usd-69-billion-2-year-treasury-auction-say-about-rate-demand), plus de 72 h, de seconde main et sans résultat. Non retenus comme chiffre d'appui.

Conclusion : `proposals: []`. Tout véhicule taux ou crédit double SHY, IEF, LQD ou l'OAS HY. La règle du 17/12 (pas de nouveau pari sur le facteur crédit et front court) tient.

## Position 2 — `fx-strategist` (scénario baissier)

Le scénario baissier gagne du terrain, et mon propre pari en fait les frais.

- **USD/JPY.** 162,72 au 29/12 dans le dépôt (le point du 29/12 est peut-être intrajournalier ; UUP 29,8751 suggère un cours en séance), contre 161,91 à la clôture du 28/12. Mon pari « USD/JPY sous 162 au 15/01 » (p=0,65, naïve 0,69) est **du mauvais côté** au dernier point et du bon côté de 9 pips à la dernière clôture complète. Bloomberg (24 h, dossier) : le yen au plus bas depuis juillet sur un marché de fêtes peu liquide.
- **Intervention.** Rien de daté à moins de 72 h. Al Jazeera (16/12, https://www.aljazeera.com/economy/2026/12/16/japans-yen-continues-slide-nearing-low-that-triggered-intervention) et NPR (03/08, https://npr.org/2026/08/03/g-s1-136866/us-dollar-japanese-yen-market-interventions) rappellent l'intervention conjointe de fin juillet au-dessus de 163, mais ces sources ont plus de 72 h. La zone 162-163 est donc la zone de danger, pas un niveau officiel.
- **Dollar.** DXY 106,66 au 29/12, +2,5 % sur un mois ; mon pari DXY > 106,0 est du bon côté, à 1,66 point de son invalidation (105,0). EUR/USD 1,06, −3,0 % sur un mois.
- **Baissier.** Frappes américaines sur Cuba, demande de valeurs refuges dollar (Reuters, 24 h), Treasuries en baisse sur des craintes budgétaires (Bloomberg, 24 h). Un dollar fort et des taux longs en hausse resserrent les conditions, mais le VIX est à 15,67 et l'OAS HY se resserre : le marché ne valide pas encore le scénario.
- **Portage.** Selon quant/models.md, l'IC 52 semaines du portage devises est de 0,144, contre 0,008 pour la tendance. L'écart de taux soutient USD/JPY, à l'encontre de mon pari.

Conclusion : aucune proposition. Un pari yen double USD/JPY, un pari euro ou dollar double le DXY, et UUP est gelé. Je ne retire pas le pari : sa probabilité baisse, mais le comité ne la modifie pas ce soir.

## Critique croisée

**`rates-credit-analyst` → `fx-strategist`.** Tu dis « mauvais côté », mais la règle veut une clôture datée. Le dernier point complet est 161,91 (28/12). Le 162,72 du 29/12 n'est pas une clôture confirmée. Et ton abandon de thèse dit « durablement au-dessus de 162 » : une séance ne suffit pas. Ton scénario baissier est un pari dollar et yen, qui double le livre.

**`fx-strategist` → `rates-credit-analyst`.** Ton statu quo repose sur un 10 ans au 24/12 à 1 pb du seuil IEF, alors que les news de 24 h décrivent une baisse des Treasuries. « Non invalidé » veut seulement dire non mesuré. Ton pari SHY et la décision IEF que tu suis vont contre une hausse des taux, et tous deux sont du mauvais côté au cours. C'est une seule vue sur la duration, pas trois.
