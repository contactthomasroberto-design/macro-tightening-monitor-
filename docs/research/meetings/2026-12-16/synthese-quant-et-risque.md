# Synthèse pour le CIO — Desk Quant et risque — 16/12/2026

*Rédigée par `risk-manager`, seul présent. Réunion motivée par l'échéance du pari `2026-11-18-risk-manager-1` le 18/12. Portefeuille modèle sur papier, aucune recommandation d'investissement ; aucun pari, poids, décision ni paramètre n'est modifié. Les tableaux de référence sont dans dossier-quant-et-risque.md (modèle, maisons, extraits du bulletin, sections 3 et 4 bis) et ne sont pas recopiés. Procès-verbal : pv-quant-et-risque.md.*

## 1. Pari à échéance (AGG < 0 % au 18/12, p = 45 %)

Le pari est perdu sauf accident. AGG est à +1,07 % depuis le 18/11 (fiche), contre +1,23 % la veille : il lui faudrait encore perdre plus de 1,07 % en trois séances au plus. Probabilité de l'auteur : environ 2 %, inchangée. Aucune invalidation n'était écrite. Fiche complétée : docs/research/postmortems/upcoming/2026-11-18-risk-manager-1.md.

## 2. Ce qui est neuf depuis le 15/12

- **Taux.** Reuters (News du desk) rapporte des taux et un dollar en hausse et la crainte d'une nouvelle hausse de la Fed. Seul point web de moins de 72 h : le 10 ans vers 4,87 % le 14/12 (goldsilver.com, 14/12/2026, source secondaire, https://goldsilver.com/industry-news/goldsilver-news/treasury-yield-curve-flattens-gold-december-2026/), sous les 5,07 % du 18/11. Aucun niveau du 16/12 n'est confirmé.
- **Crédit et volatilité.** OAS HY de 3,85 à 3,91, VIX à 24,96, MOVE en recul à 87,96 (dossier, section 3). Les seuils d'abandon du statu quo (OAS HY 4,20, VIX 30) ne sont pas atteints.
- **Données.** Rien n'est signalé. La correction de la cote EWY/EWT du 15/12 et le retard Hynix/Samsung restent non vérifiés. La part de risque de la poche semis n'est pas fournie.

## 3. Accords et désaccords

- **Accord** : la Fed a monté sans désordre de financement (NFCI au 57e percentile), et le 10 ans a baissé depuis le 18/11 (5,07 % à 4,88 %) malgré la hausse du 09/12. Le pari AGG baissier était un pari sur la Fed, pas sur les taux longs.
- **Désaccord ouvert** : le scénario baissier lit la remontée du jour et l'élargissement du HY comme le début d'une corrélation actions-obligations positive, et le statu quo y voit du bruit de fin d'année. Le dossier ne mesure pas cette corrélation.
- **Tension interne** : `risk-manager` tient SPY −3 % et HYG −2 % et propose AGG positif. L'ensemble n'est cohérent que si les obligations continuent de diversifier.

## 4. Consensus

Alerte du dossier (10 paris défensifs sur 12) : le desk penchait pareil, avec trois paris ouverts du côté du risque, et n'ajoute aucun pari de crise. Sa seule proposition gagne en statu quo et va contre le modèle. Ce n'est pas un biais commun, car elle repose sur des mesures de vingt ans (Baa-Treasury au 10e percentile, NFCI) qui contredisent le récit de stress tiré de percentiles de trois ans.

## 5. Propositions

```yaml
proposals:
  - ticker: AGG
    direction: above
    threshold: 0.005
    horizon: 2027-01-22
    probability: 0.55
    vehicle: AGG
    invalidation: "10 ans US au-dessus de 5,07 % en clôture (niveau du 18/11)"
    rationale: "portage et statu quo : malgré la hausse Fed du 09/12, le 10 ans est passé de 5,07 % (18/11) à 4,88 % ; conditions financières neutres (NFCI 57e percentile) ; dossier, extraits du bulletin 3 et 4 bis"
    market: "prix : Fed relevée le 09/12 et crainte d'une nouvelle hausse (Reuters, News du desk) ; 10 ans − 2 ans à 0,17 (19e percentile), prime de terme ACM 0,54 ; aucune OIS dans le dossier ; le pari suppose qu'une nouvelle hausse aplatit encore la courbe au lieu de relever le 10 ans (vers 4,87 % le 14/12, goldsilver.com)"
    houses: "d'accord : J.P. Morgan AM (19/10, AGG +0,5), Goldman Sachs (16/11, IEF +0,5) ; neutre : Morgan Stanley (16/11, AGG +0) ; contre : Merrill CIO (09/11, AGG −0,5), ING (04/11, IEF −0,5), BlackRock (09/11, TLT −0,5)"
    model: "contre le modèle : AGG sous-pondéré de 10,9 pts face au 60/40, tendance contre (docs/dashboard/why.csv, via le dossier) ; le modèle lit la tendance des taux, pas leur niveau : taux réel 10 ans à 2,78 % (99e percentile)"
```

Attention : 0,55 est peut-être proche de la naïve (non calculée ici) ; l'opinion serait alors faible.
