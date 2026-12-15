# Pari bientôt à échéance : 2026-11-18-risk-manager-1

*Préparé par GitHub (scripts/evening_prep.py). À compléter par `risk-manager` en réunion de desk.*

- **Pari** : AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines).
- **Cible** : `AGG` (rendement depuis le 2026-11-18), en dessous de +0.00 %
- **Probabilité annoncée** : 45 %
- **Échéance** : 2026-12-18
- **Aujourd'hui** : +1.39 % (contre le pari)

## À compléter par l'auteur

*Complété par `risk-manager` à la réunion du desk Quant et risque du 15/12/2026. Le résultat n'est pas connu : il sera noté par GitHub après la clôture du 18/12.*

**Où en est le pari.** AGG : 95,19 $ le 18/11, 96,36 $ le 15/12, soit +1,23 %. Le pari est du mauvais côté. Depuis le 18/11, AGG n'a jamais clôturé sous son niveau de départ : son rendement depuis cette date est resté entre 0,0 % et +1,29 % (snapshot/live/data.parquet).

**Ce qu'il faudrait d'ici le 18/12 pour qu'il gagne.** Une baisse d'AGG d'au moins 1,23 % en trois séances (16, 17 et 18/12). Cela correspond à environ 2,6 écarts-types sur trois séances avec la volatilité de l'an passé (0,27 % par jour, soit 0,46 % sur trois jours). Avec une duration d'environ 6 ans (hypothèse : ce chiffre ne vient pas du dépôt), il faudrait une hausse d'environ 20 pb des taux intermédiaires. Sur dix ans, AGG a fait −1,23 % ou pire en trois séances dans 1,3 % des cas. Le pire repli sur trois séances de l'année écoulée est −1,41 %. Aucun FOMC avant le 27/01.

1. **La thèse tient-elle encore, pour les raisons annoncées ?** Non.
   - « Fed qui monte » : c'est arrivé. Hausse de 25 pb le 09/12 : la borne haute passe de 4,00 % à 4,25 % et le taux effectif de 3,89 % à 4,14 % (DFEDTARU, DFF). Mais le 10 ans a baissé (5,07 % le 18/11, 4,88 % le 11/12) et le 2 ans aussi (4,80 % à 4,74 %) : le marché a lu la hausse comme restrictive pour la croissance, et la courbe s'est aplatie.
   - « Corrélation actions-obligations positive sur 52 semaines » : la prémisse était fausse dès le départ. La corrélation hebdomadaire SPY-AGG sur 52 semaines valait −0,04 au 18/11 et vaut −0,08 aujourd'hui. Sur trois mois, la corrélation quotidienne est de −0,24 (mkt_corr.csv) ; depuis le 18/11, elle est de −0,47. AGG a joué son rôle de diversification pendant que SPY perdait 4,7 % (730,20 à 695,55).
2. **L'invalidation a-t-elle été touchée ?** Le pari n'avait pas de niveau d'invalidation écrit, ce qui est un défaut de format. Implicitement, une Fed qui monte sans que les taux longs suivent aurait dû l'invalider dès le 09/12.
3. **Probabilité aujourd'hui** (le pari enregistré reste à 45 %) : environ 2 %.
4. **Leçon provisoire.**
   - Une hausse des taux directeurs n'est pas une perte sur la duration : il faut parier sur les taux longs ou sur la pente, pas sur la Fed.
   - Vérifier dans le dépôt le chiffre de la prémisse (ici, une corrélation) avant de l'écrire.
   - 45 % contre une probabilité naïve de 41 % donnait un écart de 4 pts (bets_live.csv) : ce n'était pas une opinion, mais du bruit présenté comme une thèse.
   - Toujours écrire une invalidation.

**Ce que dira le post-mortem** (à écrire après le 18/12, selon le résultat) :
- Si AGG finit au-dessus de 0 %, le pari est perdu : Brier (0,45)² = 0,20, contre (0,41)² = 0,17 pour la prévision naïve. Le pari fait donc pire que l'histoire, mais de peu, faute d'opinion réelle.
- Si AGG finit sous 0 %, le pari est gagné pour de mauvaises raisons : la prémisse de corrélation était fausse et le post-mortem devra le dire.

Dans les deux cas, le post-mortem retiendra : prémisse non vérifiée, écart à la probabilité naïve négligeable, absence d'invalidation, et une Fed qui monte associée à des taux longs qui baissent.
