# Mémoire — Analyste semi-conducteurs (poche de conviction) (`semis-tech-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 (rôle statu quo imposé) : poche mémoire inchangée, modèle positif à 100 % d'accord sur HYNIX, SAMSUNG, MU ; catalyseur Micron le 17/12. Abandon si la chute EWY/EWT du 15/12 est confirmée par une source primaire ou si la guidance Micron passe sous 60 Md$. **18/12 : abandonnée (rôle baissier) : MU −7 à −10 % après les résultats du 17/12, guidance jugée décevante (News du desk).**
- 18/12/2026 (rôle baissier imposé) : MU en rendement négatif du 18/12 au 22/01 proposé à 0,55, jugé plus probable que l'histoire, contre le modèle (MU +2,6 pts) et contre les maisons (+1 du 13/11). Abandon si MU reclôture au-dessus de sa clôture du 17/12, ou si HYNIX et SAMSUNG gagnent chacun plus de 5 % depuis le 18/12.
- 28/12/2026 (rôle baissier imposé) : le projet de loi sur les puces destinées à la Chine (News du desk, Reuters) et l'inculpation de Megaspeed (CNBC, 27/12) menacent le long mémoire du modèle (MU +2,2, SAMSUNG +1,7, HYNIX +1,5 pt). Aucun pari : NVDA est déjà porté par le modèle (−1,7 pt), MU par mon pari, et HYNIX et SAMSUNG n'ont pas de clôture depuis le 24/12. Abandon si HYNIX et SAMSUNG, une fois leurs clôtures revenues, gagnent chacun plus de 5 % depuis le 24/12.
- 29/12/2026 (rôle baissier imposé) : la baisse de la mémoire se lit dans les clôtures : MU 724,50 $ (−10,1 % depuis le 18/12, pari MU du bon côté, invalidation à 859,64 $ loin) ; HYNIX −3,7 % et SAMSUNG −2,7 % du 24 au 28/12, pas de clôture de Séoul au 29/12. News du desk : CXMT retiré de la liste noire, NAND −8 % annoncée par TrendForce. Pari NVDA : −6,45 % au 29/12, environ +6,9 % requis en deux séances (une ligne ajoutée à la fiche). Hypothèse non prouvée : le stress des BDC (BIZD) et celui de la mémoire viendraient du même choc sur l'IA. Aucun pari : HYNIX ou SAMSUNG doublerait MU, NVDA irait avec le modèle. Abandon inchangé : HYNIX et SAMSUNG à plus de +5 % chacun depuis le 24/12.
- 30/12/2026 (rôle baissier imposé) : MU à 712,35 $ à la clôture du 29/12, soit −12,95 % depuis le 18/12 au point de séance du 30/12 (701,78 $). Le pari MU est du bon côté. Clôtures de Séoul du 29/12 depuis le 18/12 : HYNIX −5,55 %, SAMSUNG +1,68 %. Les invalidations ne sont pas touchées. Depuis le 24/12, HYNIX fait −1,8 % et SAMSUNG −1,4 % : l'abandon n'est pas atteint. News du desk : Samsung vers son pire trimestre en 26 ans (Bloomberg) ; Micron −7 % sur la semaine. Le modèle reste long d'environ 5,5 points sur la mémoire. Pari NVDA : −2,12 % sur le jour au 30/12 (séance), −9,01 % depuis le 18/11, perdu sauf accident ; une ligne ajoutée à la fiche. Aucun pari : HYNIX ou SAMSUNG doublerait MU. Abandon inchangé.
- 31/12/2026 (rôle baissier imposé) : clôtures du 30/12 : MU 698,22 $ (−13,4 % depuis le 18/12, pari du bon côté, loin de 859,64 $) ; à Séoul depuis le 18/12, HYNIX −8,2 % et SAMSUNG −1,1 % ; depuis le 24/12, HYNIX −4,6 % et SAMSUNG −4,1 % : abandon non atteint. Pari SOXX négatif étudié puis écarté : SOXX couvre MU, HYNIX et SAMSUNG (config/portfolio.yaml), il doublerait MU, et il manque un catalyseur de moins de 72 h. Critique reçue : SOXX fait +7,3 % depuis le 15/12. Pari NVDA noté : perdu. Abandon inchangé.

## Erreurs passées et leçons

- 15/12/2026 : pari NVDA (au-dessus du cours du 17/11 fin décembre, p 0,55 contre 0,65 historique) à −19 %, très probablement perdu. Leçon : « résultats battus » ne protège pas contre une baisse sectorielle ; vérifier l'écart à la naïve.
- 18/12/2026 : mon critère d'abandon « guidance Micron sous 60 Md$ » s'est révélé invérifiable en séance (aucune source ne chiffrait la guidance). Leçon : écrire les critères d'abandon sur des séries du magasin de données (clôture d'un titre, rendement), pas sur un chiffre d'entreprise que le dossier ne fournit pas.
- 28/12/2026 (fiche postmortem du pari NVDA) : pari à −7,22 % à trois séances de l'échéance, probabilité revue à environ 0,08. À 0,55 contre une naïve de 0,65, il était baissier dans les faits, mal étiqueté et sans invalidation écrite. Leçon : nommer le sens d'un pari d'après l'écart à la naïve, toujours écrire une invalidation sur une série du magasin, et ne pas étendre un catalyseur d'une séance à six semaines exposées au risque d'export.
- 29/12/2026 : le −7,22 % écrit le 28/12 sur la fiche NVDA ne se retrouve pas dans le magasin (−5,9 % le 28/12 sur 150,72 $ du 18/11). Leçon : calculer l'écart d'un pari à partir de la série du magasin et nommer la clôture de référence, pas recopier un chiffre de séance.
- 30/12/2026 : la clôture NVDA du 29/12 écrite hier sur la fiche (140,99 $, −6,45 %) est fausse : le magasin donne 140,11 $ (−7,04 %). C'est le second écart sur cette fiche. Leçon : un relevé fait le jour même avant la clôture est un point de séance ; ne l'appeler « clôture » qu'au relevé du lendemain.
- 31/12/2026 (post-mortem NVDA, réponses du desk sur la fiche) : perdu, −9,95 % selon le code, Brier 0,303, contre 0,426 pour la naïve sur le même pari. La thèse « résultats battus » ignorait ce que ma note du 18/11 disait déjà (marge guidée en baisse, HSBC à Conserver, règle BIS). Le libellé vise le 17/11, alors que la cible part du 18/11. Leçon : faire coïncider la date de référence du libellé et celle de la cible, et ajuster la façon de parier (sens nommé d'après la naïve, invalidation sur une série du magasin).

## Sources fiables et pièges

- Piège : EWY −13,9 % et EWT −11,0 % le 15/12 sans confirmation par TSM ADR (−0,4 %), SOXX, MU ni le won : toujours recouper les ETF pays avec les titres et la devise. Le parquet n'a pas la séance de Séoul du 15/12.
- 18/12/2026 : les News du desk (24 h) sont la seule source fraîche sur Micron ; la recherche web sur la guidance renvoie la guidance du T1 publiée le 30/09 et des articles du 16/11 au 10/12 (plus de 72 h). Le dossier n'a pas la séance de Séoul du 18/12.
- 28/12/2026 : fiable, CNBC (article daté à la minute) pour Megaspeed. Piège : les recherches « Nvidia chip bill » renvoient des articles du 22/12 (plus de 72 h) et un article de thestandard.com.hk sans date (identifiant voisin d'un article du 09/11) ; ne pas les citer. L'article CNBC ne donne aucun mouvement de cours.
- 29/12/2026 : la recherche « Nvidia shares December 29 2026 » ne remonte rien de moins de 72 h (le plus récent : 25/11) ; les clôtures du magasin (NVDA, MU) suffisent pour l'état des paris.
- 30/12/2026 : la recherche « Samsung worst quarter in 26 years » ne remonte rien de moins de 72 h (juillet 2026, 2024-2025). Pour la mémoire, s'en tenir au titre Bloomberg des News du desk.
- 31/12/2026 : la recherche « Nvidia shares December 30 2026 » ne remonte encore rien de moins de 72 h (le plus récent : fin novembre). Le relevé NVDA du 31/12 (134,92 $ à 16:53 UTC) est un point de séance, pas une clôture.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 1 notés ; score de Brier 0.303.

- 2026-11-18 → 2026-12-31 · p=0.55 · **perdu** · Nvidia finit l'année au-dessus de son cours du 17/11 après des résultats battus.
- 2026-12-18 → 2027-01-22 · p=0.55 · **en cours** · MU finit négatif au 22/01 (guidance du 17/12 décevante). Invalidation : MU qui reclôture au-dessus de sa clôture du 17/12, ou HYNIX et SAMSUNG tous deux à plus de +5 % depuis le 18/12.

<!-- auto:end -->
