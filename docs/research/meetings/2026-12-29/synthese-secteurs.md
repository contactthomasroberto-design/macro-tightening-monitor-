# SYNTHÈSE — Desk « Secteurs » — 29/12/2026

*Fonds modèle, portefeuille sur papier. Aucune recommandation d'investissement. Rédigée par `financials-analyst` (statu quo), avec `semis-tech-analyst` (scénario baissier). Les chiffres renvoient au dossier `dossier-secteurs.md` et au PV `pv-secteurs.md`. Aucun tableau n'est recopié.*

## Données

Le dossier signale des clôtures à jour, mais l'alerte BIZD n'y figure pas : elle vient de `docs/research/alerts/latest.md`. BIZD n'a pas de série dans le magasin, et le scanner ne contient aucun autre ETF de BDC. Il n'y a pas encore de clôture de Séoul au 29/12 pour HYNIX et SAMSUNG.
## BIZD : d'abord la distribution, ensuite le crédit privé

- **Recoupement (colonne d1 de `scan_universe.csv`).** BIZD fait −3,46 %, contre −0,32 % pour PSP, le voisin le plus proche de la même classe (Invesco, capital-investissement coté). Le crédit à effet de levier coté est plat : BKLN −0,07 %, SRLN −0,06 %, HYG et JNK −0,03 %. Sur une semaine, BIZD perd 1,62 % : le mouvement tient dans la seule séance du 29/12.
- **Calendrier.** Market Chameleon projette une date ex au 29/12/2026 (0,4371 $, paiement le 31/12). C'est une projection d'agrégateur, datée du 02/11. L'an dernier, l'avis VanEck donnait une date d'enregistrement au 29/12/2025.
- **Verdict.** Forte présomption de distribution trimestrielle non ajustée, détachée le 29/12. Ce n'est pas une preuve : il manque l'avis VanEck de 2026, et PSP n'est pas une BDC.
- **Lecture du crédit privé.** Une fois l'artefact retiré, la séance ne dit rien. Le fond est négatif en prix : −5,2 % sur un mois, −8,0 % sur un an, tendance −0,71. Mais ces rendements de prix ne comptent pas les distributions, et ils exagèrent donc la faiblesse. Aucune source de moins de 72 h n'a été trouvée. La revue Reuters du 24/12 (rachats en baisse, stress des emprunteurs en hausse) sert de contexte et n'est pas chiffrée.

## Accords

- L'alerte BIZD du jour est d'abord un artefact de distribution. Elle ne justifie aucune action.
- BIZD ne peut pas être une cible : il n'a pas de série dans le magasin, donc pas de `target:`.
- **Pari NVDA (échéance 31/12).** NVDA clôture à 140,99 $ le 29/12, soit −6,45 % depuis le 18/11. Il faudrait environ +6,9 % en deux séances. Le pari est quasi perdu. Une ligne datée du 29/12 a été ajoutée à la fiche postmortem, et le pari n'est pas modifié.
- **Pari MU négatif au 22/01.** Il est du bon côté : −10,1 % depuis le 18/12, et l'invalidation (reclôture au-dessus de 859,64 $) est loin.
- **Anti-doublon.** La vue baissière sur les financières est portée par « XLF sous −3 % », celle sur la mémoire par « MU négatif ». Un pari sur HYNIX, SAMSUNG, HYG ou LQD doublerait l'un des deux.

## Désaccords

- **Le crédit privé et l'IA.** Le scénario baissier relie la faiblesse de BIZD au financement des centres de données, et donc au même choc que la mémoire : CXMT retiré de la liste noire, NAND annoncée en baisse de 8 % par TrendForce, sixième séance de baisse de Micron (News du desk). Le statu quo répond qu'aucune série ni source datée ne relie les deux, et que BKLN gagne 3,8 % sur un an. Le desk retient le statu quo. Le lien est consigné comme une hypothèse, pas comme un fait.
- **La valeur du recoupement.** Le scénario baissier note que la tendance négative de BIZD précède la séance du jour. C'est vrai, mais elle est calculée sur des prix non ajustés de quatre distributions par an.

## Ce que le desk ne propose pas, et pourquoi

Le crédit privé n'a pas de série notable ; la mémoire et les financières sont déjà pariées ; NVDA baissier irait avec le modèle (−1,7 pt, tendance à 73 %, IC +0,039 sur les semis). Aucune vue baissière nouvelle ne dépasse 0,5 dans son propre sens avec une preuve datée.

## Propositions

```yaml
proposals: []
market: "le dossier ne donne pas d'OAS ni de décote des BDC cotées ; le crédit à effet de levier coté (BKLN, SRLN, HYG au d1) n'intègre aucun choc le 29/12, et le desk n'a rien de daté pour le contredire"
houses: "aucune maison publiée sur le crédit privé ou les BDC dans le dossier ; mémoire : vendeurs de la mémoire à +1 (13/11), HSBC neutre sur NVDA (14/11)"
model: "MU +2,1, SAMSUNG +1,7, HYNIX +1,5, NVDA −1,7 (why.csv) ; aucun poids sur BIZD (hors univers) ; le scénario baissier va contre le modèle sur la mémoire, mais il est déjà porté par le pari MU"
invalidation: "verdict BIZD abandonné si l'avis VanEck de 2026 ne montre aucune distribution détachée le 29/12, ou si BIZD s'écarte encore de plus de 2 points de PSP et de BKLN sur une séance sans détachement ; statu quo abandonné si l'OAS HY dépasse 4,50 % ou si le stress de St. Louis passe au-dessus de 0"
```

## Signalements au comité (sans modification)

- Pari `semis-tech-analyst` NVDA (31/12) : −6,45 % au 29/12. Le −7,22 % écrit le 28/12 sur la fiche ne se retrouve pas dans le magasin (141,85 $ le 28/12, soit −5,9 %). À vérifier par `data-quality-engineer`.
- BIZD : la série du scanner n'est pas ajustée des distributions. Elle est hors univers, donc il n'y a pas de gel, mais il faut le signaler à `data-quality-engineer`.

## Sources

- Market Chameleon, dividendes de BIZD (projection au 02/11/2026, plus de 72 h, retenue pour le calendrier seulement) : https://marketchameleon.com/Overview/BIZD/Dividends
- VanEck, avis 19(a) de BIZD du 31/12/2025 (précédent de l'an dernier) : https://www.vaneck.com/us/en/resources/etf-distributions/bizd-19a-notice-12-31-25.pdf
- Reuters via Kitco, 24/12/2026 (plus de 72 h, contexte non chiffré) : https://www.kitco.com/news/off-the-wire/2026-12-24/private-credit-roundup-2026-closes-redemptions-ease-and-loan-stress
- CNBC, 28/12/2026 (Megaspeed) : https://www.cnbc.com/2026/12/28/singapore-megaspeed-charges-nvidia-servers.html
- Dépôt : `docs/dashboard/scan_universe.csv` (d1, w1, m1, y1, tendance), `snapshot/live/data.parquet` (NVDA, MU, HYNIX, SAMSUNG), `docs/research/alerts/latest.md`.
