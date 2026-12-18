# Synthèse — Desk « Taux, crédit et changes » — 18/12/2026 (fonds modèle sur papier, aucune recommandation)

*Rédigée par `rates-credit-analyst`. Débat complet : `pv-taux-credit-et-changes.md`. Chiffres : dossier du jour, on y renvoie pour les tableaux.*

## ETF en alerte

FLOT, IGOV, SHY, STIP et BIL ne bougent pas sur le marché : ce sont des détachements de distribution iShares de fin d'année. IGOV −3,46 % contre BWX −0,17 %, STIP −0,37 % contre VTIP +0,14 %, FLOT −0,34 % contre SRLN +0,04 %. SHY suit le même schéma que tous les iShares du jour. BIL (+0,04 %) est sans portée économique, cote à recouper par la qualité des données.

## Le fait du jour : le crédit se resserre, et c'est réel

OAS IG −4 pb à 0,99 et OAS HY −18 pb à 3,71 (ICE BofA, 17/12), avec un VIX en baisse de 2,16 pt et une BoE inchangée. Ce sont des indices de spreads, non touchés par les détachements d'ETF. Attention aux dates : les OAS sont au 17/12, les ETF au 18/12.

## Accords

1. Le resserrement est réel pour la séance. Sur la semaine (−5 pb) et le mois (+24 pb), l'élargissement n'est pas effacé.
2. Sur 20 ans, le crédit n'est pas tendu : Baa − 10 ans 1,65 (16/12, percentile 11), GZ 1,08 (01/11, mensuel). Les percentiles élevés de l'OAS HY et de HY − IG ne couvrent que trois ans.
3. Les paris ouverts s'éloignent de leurs invalidations côté crédit. HY − IG à 2,72 est à 28 pb du seuil de 3,00, contre 14 pb le 16/12, et l'OAS HY à 3,71 est sous 4,20. Côté changes, USD/JPY à 161,65 (18/12) est sous 162 après la hausse de la BoJ à 1,5 % (news du desk, 18/12).
4. Personne ne peut proposer sans doubler une exposition. Le crédit et le front court sont portés par trois paris de `rates-credit-analyst` (OAS HY < 4,20, LQD négatif, SHY). Le dollar est porté par deux paris de `fx-strategist` (USD/JPY < 162, DXY > 106). La duration est portée par la décision IEF du comité du 15/12.

## Désaccords

- **Tendance du crédit.** `high-yield-credit-analyst` voit un rebond de fin d'année en liquidité mince, contre un EBP en hausse (z +1,6, 01/11), une Fed restrictive et Micron décevant. `rates-credit-analyst` y voit un retour de l'appétit pour le risque, sans stress large (stress St. Louis −0,22, au 11/12 : un hebdomadaire face à un quotidien). Ce désaccord n'est pas tranché. Il est déjà dans le livre via le pari OAS HY < 4,20, qui est un pari baissier.
- **Canal changes → crédit.** `fx-strategist` le juge faible : l'intervention de l'été n'a pas bougé l'OAS HY. `high-yield-credit-analyst` cite le dollar fort comme vent contraire. Les données du jour ne tranchent pas.

## Points de vigilance (aucun pari modifié)

- **LQD négatif au 22/01.** Le pari s'invalide si le 10 ans passe sous 4,70 %. Il est à 4,90 % (16/12). Selon Bloomberg (16/12), des options parient sur ce niveau ([lien](https://news.bgov.com/banking-law/bond-traders-bet-big-on-december-rally-slashing-10-year-yields)). C'est le pari le plus exposé.
- **SHY > +0,25 %.** S'il est noté sur le cours, le détachement du jour lui coûte d'office. Question à l'équipe quant et à la qualité des données : le score se fait-il en rendement total ?
- **DXY > 106.** Le pari est à 0,55 pour une naïve de 0,64 : il est baissier sur le dollar et compense en partie la ligne UUP du livre (8 %). Le comité doit le savoir.

## Propositions

Aucune. Candidats écartés pour doublon : HYG ou OAS HY (pari OAS HY < 4,20), FXY (USD/JPY < 162), FXE et FXF (DXY > 106), TLT et IEF (décision IEF du 15/12, LQD) ; IGOV, FLOT, STIP ont des cours faussés par les détachements.

```yaml
proposals: []   # aucune : chaque candidat double un pari ouvert ou une décision du comité
```

## Consensus

Pas d'alerte au contrôle du 17/12 et aucune proposition aujourd'hui : rien à ajouter au consensus.
