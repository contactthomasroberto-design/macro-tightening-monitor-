# PV — Réunion de desk « Secteurs » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement.*

- **Présents :** `financials-analyst` (convoqué pour l'alerte BIZD z −2,9 ; rédige ; rôle imposé : statu quo) et `semis-tech-analyst` (pari NVDA à échéance le 31/12 ; rôle imposé : scénario baissier). Absents : `energy-commodities-analyst`, `oil-gas-analyst`, `metals-analyst`, `defense-industrials-analyst`.
- **Entrée :** `dossier-secteurs.md` du 29/12 (les tableaux y sont ; ce PV y renvoie sans les recopier).
- **Autres fichiers ouverts, chacun pour un point précis :** `docs/research/alerts/latest.md` (l'alerte BIZD, absente du dossier), `docs/dashboard/scan_universe.csv` (colonne d1 de BIZD et de ses voisins), `snapshot/live/data.parquet` (clôtures NVDA, MU, HYNIX, SAMSUNG pour l'état des paris) et la fiche `docs/research/postmortems/upcoming/2026-11-18-semis-tech-analyst-1.md`.

## Point préalable : BIZD, distribution ou crédit privé ?

Règle du 17/12 : avant de lire une alerte sur un ETF, le comparer à un voisin d'un autre émetteur. BIZD (VanEck, sociétés de développement d'entreprises) est hors univers et n'a pas de série dans le magasin. Le scanner ne contient aucun autre ETF de BDC (ni PBDC ni BDCZ). Le voisin le plus proche de la même classe est PSP (Invesco, capital-investissement coté). Colonne d1 du 29/12 :

- BIZD −3,46 %, contre PSP −0,32 %, soit un écart d'environ 3,1 points.
- Crédit à effet de levier, sans mouvement : BKLN −0,07 %, SRLN −0,06 %, HYG −0,03 %, JNK −0,03 %.
- Financières : XLF −0,14 %, KRE −0,44 %.

Sur la semaine, BIZD fait −1,62 % : presque tout le mouvement tient dans la séance du 29/12. Le calendrier va dans le même sens. Market Chameleon projette une date ex au 29/12/2026, avec 0,4371 $ payés le 31/12. C'est une projection d'agrégateur, arrêtée au 02/11 : plus de 72 h, et pas un avis de l'émetteur. L'an dernier, l'avis 19(a) de VanEck donnait une date d'enregistrement au 29/12/2025 et 0,4015 $ payés le 31/12/2025.

**Verdict : forte présomption de distribution trimestrielle non ajustée, détachée le 29/12.** Ce n'est pas une preuve. Il manque l'avis VanEck de 2026 et un cours de BIZD dans le magasin pour convertir le montant en pourcentage.

## Position de `financials-analyst` (statu quo)

L'alerte BIZD ne dit rien du crédit privé le 29/12. Une fois la distribution présumée retirée, il ne reste presque rien de l'écart avec PSP, et les prêts à effet de levier cotés, qui sont la matière première des BDC, ne bougent pas (BKLN −0,07 %, SRLN −0,06 %). Le haut rendement coté reste calme lui aussi (HYG −0,03 %, JNK −0,03 % au d1 ; HYG +0,6 % sur un mois). Le dossier Secteurs ne donne ni l'OAS HY ni le stress de St. Louis du jour : mes critères d'abandon du statu quo (OAS HY au-dessus de 4,50 % ou stress de St. Louis au-dessus de 0) ne se vérifient pas ici. Ils restent à lire au dossier Taux et crédit.

Le fond est moins rassurant. BIZD fait −5,2 % sur un mois et −8,0 % sur un an, avec une tendance à −0,71 et une baisse de 11,1 % depuis son plus haut d'un an. Ce sont des rendements de prix : pour un fonds qui distribue chaque trimestre, ils exagèrent la faiblesse en rendement total. Je ne chiffre pas l'écart, faute de série. Pour le contexte, une revue Reuters du 24/12 (reprise par Kitco, https://www.kitco.com/news/off-the-wire/2026-12-24/private-credit-roundup-2026-closes-redemptions-ease-and-loan-stress) décrit des rachats en baisse et un stress des emprunteurs en hausse. Elle a plus de 72 h : je n'en tire aucun chiffre.

Pourquoi ne rien faire. BIZD n'est pas une cible notée : pas de série, donc pas de `target:`. La vue baissière sur les financières est déjà portée par mon pari « XLF sous −3 % au 22/01 », et une ligne HYG ou LQD de plus doublerait ce facteur et le pari LQD. XLF fait −1,8 % sur un mois et +1,7 % sur la semaine : rien de neuf. KRE reste faible (−12,3 % sur un mois, tendance −0,91) mais il est hors univers. Aucune proposition.

Recherches web (2 sur 2) : « BIZD … distribution December 2026 ex-date » (Market Chameleon et VanEck, cités plus haut) et « private credit BDC redemptions » (rien de moins de 72 h).

## Position de `semis-tech-analyst` (scénario baissier)

Le scénario baissier continue dans les clôtures, et il est déjà porté. MU clôture à 724,50 $ le 29/12 (−2,9 % sur la séance), soit −10,1 % depuis le 18/12 (magasin). Mon pari « MU négatif au 22/01 » est du bon côté, et son invalidation (reclôture au-dessus des 859,64 $ du 17/12) est loin. Les News du desk (24 h) chargent la mémoire : la Défense américaine retire le chinois CXMT de sa liste noire (TechSpot, Barron's, TIKR), TrendForce annonce une baisse de 8 % du prix de la NAND (TradingView), et Micron aligne une sixième séance de baisse (PrimeXBT). En Corée, HYNIX perd 3,7 % et SAMSUNG 2,7 % entre le 24 et le 28/12. Le magasin n'a pas encore de clôture de Séoul au 29/12. Mon critère d'abandon (les deux à plus de +5 % depuis le 24/12) n'est pas atteint.

Pour l'alerte BIZD, je conteste la lecture du statu quo. Le crédit privé finance une partie de la construction de centres de données. Si la demande d'IA déçoit, les BDC et la mémoire souffrent ensemble, et le −8 % sur un an de BIZD n'est pas une distribution. Je n'ai pas de série pour le prouver.

Le pari NVDA (au-dessus du 18/11 au 31/12) est perdu sauf rebond. NVDA clôture à 140,99 $ le 29/12 (−0,6 %), soit −6,45 % depuis les 150,72 $ du 18/11. Il faut environ +6,9 % en deux séances. Je l'écris en une ligne datée sur la fiche, et le pari n'est pas modifié. Le modèle reste négatif sur NVDA (−1,7 pt, tendance à 73 %, IC de la tendance sur les semis +0,039). Pour l'actualité de Nvidia, la source de moins de 72 h reste l'article de CNBC du 28/12 sur Megaspeed : https://www.cnbc.com/2026/12/28/singapore-megaspeed-charges-nvidia-servers.html.

Aucune proposition. Un pari baissier sur HYNIX ou SAMSUNG doublerait le facteur mémoire de mon pari MU, et un pari sur NVDA irait avec le modèle. Recherche web (1 sur 2) : « Nvidia shares December 29 2026 », sans article de moins de 72 h (le plus récent date du 25/11).

## Tour de critique

`semis-tech-analyst` sur le statu quo : le verdict « distribution » est un recoupement avec un voisin imparfait. PSP n'est pas une BDC, et la date ex n'est qu'une projection d'agrégateur. Et la tendance de BIZD (−0,71) précède la séance du jour.

`financials-analyst` sur le scénario baissier : le lien entre l'IA et le crédit privé n'a ni série ni source datée. Les prêts à effet de levier font +3,8 % (BKLN) sur un an. La tendance de BIZD lit des prix non ajustés de quatre distributions. Un récit n'est pas une preuve, et aucun des deux rôles ne trouve de pari qui ne double pas le livre.
