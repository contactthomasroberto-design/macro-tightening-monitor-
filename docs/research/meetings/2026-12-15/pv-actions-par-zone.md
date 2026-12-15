# PV — Desk « Actions par zone » — 15/12/2026

*Présents : `emerging-markets-analyst` (responsable), `japan-asia-analyst`. Portefeuille modèle sur papier, aucune recommandation. Rôles contraires imposés : `japan-asia-analyst` défend le scénario baissier ; `emerging-markets-analyst` écrit la contre-thèse « statu quo ».*

## 0. Vérification préalable : EWY −13,9 %, EWT −11,0 %

Chiffres du dépôt (snapshot/live/data.parquet, source Yahoo) :

| Série | 14/12 | 15/12 | Variation |
|---|---|---|---|
| EWY | 139,47 | 120,51 | −13,6 % |
| EWT | 80,57 | 71,84 | −10,8 % |
| TSM (ADR) | 323,20 | 321,75 | −0,4 % |
| USD/KRW | 1 323,3 | 1 340,6 | +1,3 % (won plus faible) |

- SK Hynix −3,0 % et Samsung −2,2 % le 15/12 : chiffres communiqués au desk ; le snapshot s'arrête au 14/12 pour ces deux titres (1 191 000 et 175 500 KRW).
- Le scanner a bougé en cours de séance : −13,9 %/−11,0 % dans le dossier, puis −18,1 %/−16,7 % dans docs/research/scanner/latest.md. Une clôture ne bouge pas, une cotation en séance si.
- Ordre de grandeur attendu pour EWY : actions coréennes −2 à −3 % et won −1,3 %, soit environ −4 %. Pour EWT : TSMC pèse environ la moitié du fonds et l'ADR fait −0,4 %. Un −11 % est donc incompatible avec ce qu'on observe.
- Détachement de dividende : Market Chameleon et Dividendmax datent le prochain détachement d'EWY au 15/12/2026 ; Market Chameleon l'estime entre 2,67 et 2,95 $, soit environ 2 % du cours ([Market Chameleon](https://marketchameleon.com/Overview/EWY/Dividends/), [Dividendmax](https://www.dividendmax.com/united-states/nyse-arca/exchange-traded-funds/blackrock-btc-ishares-msci-south-korea-capped-etf/dividends), consultés le 15/12/2026). L'an dernier, au détachement du 16/12/2025, le cours d'EWY dans le dépôt a perdu −1,3 % (90,69 → 89,52). Rien pour EWT.
- Je n'ai trouvé aucune clôture du KOSPI datée du 15/12/2026 (recherche 1 sans résultat). Le plus récent est un article du Korea Times du 28/10/2026.

**Constat partagé** : la baisse économique réelle est probablement de −4 à −6 % (marché, won et détachement). Le reste (environ 8 à 12 points) est très probablement un artefact de cotation Yahoo en séance. Ce n'est pas confirmé par une clôture officielle.

## 1. Position — `japan-asia-analyst` (rôle imposé : baissier)

Je défends le scénario baissier, même en écartant l'artefact. L'argument ne repose pas sur le −13,9 % du jour. Il repose sur la tendance accumulée.

- **Momentum dégradé** : sur un mois, EWY fait −15,9 % et EWT −26,4 % (scanner). Les scores de tendance sont −0,67 (EWY) et −1,45 (EWT). Samsung perd −14,1 % sur un mois et reste à −43 % de son plus haut. SK Hynix est à −52 % de son plus haut, avec une volatilité de 85 % (docs/research/desk/semis-tech-analyst.md).
- **Cycle** : l'indicateur avancé OCDE de la Corée est à 101,28, en baisse de −0,89 sur 3 mois, et en baisse sur un mois (−0,31). Celui de la Chine, premier client de la région, est à 96,49 (−1,22 sur 3 mois).
- **Change** : USD/KRW est à 1 341, soit +1,3 % sur le jour. Un won qui faiblit en même temps que les actions signale plutôt des sorties de capitaux étrangers qu'une rotation interne.
- **Concentration** : EWY et EWT sont surtout des paris sur la mémoire et la fonderie d'IA. Si le « choc IA » visé par les paris US (S&P 500 sous 7 000) se confirme, ces deux fonds sont le maillon le plus exposé.
- **Contagion** : EWS (−3,0 %, z −2,8), KSA (−2,7 %, z −3,0) et TUR (−5,1 %, z −2,7) baissent le même jour. C'est cohérent avec une aversion au risque large et pas seulement coréenne. Je n'ai cependant aucune source qui explique TUR ou KSA, et les preuves sont minces.

Les **voix externes sont contre moi**. Goldman Sachs surpondère la Corée (15/11) et reste à l'achat sur Samsung et SK Hynix, jugés « survendus » à environ 1,2 fois la valeur comptable attendue (10/11). HSBC surpondère Taïwan (config/house_views.yaml). Le modèle reste positif sur HYNIX et SAMSUNG, avec un accord de 100 % entre familles.

Ce qui me ferait changer d'avis : une clôture EWY proche de 133 à 134 $ (cohérente avec −4 %), puis un won qui repasse sous 1 320.

Je ne propose pas de pari : avec un cours de départ contaminé, tout seuil serait mal posé.

## 2. Position — `emerging-markets-analyst`

**1. La donnée d'abord.** Le chiffre de −13,9 % ne doit pas entrer tel quel dans le comité. Les z-scores d'EWY (−3,3) et d'EWT (−2,5) dans les alertes sont gonflés par l'artefact. Il faut :
- un contrôle de cohérence ETF / sous-jacents dans le scanner, par exemple un écart de plus de 5 points entre EWY et la moyenne Samsung/Hynix convertie en dollars ;
- le recalcul à la clôture du 16/12.

**2. Le reste du complexe émergent est hétérogène, pas en capitulation.**
- Les actions émergentes perdent −7,3 % en médiane sur un mois, contre −7,7 % pour les actions monde (section 6). Les émergents ne font pas pire que le monde.
- INDA est stable sur le jour, gagne +3,6 % sur un mois et a une tendance de +0,83. QAT fait +4,7 % sur un mois.
- L'indicateur avancé OCDE de l'Inde est à 102,11 et monte (+0,56 sur 3 mois).
- Les faiblesses sont localisées : TUR (−14,6 % sur un mois, −19,1 % depuis janvier), EPOL, EWW.

**3. Pari en cours.** EWZ sous 28 $ fin janvier : p=0,25 pour une probabilité naïve de 0,20, soit un écart de +0,05. EWZ cote 28,79. Je le maintiens ; rien de neuf aujourd'hui sur le Brésil.

**4. Le consensus pessimiste.** Les 9 paris de la séance penchent tous du côté du risque. Le jour où un fonds détenu affiche une baisse fausse de −14 %, le danger est d'ajouter un dixième pari baissier sur une donnée erronée.

**5. Pas de proposition, faute d'écart suffisant avec l'histoire.** Probabilités naïves calculées sur 10 ans de données du dépôt, pour un horizon de 22 séances :
- EWY au-dessus de −5 % : 0,80 ;
- EWT au-dessus de 0 : 0,62.

Mes probabilités, après correction de l'artefact, seraient d'environ 0,78 et 0,60. Moins de 5 points d'écart : pas d'idée.

### Contre-thèse imposée : « statu quo, rien ne change » (100 mots)

Rien n'a changé le 15/12. La Corée a fait −2 à −3 %, le won −1,3 %, Taïwan est resté presque stable via l'ADR TSMC. Le reste est un détachement de dividende et une cotation Yahoo en séance. Le recul sur un mois est une correction après une année faste (EWY +23,5 %, EWT +12,8 % depuis janvier). Il n'y a pas de rupture : Goldman et HSBC n'ont pas changé d'avis, le modèle reste positif sur la mémoire, et la Fed est déjà intégrée. Dans quatre semaines, EWY et EWT seront plus probablement autour de leurs niveaux du 14/12 que 10 % plus bas. Agir aujourd'hui, ce serait réagir à du bruit.

## 3. Critique croisée (un tour)

**`japan-asia-analyst` → `emerging-markets-analyst`** (environ 120 mots). Tu traites l'artefact comme si tout le reste était sain. Or même nettoyé, EWT fait −26 % sur un mois avec une tendance de −1,45, la pire du tableau. Dire « les émergents ne font pas pire que le monde » masque que l'Asie du Nord, qui pèse le plus dans EEM, fait nettement pire. Ta contre-thèse invoque Goldman et HSBC, mais ces vues datent de mi-novembre, avant le décrochage de décembre : elles ont plus de 30 jours ou presque. Enfin, ta probabilité de 0,78 pour EWY au-dessus de −5 % suppose un cours de départ fiable, ce que tu dis toi-même ne pas avoir.

**`emerging-markets-analyst` → `japan-asia-analyst`** (environ 110 mots). Ton dossier baissier est honnête, mais il est rétrospectif : momentum et indicateur avancé décrivent ce qui est déjà dans les prix. Tu n'as aucune donnée de positionnement ni de flux étrangers datée. Le lien won faible = sorties de capitaux est plausible mais non vérifié ; avec +7 sur un mois et un z de +0,2, le won n'est pas en stress. La contagion TUR/KSA/EWS n'a aucune source. Trois mouvements au-delà de z −2,5 sur une soixantaine d'instruments, c'est proche du hasard. Tu as raison sur un point : la concentration IA rend EWT et EWY dépendants du pari US. Ce n'est pas une idée régionale.
