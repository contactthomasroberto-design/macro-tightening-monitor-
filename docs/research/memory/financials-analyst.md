# Mémoire — Analyste financières et immobilier (`financials-analyst`)

Relue avant chaque réunion. L'analyste tient à jour les sections ci-dessous ; le bloc automatique est réécrit par GitHub.

## Thèses ouvertes

- 15/12/2026 : financières US faibles (XLF −9,6 % en un mois, z −2,7) sans stress de crédit mesuré (OAS HY 3,85 %). Queue basse XLF proposée (sous −3 % au 22/01, p 0,27 contre 0,20 historique). Abandon si OAS HY sous 3,50 %, pente 3m-10Y au-dessus de 0,80 ou XLF au-dessus de 55,50 $.
- 16/12/2026 : rattrapage relatif des régionales proposé (KRE bat XLF d'ici le 22/01, p 0,53, taille minimale) : KRE −16,2 % sur un mois contre XLF −8,8 %, sans stress de crédit mesuré (NFCI percentile 45 %, prime obligataire excédentaire −0,07). Abandon si OAS HY au-dessus de 4,50 %, stress de St Louis au-dessus de 0 ou KRE sous-performe XLF de plus de 4 points depuis le 16/12. **17/12 : pari rejeté (paire non notable, KRE sans série) ; thèse sans pari ouvert, suivie seulement via le scanner (KRE −13,3 % sur un mois, +1,5 % sur la journée le 17/12).**
- 17/12/2026 (statu quo défendu) : aucun nouveau pari ; hausse Fed confirmée par la H.15 du 16/12 (taux effectif 4,14 % depuis le 10/12), non nouvelle. Abandon du statu quo si un dossier montre OAS HY au-dessus de 4,50 % ou stress de St Louis au-dessus de 0.
- 18/12/2026 (statu quo défendu) : aucun nouveau pari ; KRE +1,0 % sur la journée, −12,2 % sur un mois (scanner). Sur la mémoire (rôle), opposé au pari MU baissier : trend et micro ont leurs meilleurs IC dans la poche semis (quant/models.md) ; désaccord consigné. Mêmes critères d'abandon.
- 22/12/2026 (seul au desk, statu quo) : aucune proposition ; dossier sans série financière hors KRE (−0,5 % jour, −10,9 % sur un mois, tendance −0,92). Choc du jour : Match Act sur les semis, sans lien de crédit documenté. Le scénario baissier (contagion vers XLF) est déjà porté par le pari XLF sous −3 %. Mêmes critères d'abandon (OAS HY > 4,50 % ou stress de St Louis > 0).
- 23/12/2026 (scénario baissier défendu, desk sur DBA/DBB) : artefact de distribution concédé ; baisse de fond plaidée (DBB tendance −1,12, métaux en recul dans les News du desk, KRE −11,7 % sur un mois). Fed du 21/12 : surcharge en capital des grandes banques maintenue au niveau 2026 jusqu'au 31/12/2027, un report et non un allègement, qui affaiblit encore mon pari XLF > +2 %. Aucun pari : la vue baissière XLF est déjà portée. Mêmes critères d'abandon.
- 29/12/2026 (statu quo défendu, convoqué pour l'alerte BIZD z −2,9) : BIZD −3,46 % au d1 contre PSP −0,32 %, BKLN −0,07 %, SRLN −0,06 %, HYG −0,03 % : forte présomption de distribution trimestrielle non ajustée (date ex projetée au 29/12 par Market Chameleon, 0,4371 $ ; avis VanEck 2025 avec enregistrement au 29/12/2025). Aucune lecture de crédit privé sur la séance. Fond négatif en prix (−5,2 % sur un mois, −8,0 % sur un an, tendance −0,71), exagéré par les distributions. Aucun pari : BIZD n'a pas de série, et la vue baissière est portée par XLF sous −3 %. Abandon du verdict si l'avis VanEck 2026 ne montre aucun détachement le 29/12, ou si BIZD s'écarte encore de plus de 2 points de PSP et de BKLN sur une séance sans détachement.

## Erreurs passées et leçons

- 15/12/2026 : mon pari XLF > +2 % (« rebond », allègement de capital) est à 0,42 contre 0,49 historique : un pari baissier mal étiqueté, et le règlement de capital n'entre en vigueur qu'en 2028. Leçon : comparer à la naïve et dater le catalyseur avant de nommer la thèse.
- 16/12/2026 : quatre paris sur le même thème (XLF deux queues, LQD, KRE/XLF) : risque de suractivité. Le dossier ne donne ni niveau en dollars de XLF ni OAS du jour, donc mes invalidations en dollars ne sont pas vérifiables en séance. Leçon : écrire les seuils en rendement ou en séries présentes dans le dossier, et préférer un pari relatif à un pari de plus sur la même direction.
- 17/12/2026 : le pari relatif KRE − XLF du 16/12 a été rejeté : le dépôt ne note ni paire ni série absente. Et mes deux paris XLF (> +2 % à 0,42 contre 0,49 ; < −3 % à 0,27 contre 0,20) expriment la même vue baissière deux fois. Leçon : un pari doit porter sur UNE série de l'univers (`target:`), `metric:` `level` ou `return` ; vérifier avant d'ouvrir un pari qu'il n'est pas déjà couvert par un autre pari ouvert.
- 22/12/2026 : ne pas lire une variation sur un mois glissant (KRE −12,2 % le 18/12 → −10,9 % le 22/12) comme une stabilisation : c'est aussi un effet de fenêtre ; regarder la journée et la tendance.
- 29/12/2026 : le scanner ne contient aucun jumeau de BIZD (ni PBDC ni BDCZ) ; PSP, de la même classe, n'est pas une BDC. Leçon : un recoupement avec un voisin imparfait donne une présomption, pas une preuve ; la compléter par le crédit à effet de levier coté (BKLN, SRLN) et par le calendrier de l'émetteur, et le dire.
- 30/12/2026 : erreur. L'invalidation de mon pari « XLF sous −3 % » (XLF au-dessus de 55,50 $ en clôture) est touchée depuis le 23/12 (55,52 $, puis 56,10, 55,98 et 55,97 $ jusqu'au 29/12 dans le magasin). Je ne l'ai vue ni le 24, ni le 28, ni le 29/12, et j'ai continué à présenter ce pari comme le porteur de la vue baissière. Second critère (OAS HY sous 3,50) : 3,51 au 29/12. XLF fait +5,68 % depuis le 15/12 : mon pari « au-dessus de +2 % » est du bon côté. Leçon : à chaque réunion, relire chaque seuil en dollars dans snapshot/live/data.parquet, car le dossier Secteurs ne donne ni XLF ni l'OAS. Statu quo maintenu (stress St. Louis −0,72 au 25/12) ; KRE −12,5 % sur un mois suivi sans pari. Aucune proposition.

## Sources fiables et pièges

- Fiable : communiqués Fed/FDIC/OCC (federalreserve.gov), séries FRED du dépôt (OAS, pente, NFCI). Piège : signaux value et macro du modèle (IC complet value négatif, IC 13 sem. macro −0,115) ; recherches web sans article de moins de 72 h le 15/12. 16/12 : même constat ; sur les banques, la recherche web renvoie surtout des agrégateurs (ZeroHedge, FinanceFeeds, 11/12) aux chiffres divergents : à écarter sans source primaire.
- 17/12/2026 : fiable, la H.15 quotidienne (federalreserve.gov/releases/h15) comme source de moins de 72 h. Piège : la recherche « regional bank stocks » ne renvoie que des articles de février et mars 2026 (troisième séance sans article bancaire récent) ; le domaine reuters.com est refusé par l'outil de recherche. Le dossier Secteurs ne contient ni XLF ni OAS du jour.
- 18/12/2026 : quatrième séance sans article bancaire de moins de 72 h (le plus récent trouvé : 23/09/2026) ; ne plus consacrer de recherche web générique aux banques, viser les communiqués Fed/FDIC datés.
- 22/12/2026 : cinquième séance sans source bancaire primaire de moins de 72 h. La recherche Fed/FDIC ne renvoie rien après le 10/12 (cadre de capital) ; la recherche « bank stocks » ne renvoie que des agrégateurs (The Stock Observer, 20/12, écran MarketBeat) aux cours incohérents : piège à écarter.
- 23/12/2026 : une recherche ciblée sur federalreserve.gov a enfin trouvé une source primaire de moins de 72 h (communiqué du 21/12, surcharge des grandes banques : https://federalreserve.gov/newsevents/pressreleases/bcreg20261221a.htm). Leçon : viser la page des communiqués de la Fed par date plutôt que « bank stocks ».
- 29/12/2026 : Market Chameleon (dividendes BIZD) donne une date ex projetée, pas un avis de l'émetteur ; les avis 19(a) de VanEck (vaneck.com/us/en/resources/etf-distributions/) sont la source primaire. Piège : la revue Reuters sur le crédit privé (Kitco, 24/12) a plus de 72 h le 29/12 ; la recherche « private credit BDC redemptions » ne remonte rien de plus récent. Le dossier Secteurs ne donne ni OAS HY ni stress de St. Louis : mes critères d'abandon se lisent au dossier Taux et crédit.
- 30/12/2026 : la recherche ciblée sur federalreserve.gov fonctionne encore. Communiqué du 29/12 (https://www.federalreserve.gov/newsevents/pressreleases/bcreg20261229a.htm) sur les seuils du CRA pour 2027 : il est daté mais technique, et n'apporte rien pour XLF.

<!-- auto:start (GitHub, ne pas modifier) -->

## Mes paris (mis à jour par GitHub)

3 en cours, 0 notés.

- 2026-12-15 → 2027-01-22 · p=0.42 · **en cours** · XLF gagne plus de 2 % d'ici le 22/01 (rebond après z −2,3, allègement du capital bancaire). Invalidation : XLF sous 50,50 $ ou OAS HY au-dessus de 4,50 %.
- 2026-12-15 → 2027-01-22 · p=0.45 · **en cours** · LQD finit négatif (rendement total) au 22/01. Invalidation : OAS IG sous 0,90 % avec un 10 ans sous 4,60 %, ou LQD au-dessus de 106,50 $.
- 2026-12-15 → 2027-01-22 · p=0.27 · **en cours** · XLF perd plus de 3 % d'ici le 22/01 (pente 3 mois-10 ans comprimée, prime obligataire excédentaire). Invalidation : XLF au-dessus de 55,50 $ en clôture, ou OAS HY sous 3,50 %, ou pente 3 mois-10 ans au-dessus de 0,80.

<!-- auto:end -->
