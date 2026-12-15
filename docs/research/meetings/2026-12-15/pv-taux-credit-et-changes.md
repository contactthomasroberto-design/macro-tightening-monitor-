# Procès-verbal — Desk Taux, crédit et changes — 15/12/2026, 19h

*Portefeuille modèle sur papier, aucune recommandation. Présents : `rates-credit-analyst` (responsable), `high-yield-credit-analyst` (à l'ordre du jour), `fx-strategist`. Absent : `em-debt-analyst` (listé au dossier, non convoqué). Rôles contraires imposés (STANDARDS, « Limites de l'équipe ») : `fx-strategist` défend le scénario baissier pour le risque (élargissement des spreads), `high-yield-credit-analyst` le statu quo, quelle que soit leur conviction.*

*Recherches web : 3 au total (1 par membre). Aucune source datée de moins de 72 h n'a pu être vérifiée ; les articles trouvés (04/12 au 11/12) sont cités comme contexte « hors fenêtre », jamais comme chiffre d'appui. Tous les chiffres sans lien viennent du dépôt (dossier du desk, docs/research/macro/latest.md, snapshot/live/data.parquet).*

## 1. Positions

### `rates-credit-analyst` (libre) — « Portage court oui, crédit non payé »

- La Fed a monté de 25 pb le 9/12 (borne haute 4,25) ; le SOFR a pris 23 pb en une semaine (4,14 au 14/12). Le 2 ans (4,74 au 11/12) n'a pris que 1 pb sur un mois : le marché croit à la suite mais ne la sur-intègre pas. Une source de seconde main (Stocktwits, « The Weekly Spread », semaine au 11/12, date exacte non vérifiée) cite CME FedWatch à 83 % pour une hausse en janvier ; à confirmer, je ne l'utilise pas comme chiffre d'appui.
- La courbe s'aplatit (10-2 ans 0,14, percentile 16 sur 20 ans) et le 10 ans baisse (−10 pb sur un mois) : Brent −14,9 % sur un mois, point mort 10 ans −16 pb, emplois non agricoles −6 k en novembre. C'est un marché qui commence à acheter le ralentissement.
- Taux réel 10 ans 2,79 (percentile 99, z +2,0) : le niveau de rendement réel offert est exceptionnel, ce qui soutient le portage court (mes paris SHY > +0,25 % au 15/01, p=0,58 contre naïve 0,36).
- Crédit : OAS IG 1,01 (percentile 92 sur 3 ans), HY 3,85 (percentile 98 sur 3 ans, +62 pb sur un mois). Attention à la fenêtre : la série ICE BofA du dépôt ne remonte qu'à 2023. Sur 20 ans, Baa − 10 ans est au percentile 8 et le spread GZ au percentile 12 : le crédit reste cher dans l'histoire longue. L'élargissement récent ne rémunère donc pas encore un cycle de défauts.
- Adjudications : la dernière publiée (10 ans du 07/10 à 5,30 %, indirects 78 % contre 66 % en moyenne) ne montre pas de grève acheteuse ; donnée vieille de deux mois.
- Signaux : la famille carry (IC 52 sem. 0,079, t 1,2) est la seule à l'appui ; macro (IC 13 sem. −0,115) et régime (IC 52 sem. −0,022) ne suffisent pas seuls.
- Ce qui me ferait changer d'avis : 2 ans au-dessus de 5,05 % (invalidation SHY) ou OAS IG sous 0,90.
- Question au quant : peut-on étendre l'historique d'OAS au-delà de 2023 (séries ICE plus longues ou proxy Baa) pour que les percentiles « 98 » ne soient plus lus sur 3 ans ?

### `high-yield-credit-analyst` (rôle imposé : statu quo) — « Rien ne change d'ici fin janvier »

- HYG : −0,6 % sur un mois, +0,1 % sur 12 mois, −2,9 % du plus haut, vol 3 mois 4,1 % : l'élargissement de 62 pb n'a coûté que 0,6 % grâce au portage. Le portage reste l'amortisseur.
- Base historique (10 ans, calcul sur le dépôt) : HYG positif à 26 séances dans 66,5 % des cas ; perte de plus de 2 % dans 8 %. Après un mois où l'OAS HY a pris au moins 50 pb, HYG a été positif dans 69 % des cas et a surperformé LQD dans 72 % des cas, mais sur 36 observations seulement, toutes depuis 2023 : indice faible, mais il va contre l'idée d'une poursuite mécanique.
- Ce qui rend le statu quo crédible : stress financier St. Louis −0,45 (percentile 38), NFCI −0,42 (percentile 59), probabilité de récession EBP 17 % (percentile 53), prime de risque excédentaire −0,07 : les mesures larges ne sont pas en crise. Inscriptions au chômage 193 000. Le marché du travail plie (−6 k emplois) mais ne casse pas.
- La dégradation est concentrée sur le CCC (contexte hors fenêtre : Advisor Perspectives, 04/12/2026, CCC +256 pb depuis le 21/09 contre +72 pb pour le BB ; Vanguard, 10/11, épisode « idiosyncratique ») : la queue souffre, l'indice tient.
- Fin d'année : liquidité faible, émissions rares ; l'offre ne pèse pas d'ici janvier.
- Maisons : Goldman (16/11) HYG −1, Morgan Stanley (16/11) crédit en poids neutre. Modèle : HYG « negative » mais accord de 40 % seulement, carry +0,5, macro +0,4 ; la note du desk propose même long HY / short IG.
- Ce qui me ferait changer d'avis : OAS HY au-dessus de 4,20 (plus haut de la série depuis 2023 : 4,61, avril 2025) ou HY − IG au-dessus de 3,00.
- Question au quant : le scénario « HYG > 0 au 22/01 » à 0,70 n'est qu'à +3,5 points de la naïve ; confirmez-vous que la règle des 5 points l'exclut ?

### `fx-strategist` (rôle imposé : baissier, élargissement des spreads) — « Le dollar fort et le yen à 162 resserrent le crédit »

- DXY 105,87 (+2,4 % sur un mois, percentile 5 ans 83 %), dollar large au percentile 89 : un dollar qui monte avec des taux réels au percentile 99 durcit les conditions de financement mondiales, ce que les spreads ne reflètent qu'en partie.
- USD/JPY 161,91, percentile 5 ans 98 %, juste sous mon seuil de 162. La zone 162-163 est citée comme zone d'intervention (contexte hors fenêtre : Korea Times 09/12, investinglive début décembre ; intervention de juillet vers 163-164, chiffres contradictoires selon les sources). Une intervention ou une hausse de la BoJ (réunion attendue le 18/12, de seconde main) déclencherait un débouclage de portage en yen : historiquement l'un des catalyseurs de l'élargissement des spreads.
- Différentiel 2 ans US − Japon 2,94 (stable) : ce n'est plus le différentiel qui pousse USD/JPY, c'est le flux. Position spéculative yen quasi neutre (−644 contrats, percentile 91) : le marché n'est pas massivement court yen, un choc de couverture se propagerait donc plutôt via les portefeuilles de crédit financés en yen que via les futures.
- Élargissement : HY − IG à 2,84 (percentile 97 depuis 2023) +53 pb sur un mois ; il suffit d'un second choc (yen, Fed de janvier) pour passer 4,20 sur le HY.
- Sur 20 ans, le crédit reste cher (Baa − 10 ans percentile 8) : la marge d'élargissement est large.
- Maisons : Goldman (16/11) attend un élargissement et un HY en sous-performance ; Morgan Stanley (16/11) voit le yen à 162 et le DXY à 105, déjà atteints.
- Ce qui me ferait changer d'avis : USD/JPY sous 158 sans intervention avec OAS HY sous 3,60.
- Question au quant : la corrélation 3 mois entre FXY et l'OAS HY a-t-elle changé de signe en 2026 ?

## 2. Critique croisée (un tour)

**`rates-credit-analyst` → les deux** : le statu quo s'appuie sur une base conditionnelle de 36 points, tous depuis 2023, une seule phase de marché ; elle ne vaut pas plus que la naïve de 10 ans. Le scénario baissier dépend d'un catalyseur yen qui n'a pas d'effet mesuré dans le dépôt sur les spreads : c'est une histoire, pas une donnée. Et le pari ouvert de `fx-strategist` (USD/JPY < 162 à 0,65 contre naïve 0,69) est déjà légèrement moins favorable au yen que l'histoire : il ne peut pas en même temps défendre un rebond brutal du yen sans réviser ce pari.

**`high-yield-credit-analyst` → `fx-strategist`** : en juillet-août 2026, autour de l'intervention, l'OAS HY est resté entre 2,60 et 2,87 (dépôt) : le choc yen n'a pas fait sauter le crédit. Le plus haut depuis 2023 (4,61) date d'avril 2025, pas d'un épisode yen. Le dollar fort est aussi un signal de croissance américaine relative. Le choc yen est une queue, pas le scénario central.

**`fx-strategist` → `high-yield-credit-analyst`** : le portage a amorti 62 pb ; il n'amortira pas 60 pb de plus d'ici janvier (le dépôt n'a pas la duration de HYG ; l'ordre de grandeur reste une perte). Le CCC ouvre habituellement la marche, il ne reste pas « idiosyncratique » longtemps. Et la Fed monte encore : votre statu quo suppose qu'elle s'arrête.

**`rates-credit-analyst` (réponse)** : point commun aux deux rôles : la relative HY contre IG est moins exposée à la durée et au portage que la directionnelle. C'est là que le desk a une opinion mesurable.

## 3. Points notés

- Anomalie de donnée : le calendrier officiel (docs/research/macro/latest.md, section 7) affiche un « communiqué du FOMC » chaque jour du 15/12 au 29/12 ; à signaler à l'ingénierie (docs/engineering/bugs.md, non modifié par ce desk).
- Percentiles d'OAS ICE BofA calculés sur 3 ans seulement : ne pas les lire comme des extrêmes historiques.
- Aucun pari, aucune décision, aucun paramètre modifié.
