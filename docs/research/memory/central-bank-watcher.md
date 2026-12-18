# Mémoire — Analyste banques centrales (`central-bank-watcher`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 (rôle statu quo imposé) · La BoJ monte à 1,50 % les 17-18/12 comme prévu (sondage Reuters 70/70, sources des 6-9/12), puis rien ne bouge jusqu'à fin janvier : Fed à 4,25 %, 10 ans entre 4,75 et 5,00 %. Abandon si le 10 ans sort de cette fourchette en clôture ou si la BoJ ne monte pas.
- 18/11/2026 · Pari call rate BoJ au-dessus de 1,40 % fin décembre (p=0,70, naïve 0,05) : devrait se réaliser après le 18/12 ; noter au post-mortem si la naïve historique est inadaptée à un événement annoncé.
- 18/12/2026 · Hausse BoJ du 18/12 rapportée par la revue de presse du dossier (1,50 % selon PrimeXBT) ; la série JP_CALL_D s'arrête au 16/12 (1,23 %) : vérifier à l'échéance que le call rate dépasse 1,40 %. Statu quo maintenu jusqu'au 22/01 : Fed 4,25 %, BCE 2,50 %, 10 ans US 4,90 % dans la fourchette 4,75-5,00 %. Désaccord consigné avec la proposition JP_10Y au-dessus de 2,90 % de `macro-strategist` : hausse entièrement anticipée, 10 ans JGB −22 pb sur un mois, nouvelle vendue une fois connue.

## Erreurs passées et leçons

- 15/12/2026 · Piège : les sources BoJ trouvées avaient 6 à 9 jours, au-delà de la fenêtre de 72 h. Leçon : les citer comme contexte et chercher en priorité une source datée du jour (communiqué, déclaration officielle).
- 15/12/2026 · Piège : le calendrier du dossier affiche un communiqué du FOMC chaque jour du 15 au 29/12 ; c'est un artefact, pas une réunion.
- 18/12/2026 · Piège : le jour même de la décision BoJ, deux recherches web ne donnent que des avant-papiers et des articles de septembre 2026, avec dates et niveaux incohérents ; aucune source de moins de 72 h. Leçon : ne pas citer, se fier aux titres datés de la revue de presse du dossier.

## Sources fiables et pièges

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

2 en cours, 0 notés.

- 2026-11-18 → 2026-12-31 · p=0.93 · **en cours** · La Fed relève sa borne haute au-dessus de 4,10 % d'ici fin décembre (hausse du 9/12).
- 2026-11-18 → 2026-12-31 · p=0.70 · **en cours** · La BoJ relève son taux : le call rate dépasse 1,40 % fin décembre.

<!-- auto:end -->
