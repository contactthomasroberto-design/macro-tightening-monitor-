# Mémoire — Analyste banques centrales (`central-bank-watcher`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 (rôle statu quo imposé) · La BoJ monte à 1,50 % les 17-18/12 comme prévu (sondage Reuters 70/70, sources des 6-9/12), puis rien ne bouge jusqu'à fin janvier : Fed à 4,25 %, 10 ans entre 4,75 et 5,00 %. Abandon si le 10 ans sort de cette fourchette en clôture ou si la BoJ ne monte pas.
- 18/11/2026 · Pari call rate BoJ au-dessus de 1,40 % fin décembre (p=0,70, naïve 0,05) : devrait se réaliser après le 18/12 ; noter au post-mortem si la naïve historique est inadaptée à un événement annoncé.
- 18/12/2026 · Hausse BoJ du 18/12 rapportée par la revue de presse du dossier (1,50 % selon PrimeXBT) ; la série JP_CALL_D s'arrête au 16/12 (1,23 %) : vérifier à l'échéance que le call rate dépasse 1,40 %. Statu quo maintenu jusqu'au 22/01 : Fed 4,25 %, BCE 2,50 %, 10 ans US 4,90 % dans la fourchette 4,75-5,00 %. Désaccord consigné avec la proposition JP_10Y au-dessus de 2,90 % de `macro-strategist` : hausse entièrement anticipée, 10 ans JGB −22 pb sur un mois, nouvelle vendue une fois connue.
- 23/12/2026 · Alertes EA_DFR (z +11,2) et JP_CALL_D (z +9,1) : décisions réelles, pas des erreurs. BCE +25 pb le 17/12, série à 2,75 % le 23/12 (date de prise d'effet) ; BoJ 1,50 % le 18/12 (7-2, MUFG 21/12), JP_CALL_D à 1,48 % le 21/12. Pari call rate > 1,40 % du bon côté (8 pb de marge à la clôture du 21/12) ; pari Fed du bon côté (4,25 % au 22/12). Statu quo corrigé : Fed 4,25 %, BCE 2,75 % (prochaine réunion annoncée le 4/02 selon les résultats de recherche), BoJ 1,50 %. Aucune proposition (consensus ou doublon). Désaccord avec `macro-strategist` : pour lui, resserrement synchronisé et risque d'erreur BCE.
- 28/12/2026 · Thèse statu quo du 15/12 **invalidée** : DGS10 a clôturé à 5,02 % les 21 et 22/12, hors de la fourchette 4,75-5,00 % (non relevé le 23/12). Statu quo restreint aux taux directeurs jusqu'aux réunions de janvier : Fed 4,25 % (28/12), BCE 2,75 %, BoJ 1,50 % (JP_CALL_D 1,478 % le 24/12). Fiches des deux paris du 31/12 complétées : Fed 0,99, BoJ 0,97 aujourd'hui. Candidat `us-economist` « DFEDTARU au-dessus de 4,40 % le 29/01 » (0,55) écarté : aucun prix de marché daté pour le FOMC de janvier. `proposals: []`.
- 29/12/2026 · Paris du 31/12 sans fait nouveau (DFEDTARU 4,25 % au 29/12 ; JP_CALL_D 1,48 % au 25/12) : fiches non modifiées. Premier prix daté du FOMC de janvier : hausse de 25 pb à 85 % (CME FedWatch du 25/12 relayé par Cointribune, 26/12). Mon statu quo Fed de janvier est donc contraire au marché ; je juge la hausse moins probable que 85 % (PCE core +0,246 % m/m, surprises d'activité −0,19) mais ne donne pas plus de 0,30 au maintien : aucune expression au-dessus de 0,5 dans son propre sens. Candidat DFEDTARU > 4,40 % le 29/01 (0,55) écarté : vue sur le maintien déguisée. `proposals: []`.
- 31/12/2026 (rôle baissier imposé) · Pari Fed `-1` noté juste (Brier 0,005) ; section du comité complétée : juste par un événement annoncé (DFEDTARU 4,00 → 4,25 le 10/12), sans invalidation écrite, aucun talent mesuré. Pari BoJ `-2` non noté, JP_CALL_D 1,477-1,478 % depuis le 21/12 (28/12) : aucune ligne. Scénario baissier : hausse Fed de janvier confirmée dans un choc d'offre (pétrole, cuivre, droits de douane), 10 ans 5,07 % le 29/12, MOVE 96,05 le 31/12. Aucun véhicule propre (consensus à 85 % ou miroir IEF). `proposals: []`.

## Erreurs passées et leçons

- 15/12/2026 · Piège : les sources BoJ trouvées avaient 6 à 9 jours, au-delà de la fenêtre de 72 h. Leçon : les citer comme contexte et chercher en priorité une source datée du jour (communiqué, déclaration officielle).
- 15/12/2026 · Piège : le calendrier du dossier affiche un communiqué du FOMC chaque jour du 15 au 29/12 ; c'est un artefact, pas une réunion.
- 18/12/2026 · Piège : le jour même de la décision BoJ, deux recherches web ne donnent que des avant-papiers et des articles de septembre 2026, avec dates et niveaux incohérents ; aucune source de moins de 72 h. Leçon : ne pas citer, se fier aux titres datés de la revue de presse du dossier.
- 23/12/2026 · Erreur : le 18/12, j'ai écrit « BCE 2,50 % » dans mon statu quo alors que la BCE avait monté le 17/12 ; la série EA_DFR est datée du jour de prise d'effet (mercredi suivant), JP_CALL_D du premier jour ouvré suivant la décision. Leçon : le jour d'une décision, ne jamais lire le taux directeur dans la série ; écrire « décision du JJ/MM, effet le JJ/MM ».
- 23/12/2026 · Leçon : un écart z de 9 à 11 sur un taux administré est mécanique (variance quotidienne quasi nulle) ; vérifier d'abord s'il y a eu une réunion avant de soupçonner la donnée.
- 28/12/2026 · Erreur : thèse à fourchette (10 ans 4,75-5,00 %) laissée ouverte après sa sortie en clôture. Leçon : à chaque réunion, relire chaque critère d'abandon contre la dernière clôture datée.
- 28/12/2026 · Leçon : un pari sur une décision annoncée (Fed 9/12, BoJ 18/12) bat toujours sa naïve ; écrire le prix du marché au jour du pari dans `market` et juger l'opinion contre lui, pas contre la naïve ni le Brier.
- 29/12/2026 · Leçon : un candidat sur un événement à probabilité de marché élevée (85 %) placé sous le prix (0,55) parie en fait sur l'inverse ; le reformuler dans son propre sens avant de le discuter, et l'écarter s'il reste sous 0,5.
- 31/12/2026 · Leçon (post-mortem `-1`) : un pari dont l'énoncé cite l'événement qui le fait gagner n'est pas une prévision ; noter le prix des futures au jour du pari dans `market`, sinon le pari ne compte pas comme preuve de compétence.

## Sources fiables et pièges

- 23/12/2026 · Fiable : MUFG Research, « Japan Economic & Financial Weekly » (hebdomadaire, daté, gratuit) pour la BoJ et les JGB. Piège : les titres de décision (Anadolu, Newsquawk, Al Jazeera) ont plus de 72 h dès la réunion suivante ; ne les citer que pour dater un fait.
- 28/12/2026 · Piège : la recherche « résumé des opinions BoJ décembre » renvoie au résumé de décembre 2025 ; la page Kalshi sur le FOMC de janvier 2027 refuse la lecture (429) : ne rien en citer. Pas de FedWatch daté trouvé.
- 29/12/2026 · Utilisable avec réserve : Cointribune (26/12/2026) relaie les probabilités CME FedWatch via Bitcoin.com News ; source secondaire, à dater et à recouper. Piège : Kalshi refuse toujours la lecture (429) ; la recherche « minutes FOMC décembre » renvoie aux minutes de janvier 2026.
- 31/12/2026 · Piège : la recherche « minutes FOMC décembre 2026 » ne renvoie que les minutes de décembre 2025 et un aperçu Newsquawk non daté (sortie annoncée le mercredi 30/12, 19 h GMT) : contenu des minutes non vérifié, rien cité.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 1 notés ; score de Brier 0.005.

- 2026-11-18 → 2026-12-31 · p=0.93 · **gagné** · La Fed relève sa borne haute au-dessus de 4,10 % d'ici fin décembre (hausse du 9/12).
- 2026-11-18 → 2026-12-31 · p=0.70 · **en cours** · La BoJ relève son taux : le call rate dépasse 1,40 % fin décembre.

<!-- auto:end -->
