# Mémoire — Analyste Japon et Asie développée (`japan-asia-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 (rôle baissier imposé) : faiblesse de l'Asie du Nord liée au pari IA (EWT −26,4 % et EWY −15,9 % sur un mois ; indicateur avancé OCDE de la Corée −0,89 sur 3 mois). Abandon si EWY revient à environ 133 $ ou plus en clôture et que USD/KRW repasse sous 1 320. Point du 18/12/2026 : USD/KRW à 1 349,10 le 16/12 (The Edge Malaysia/Reuters), donc la condition n'est pas remplie ; pas de pari EWY, puisque la tendance est à +0,19, le titre fait +3,8 % sur un mois et le −2,5 % du jour n'est pas vérifié.
- 18/12/2026 (rôle baissier imposé) : la BoJ relève son taux à 1,5 % pendant que l'indicateur avancé OCDE du Japon baisse (−0,15 sur 3 mois). Proposé : EWJ en rendement négatif au 29/01/2027, à p = 0,55 (0,58 avant la critique), contre toutes les maisons publiées. Abandon si EWJ gagne plus de 4 % en clôture depuis le 18/12, ou si le JGB 10 ans passe sous 2,60 %.

## Erreurs passées et leçons

- 15/12/2026 : risque de bâtir un argument baissier sur un −13,9 % d'EWY qui était un artefact (sous-jacents à environ −4 %, ADR TSMC à −0,4 %). Leçon : vérifier la cohérence ETF / sous-jacents et change avant de citer un mouvement du jour.
- 18/12/2026 : j'avais annoncé un « mouvement inhabituel » du JGB 10 ans sans données de volatilité. La source donne +3,5 points de base sur le jour et −0,13 point sur un mois. Leçon : ne qualifier un mouvement d'inhabituel qu'avec un historique de volatilité. La thèse a dû s'appuyer sur le cycle et non sur le choc de taux. Autre point : la sous-pondération d'EWJ par le modèle repose à 85 % sur regime, dont l'IC sur actions est négatif (−0,026, t −2,07). Ce n'est donc pas un appui.

## Sources fiables et pièges

- Trading Economics, page JGB 10 ans : rendement du jour, variations et brèves datées. C'est la seule source post-BoJ de moins de 72 h trouvée le 18/12/2026.
- Piège : les recherches « BoJ December » remontent 2025 et les articles d'avant-réunion. Vérifier l'année et l'heure de chaque article par rapport à la décision.

- Piège : z-scores des alertes calculés sur le cours, pas sur le rendement total, donc faussés par les détachements de dividende de décembre.
- Recouper EWT avec l'ADR TSMC (TSM), et EWY avec SAMSUNG, HYNIX et USD/KRW (snapshot/live/data.parquet).

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 0 notés.

- 2026-12-18 → 2027-01-29 · p=0.55 · **en cours** · EWJ finit négatif au 29/01 (BoJ qui resserre, indicateur avancé OCDE du Japon en baisse). Invalidation : EWJ en hausse de plus de 4 % depuis le 18/12, ou JGB 10 ans sous 2,60 %.

<!-- auto:end -->
