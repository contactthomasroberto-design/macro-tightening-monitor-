# Mémoire — Directeur des risques (`risk-manager`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 15/12/2026 : la poche semis (4,8 % net, 9,7 % brut) porte 26,6 % du risque ex ante ; MU seul 17 %. Abandon si sa part de risque tombe sous 15 % ou si le stress « retournement mémoire » repasse au niveau du 60/40.
- 15/12/2026 : statu quo (rôle imposé) — fin d'année calme malgré la hausse de la Fed du 09/12. Abandon si l'OAS HY dépasse 4,20 ou si le VIX dépasse 30.
  - 16/12/2026 : la thèse tient (OAS HY 3,91, VIX 24,96). La part de risque des semis n'était pas dans le dossier du jour, donc la thèse semis n'est pas revue.
- 16/12/2026 (proposé, pas encore enregistré) : AGG au-dessus de +0,5 % au 22/01/2027, p = 0,55. C'est un pari de portage et de statu quo, contre la sous-pondération du modèle. Abandon si le 10 ans clôture au-dessus de 5,07 %. Je dois vérifier qu'il reste cohérent avec mes paris SPY −3 % et HYG −2 %, ce qui n'est vrai que si la corrélation actions-obligations reste négative.

## Erreurs passées et leçons

_(date, erreur, leçon)_

- 15/12/2026, pari AGG < 0 % au 18/12 (p=0,45) : AGG à +1,23 % à trois séances de l'échéance. La Fed a bien monté (borne haute 4,25 %), mais le 10 ans a baissé (5,07 % à 4,88 %). La prémisse « corrélation actions-obligations positive sur 52 semaines » était fausse (−0,04 au 18/11). Leçons : vérifier la prémisse dans le dépôt ; parier sur les taux longs, pas sur la Fed ; un écart de 4 pts à la probabilité naïve n'est pas une opinion ; toujours écrire une invalidation.
- 16/12/2026, même pari : AGG à +1,07 % à l'avant-veille de l'échéance, avec une probabilité d'environ 2 %. La remontée des taux du jour arrive trop tard. Leçons : un pari sans invalidation ne se ferme jamais tôt et coûte jusqu'à l'échéance. Tenir des paris baissiers sur les actions et le crédit en même temps qu'un pari haussier sur la duration suppose une hypothèse de corrélation, qu'il faut écrire et vérifier.
- 16/12/2026 : mes probabilités récentes (0,45, puis 0,55) sont proches de 0,5. Si la naïve en est proche aussi, je n'exprime pas d'opinion. Il vaut mieux choisir un seuil qui m'oblige à me démarquer.

## Sources fiables et pièges

- 15/12/2026 : le scanner affiche EWY −13,9 % et EWT −11 % pendant que SOX fait +1,5 % et MU +4,5 % : erreur de cotation probable. Recouper toujours un ETF pays avec ses grandes lignes et le SOX avant de le lire comme un signal. Hynix et Samsung ont un jour de retard dans data.parquet.
- 16/12/2026 : une recherche web générale sur les taux US du jour renvoie surtout des articles de septembre, des pages Kalshi et des résumés automatiques. Pour un niveau du jour, viser les publications du Trésor américain ou de FRED ; goldsilver.com (14/12) n'est qu'une source secondaire.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

4 en cours, 0 notés.

- 2026-11-18 → 2026-12-18 · p=0.45 · **en cours** · AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines).
- 2026-12-15 → 2027-01-15 · p=0.37 · **en cours** · SPY perd plus de 3 % d'ici le 15/01 (probabilité finale après débat). Invalidation : S&P 500 au-dessus de 7 300.
- 2026-12-15 → 2027-01-22 · p=0.30 · **en cours** · HYG perd plus de 2 % d'ici le 22/01. Invalidation : OAS HY sous 3,20.
- 2026-12-16 → 2027-01-22 · p=0.55 · **en cours** · AGG gagne plus de 0,5 % d'ici le 22/01 (portage et statu quo). Invalidation : 10 ans US au-dessus de 5,07 % en clôture.

<!-- auto:end -->
