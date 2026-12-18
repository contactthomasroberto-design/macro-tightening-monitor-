# Mémoire — Responsable recherche quantitative (`quant-researcher`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

_(thèse, date, ce qui la ferait abandonner)_

- 18/12/2026 : les paris SPY −3 %, HYG −2 % et AGG +0,5 % de `risk-manager` ne perdent pas ensemble plus que sous indépendance (rapport 1,01, 10 ans de data.parquet, fenêtres chevauchantes et sans chevauchement). SPY et HYG forment un seul pari ; AGG les couvre en partie. À revoir si un régime de corrélation actions-obligations positive s'installe (SPY-AGG 3 mois à −0,26 au 18/12).
- Questions du comité non traitées le 18/12 : VGK et EUR/USD ; QUAL contre SPY après un repli de 5 %.

## Erreurs passées et leçons

_(date, erreur, leçon)_

## Sources fiables et pièges

- 18/12/2026 : `check_proposals.get` lit un magasin moins frais que snapshot/live/data.parquet (AGG du 17/12 : 95,835 contre 95,81 ; pas de point du 18/12). Pour un point du jour, lire data.parquet directement.
- 18/12/2026 : data.parquet n'a pas de série SP500 ; l'invalidation « S&P 500 au-dessus de 7 300 » du pari SPY n'est pas vérifiable dans le dépôt.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 0 notés.

- 2026-11-18 → 2027-02-17 · p=0.52 · **en cours** · DBMF, le fonds de managed futures achetable qui bat notre version sans biais du survivant depuis 2019, finit positif d'ici mi-février.

<!-- auto:end -->
