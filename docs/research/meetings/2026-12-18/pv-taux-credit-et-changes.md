# Procès-verbal — Desk « Taux, crédit et changes » — 18/12/2026 (fonds modèle sur papier, aucune recommandation)

Présents : `rates-credit-analyst` (préside, rédige la synthèse), `high-yield-credit-analyst` (rôle imposé : scénario baissier), `fx-strategist` (rôle imposé : statu quo). `em-debt-analyst`, inscrit au dossier, n'est pas convoqué. Entrée unique : `dossier-taux-credit-et-changes.md` ; les tableaux n'y sont pas recopiés, on y renvoie. Seul fichier ouvert en plus : `docs/dashboard/scan_universe.csv` (colonne d1), pour les jumeaux d'ETF.

## 0. ETF en alerte : contrôle des jumeaux (leçon du 17/12)

Détachement de distribution iShares de fin d'année, pas un mouvement de marché : IGOV −3,46 % contre BWX (SPDR) −0,17 %, STIP −0,37 % contre VTIP (Vanguard) +0,14 %, FLOT −0,34 % contre SRLN (SPDR) +0,04 % et BKLN (Invesco) −0,02 %. SHY −0,33 % n'a pas de jumeau 1-3 ans d'un autre émetteur dans le fichier, mais le même jour tous les fonds iShares baissent et leurs voisins d'autres émetteurs montent (AGG −0,29 % / BND +0,12 %, LQD −0,18 % / VCIT +0,24 %, HYG −0,27 % / JNK +0,36 %). BIL (SPDR, +0,04 %, sans jumeau dans le fichier) : le z de +3,3 vient d'une volatilité minuscule, quelques jours de portage au SOFR ; aucune portée économique, cote à recouper par la qualité des données. Aucune thèse n'est tirée de ces cinq lignes.

## 1. Positions

### `rates-credit-analyst` — lecture centrale

Le mouvement du jour est le crédit, et il est réel : l'OAS IG perd 4 pb à 0,99 et l'OAS HY 18 pb à 3,71 (séries ICE BofA du 17/12). Le contexte va dans le même sens : VIX à 18,22 (−2,16 pt, 18/12), titre Bloomberg « Dollar Softens and Risk Appetite Returns » dans les news du desk, BoE inchangée. Ce n'est pas un artefact d'ETF : les OAS sont des indices de spreads, pas des cours de fonds.

Je relis d'abord mes thèses ouvertes (leçon du 16/12). Le pari « OAS HY sous 4,20 au 15/01 » (p=0,60, naïve 0,86) est un pari baissier sur le crédit (leçon du 17/12). Avec l'OAS à 3,71, il est 49 pb du bon côté du seuil. HY − IG revient à 2,72 (note calculée du jour), soit 28 pb sous l'invalidation à 3,00, contre 14 pb le 16/12. Le stress St. Louis à −0,22 date du 11/12 : c'est une mesure hebdomadaire que j'oppose à un OAS quotidien, et je le dis.

Sur 20 ans, le crédit n'est pas cher au sens extrême : Baa − 10 ans à 1,65 (16/12, percentile 11) et GZ à 1,08 (01/11, mensuel, percentile 12). Le percentile 96 de l'OAS HY ne couvre que trois ans (leçon du 15/12).

Les taux sont le point fragile. Le pari « LQD négatif au 22/01 » s'invalide si le 10 ans passe sous 4,70 %. Il est à 4,90 % (16/12, daté de deux jours avant le DXY). Selon Bloomberg du 16/12, des achats d'options parient sur un 10 ans sous 4,7 % ([bgov, 16/12/2026](https://news.bgov.com/banking-law/bond-traders-bet-big-on-december-rally-slashing-10-year-yields)). Le pari SHY est loin de l'invalidation (2 ans à 4,71 %, 16/12, contre 5,05 %).

Conclusion : j'ai trois paris ouverts sur le facteur « crédit qui s'élargit + front court ». Ma règle du 17/12 interdit tout nouveau pari sur ce facteur tant que l'un d'eux n'est ni noté ni invalidé. Je ne propose rien.

Une recherche web, une seule source de moins de 72 h.

### `high-yield-credit-analyst` — scénario baissier (rôle imposé)

Un resserrement de 18 pb en une séance, à la mi-décembre, ne vaut pas un retournement. Sur la semaine, l'OAS HY ne recule que de 5 pb, et il gagne 24 pb sur le mois. Les liquidités de fin d'année sont minces, et un z de −3,1 sur une fenêtre ouverte en 2023 mesure surtout la rareté d'une séance pareille dans un marché qui s'élargissait. Le catalyseur positif est fragile. Les news du jour sont négatives sur le risque : Micron décevant et futures en baisse (Yahoo Finance), signaux restrictifs de la Fed et dollar fort (Reuters). La Fed a monté sa borne haute de 25 pb sur le mois, à 4,25.

HY − IG reste au percentile 97 sur trois ans (2,72). L'EBP remonte de 19 pb sur le mois (z +1,6, sur 5 ans) et la probabilité de récession EBP de 5 points, à 17 % (01/11, mensuel). Le modèle est **negative** sur HYG et Goldman Sachs (16/11) est à HYG −1.

Mes deux recherches web ne donnent aucune source datée de moins de 72 h sur les spreads ou les CCC. Les articles sur la détresse des CCC datent de septembre-novembre ou ne sont pas datés : je ne les cite pas comme chiffre d'appui.

Je reconnais que je ne peux rien proposer qui ne double pas l'exposition. Un « HYG sous X » ou un « OAS HY au-dessus de Y » porte exactement le facteur des trois paris de `rates-credit-analyst`, et le pari OAS HY < 4,20 en particulier. Ma thèse est donc portée par le livre existant. Ma thèse du 15/12 (« le portage amortit l'élargissement ») tient toujours : OAS HY 3,71, sous l'abandon à 4,20, et HY − IG 2,72, sous 3,00.

### `fx-strategist` — statu quo (rôle imposé)

La BoJ a eu lieu : selon les news du desk, elle relève son taux à 1,5 % (PrimeXBT, Yahoo Finance, 18/12). Le taux au jour le jour du bulletin (1,23, 16/12) est antérieur à la décision. USD/JPY recule de 0,3 % à 161,65 (18/12). Mon pari « USD/JPY sous 162 au 15/01 » (p=0,65, naïve 0,69) repasse du bon côté au spot, 35 pips sous le seuil. C'est le réexamen promis le 16/12. Je le garde tel quel. Ma probabilité, sous la naïve, dit que je juge le maintien sous 162 un peu MOINS probable que l'histoire. Ce n'est pas un pari sur un rebond du yen, et je ne plaide pas un rebond (leçon du 15/12).

Le statu quo se défend par le portage, seule famille utile en devises (IC 52 semaines 0,144 contre 0,008 pour la tendance). L'écart 2 ans États-Unis − Japon reste à 2,89. Une hausse de 25 pb anticipée ne le renverse pas, et UUP est porté à 24 % par le portage. DXY 106,31 (+0,2 %) au-dessus de 106,0. Mais mon pari « DXY au-dessus de 106,0 » est à 0,55 pour une naïve de 0,64. Il dit que le dollar a MOINS de chances que l'histoire de rester au-dessus, donc c'est un pari contre le dollar (leçon du 16/12). Je ne l'étiquette pas « statu quo ».

Je ne propose rien. FXY doublerait USD/JPY, et FXE ou FXF doubleraient le DXY (l'euro en fait l'essentiel) ; Commerzbank (13/11, FXE −1) et Morgan Stanley (16/11, FXY −1) sont du côté du modèle de toute façon.

Deux recherches web : aucune source de moins de 72 h sur la décision de la BoJ ni sur la réaction du yen. Les résultats précèdent la réunion ou sont anciens. Je m'appuie sur les news du dossier (24 h).

## 2. Critique croisée

**`rates-credit-analyst` à `high-yield-credit-analyst`** : ton argument sur la semaine (−5 pb) et le mois (+24 pb) est juste. Mais tu cites l'EBP et la probabilité de récession au 01/11 contre un OAS du 17/12 : c'est un mensuel face à un quotidien, dis-le. Le Baa − 10 ans sur 20 ans (percentile 11) contredit le « crédit tendu ». Ton scénario baissier existe déjà dans mon pari OAS HY < 4,20 sous sa naïve. Il est porté.

**`high-yield-credit-analyst` à `rates-credit-analyst`** : tu traites le resserrement comme « réel ». Il l'est pour la séance, pas forcément pour la tendance. Et attention aux dates : l'OAS est au 17/12, les ETF au 18/12. HYG à −0,27 % le 18/12 relève du détachement, pas d'un démenti. Autre point : ton pari SHY (+0,25 % au 15/01) est sans doute mesuré sur le cours. Si c'est le cas, le détachement du jour lui coûte d'office. À faire vérifier, sans toucher au pari.

**`fx-strategist` aux deux** : le dollar fort et la Fed restrictive pèsent sur le crédit, mais l'intervention de l'été n'a pas bougé l'OAS HY (2,60-2,87, ma leçon du 15/12). Le canal changes → spreads est faible : ne comptez pas le yen comme catalyseur de crédit.

**`rates-credit-analyst` à `fx-strategist`** : d'accord. Ton pari DXY sous sa naïve et la ligne longue UUP du livre (8 % de poids, modèle) se compensent en partie. Il faut le dire au comité.

## 3. Sources

- Bloomberg Government, « Bond Traders Bet on December Rally Slashing 10-Year Yields », 16/12/2026 — https://news.bgov.com/banking-law/bond-traders-bet-big-on-december-rally-slashing-10-year-yields
- News du desk (24 h) et maisons publiées : voir le dossier, sections « News du desk » et « Maisons publiées ».
- Jumeaux d'ETF : `docs/dashboard/scan_universe.csv`, colonne d1, 18/12/2026.
