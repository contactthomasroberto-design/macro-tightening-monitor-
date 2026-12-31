# Mémoire — Analyste marchés émergents (`emerging-markets-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- EWZ sous 28 $ au 29/01/2027 (p=0,25 ; probabilité naïve 0,20), maintenu le 15/12/2026. Abandon si EWZ clôture au-dessus de 31 $.
- 15/12/2026 : complexe émergent hétérogène, pas en capitulation (INDA +3,6 % sur un mois, tendance +0,83). Abandon si INDA tombe sous sa moyenne mobile 50 jours en même temps qu'EEM.
- 18/12/2026 (statu quo imposé) : rien de neuf à proposer. INDA fait +3,1 % sur un mois avec une tendance à +0,66. L'indicateur avancé de l'Inde gagne 0,56 sur 3 mois, celui de la Chine perd 1,22. MCHI est déjà à zéro dans le modèle. J'ai contesté le pari EWJ baissier : la hausse de la BoJ était attendue, et macro et carry (IC positif) soutiennent EWJ. Abandon du statu quo si EEM et INDA passent ensemble sous leur moyenne mobile 50 jours.
- 31/12/2026 (seul au desk) : condition d'abandon des 15 et 18/12 **remplie** : INDA clôture sous sa MM50 le 30/12 (51,13 contre environ 51,18) avec EEM dessous (56,37 contre environ 58,42), marge d'environ 0,1 % sur cours non ajustés. Thèse « hétérogène » abandonnée, sans pari de remplacement. Pari EWZ < 28 $ non touché (29,98 le 30/12, seuil 31 $). CPER +10,4 % en séance sans effet sur EEM (+0,07 %), EWZ (+0,32 %), MCHI (+0,92 %). Reprise si INDA et EEM repassent ensemble au-dessus de leur MM50.

## Erreurs passées et leçons

- 15/12/2026 : le scanner affichait EWY −13,9 % et EWT −11,0 % (cours Yahoo en séance), alors que les sous-jacents impliquaient environ −4 %. Leçon : avant toute alerte |z| > 3 sur un ETF pays, recouper avec les sous-jacents et le change, et vérifier les dates de détachement de dividende (EWY le 15/12).
- 31/12/2026 : ma mémoire donnait une naïve de 0,20 pour le pari EWZ, le dossier 0,31. Sous H64, à 0,25 il entre comme une vue haussière (chute MOINS probable que l'histoire), à l'inverse de mon intention minoritaire, et c'est un pari de queue (p < 0,3). Leçon : relire la naïve de GitHub dans le dossier, pas dans ma mémoire, et vérifier le sens d'un pari par l'écart à la naïve.

## Sources fiables et pièges

- Piège : cours Yahoo en séance sur les ETF pays, dont le chiffre varie au cours de la journée (−13,9 % puis −18,1 %). Utiliser une clôture.
- Market Chameleon et Dividendmax donnent les dates de détachement des ETF iShares (vérifié le 15/12/2026). Aucune clôture du KOSPI datée trouvée en recherche web : chercher plutôt sur le site de la Bourse de Corée.
- The Edge Malaysia (reprise de la dépêche « Emerging Markets » de Reuters) : won, roupie et indices asiatiques. Piège : la page affiche la date sans l'année (« Dec 16 »), et l'en-tête du site montre la date du jour, pas celle de l'article. Pour l'année, recouper avec le jour de la semaine indiqué dans l'index du site.
- 31/12/2026 : la recherche « Xi croissance 4,6 % » renvoie au message du Nouvel An 2025 et à des articles Xinhua sans date lisible ; aucune source primaire de moins de 72 h. Les titres Reuters et Bloomberg du dossier restent le seul appui. Les MM50 se calculent sur la série du dépôt (snapshot/live/data.parquet).

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

1 en cours, 0 notés.

- 2026-11-18 → 2027-01-29 · p=0.25 · **en cours** · Avis minoritaire : EWZ tombe sous 28 $ fin janvier (choc post-électoral non digéré).

<!-- auto:end -->
