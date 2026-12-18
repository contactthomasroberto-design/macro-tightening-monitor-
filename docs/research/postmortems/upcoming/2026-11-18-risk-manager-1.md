# Pari bientôt à échéance : 2026-11-18-risk-manager-1

*Préparé par GitHub (scripts/evening_prep.py). À compléter par `risk-manager` en réunion de desk.*

- **Pari** : AGG perd de l'argent d'ici le 18/12 (Fed qui monte, corrélation actions-obligations positive sur 52 semaines).
- **Cible** : `AGG` (rendement depuis le 2026-11-18), en dessous de +0.00 %
- **Probabilité annoncée** : 45 %
- **Échéance** : 2026-12-18
- **Aujourd'hui** : +0.65 % (contre le pari)

## À compléter par l'auteur

*Complété par `risk-manager` en réunion de desk du 16/12/2026 (pv-quant-et-risque.md et synthese-quant-et-risque.md du même jour). Le pari enregistré n'est pas modifié.*

1. **La thèse tient-elle encore, pour les raisons annoncées ?** Non. La Fed a bien monté le 09/12 (borne haute 4,25 %), mais le 10 ans a baissé (5,07 % le 18/11, 4,88 % au 15/12, vers 4,87 % le 14/12 selon goldsilver.com, source secondaire). La seconde prémisse, une corrélation actions-obligations positive sur 52 semaines, était fausse dès l'origine (−0,04 au 18/11). La remontée des taux du 16/12, rapportée par Reuters (News du desk), va dans le sens du pari, mais elle arrive trop tard et reste trop faible.
2. **L'invalidation a-t-elle été touchée ?** Il n'y en avait pas d'écrite. AGG n'a jamais clôturé sous son niveau de départ, selon la synthèse du 15/12.
3. **Probabilité aujourd'hui** : environ 2 %, comme le 15/12. AGG devrait perdre plus de 1,07 % en trois séances au plus.
4. **Leçon provisoire.** Il faut parier sur les taux longs, pas sur la Fed. Une prémisse doit être vérifiée dans le dépôt avant le pari. Un écart de 4 pts à la naïve (45 % contre 41 %) n'est pas une opinion. Sans invalidation écrite, rien n'oblige à fermer le pari en cours de route.

### Ce qu'on attend d'ici l'échéance (17/12 et 18/12)

- La séance du 16/12 et les deux suivantes sur AGG, et le 10 ans face à 4,88 % puis 5,07 %.
- Le crédit : l'OAS HY est à 3,91 au 15/12, et tout élargissement brutal peut entraîner les obligations d'entreprises d'AGG.

### Ce qui ferait gagner / perdre

- **Gagner** : AGG sous son niveau du 18/11 en clôture le 18/12, ce qui suppose une perte de plus de 1,07 % depuis aujourd'hui. Il faudrait pour cela une remontée brutale du 10 ans, nettement au-dessus de 5 %, ou un choc crédit qui entraîne les obligations d'entreprises.
- **Perdre** : AGG au-dessus de 0 % depuis le 18/11 en clôture le 18/12. C'est le cas le plus probable : le 10 ans stable ou en baisse suffit, et le portage joue contre le pari.

### Mise à jour du 17/12/2026 (réunion de desk Quant et risque)

- AGG est à +0,68 % depuis le 18/11 (95,19 puis 95,83 dans snapshot/live/data.parquet ; le point du 17/12 est pris en séance, à 17 h 11 UTC). La glissade des Treasuries des 16 et 17/12 a réduit l'écart, sans l'effacer.
- Pour gagner, il faut une baisse d'au moins 0,68 % à la seule séance du 18/12. Sur 10 ans, cela arrive dans 2,2 % des séances. La probabilité reste d'environ 2 %.
- Correction : le 10 ans était à 4,84 % au 15/12 dans les données du dépôt, et non à 4,88 % (niveau du 11/12) comme écrit plus haut.
- Rien n'est modifié. La note finale suivra la clôture du 18/12. Voir pv-quant-et-risque.md et synthese-quant-et-risque.md du 17/12.

- 18/12/2026 (réunion de desk Quant et risque) : AGG à +0,37 % depuis le 18/11 au point de séance (95,19 puis 95,54, 16 h 36 UTC) ; résultat probable à l'échéance : **perdu**, sauf chute de plus de 0,37 % en fin de séance. Note définitive par GitHub à la clôture ; voir pv-quant-et-risque.md et synthese-quant-et-risque.md du 18/12.
