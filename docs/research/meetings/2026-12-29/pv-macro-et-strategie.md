# PV — Macro et stratégie — 29/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Entrée unique : [dossier-macro-et-strategie.md](dossier-macro-et-strategie.md) (tableaux non recopiés : s'y reporter). Présents : `central-bank-watcher` (rédige la synthèse ; rôle statu quo) et `macro-strategist` (rôle baissier). `us-economist`, membre du desk, n'a pas pris la parole ; son candidat du 28/12 est relu pour lui. Point précis tranché hors dossier : dernières clôtures DGS10, T10YIE, DFII10, IEF et JP_10Y dans snapshot/live/data.parquet (relevé du 29/12, 16:52-16:53 UTC). Fiches des paris du 31/12 non modifiées : aucun fait n'a changé depuis le 28/12 (DFEDTARU 4,25 % au 29/12 ; JP_CALL_D 1,48 % au 25/12, même niveau qu'au 24/12).*

## 1. Position de `macro-strategist` (scénario baissier)

**Le point prioritaire d'abord : mes invalidations.** Dernière clôture du 10 ans US : **DGS10 5,04 % le 24/12** (dossier, section 2 ; confirmée dans le dépôt : 5,02 les 21 et 22/12, 5,03 le 23/12, 5,04 le 24/12). La clôture du 28/12 n'est pas encore publiée. L'invalidation de mon pari IEF et de la décision IEF du 15/12 (clôture au-dessus de 5,05 %) n'est **pas touchée, mais à 1 pb**. Point mort : **T10YIE 2,17 % le 28/12**, à 3 pb de l'invalidation de 2,20 %, stable depuis le 23/12. Je le dis au comité plutôt que de défendre la thèse : les deux paris sont une seule exposition, et elle est au bord de la sortie.

**Ce qui pousse dans le mauvais sens.** Les titres de 24 h du dossier : « Treasuries Fall as Attack on Cuba Fuels Fiscal, Inflation Fears » (Bloomberg) et « How weak U.S. Treasury auctions are leading global bond markets lower » (MarketWatch). IEF valait 90,50 en séance le 29/12 (relevé de 16:53 UTC, pas une clôture) contre 90,72 le 28/12 : le marché ne retire pas les hausses, il en ajoute. Taux réel 2,87 % (24/12, percentile 99).

**Scénario baissier pour le livre.** Le 10 ans franchit 5,05 % par la prime fiscale et les adjudications, pas par l'inflation sous-jacente (CPI core +2,9 % sur un an, surprises d'inflation retombées à +0,18). SPY et AGG, la moitié du poids, baissent ensemble ; AGG est porté à 80 % par la famille macro (why.csv), qui tient le même pari que moi. Contre-thèse : VIX 15,67 et MOVE 89 (29/12) ne montrent aucun stress, spreads HY au percentile 91 de trois ans seulement.

**JP_10Y** : 2,765 % le 25/12, à 13,5 pb du seuil de 2,90 % et 21,5 pb au-dessus de l'invalidation de 2,55 %. **Taux réel au-dessus de 2,70 % mi-février** : 2,87 %, du bon côté.

**Recherches (deux).** « Treasury yields 28/12 » : aucune clôture datée de moins de 72 h, seulement des pages Kalshi illisibles et des sites de second rang ; rien de cité. « Adjudication 7 ans de décembre » : seulement l'adjudication du 25/11 ; rien de cité.

**Proposition : aucune.** Un pari sur le 10 ans au-dessus de 5,05 % serait le miroir exact de mes paris IEF et T10YIE et de la décision du 15/12 : même facteur, pas une idée nouvelle.

## 2. Position de `central-bank-watcher` (statu quo)

**Paris du 31/12.** Rien ne change : DFEDTARU 4,25 % au 29/12, pas de FOMC avant le 31/12 (les communiqués quotidiens du calendrier, section 7, sont l'artefact relevé le 15/12) ; JP_CALL_D 1,48 % au 25/12, 8 pb au-dessus du seuil. Fiches non modifiées.

**Le fait nouveau : un prix de marché pour le FOMC de janvier.** [Cointribune, 26/12/2026](https://www.cointribune.com/en/fed-markets-price-in-an-85-chance-of-another-rate-hike-in-january/) relaie les données CME FedWatch du 25/12 (via Bitcoin.com News) : **85 % de probabilité d'une hausse de 25 pb en janvier 2027**. Source secondaire, à la limite de la fenêtre de 72 h ; la tendance est cohérente avec [Coinpaper, 21/12/2026](https://coinpaper.com/40925/markets-price-in-an-83-chance-of-a-january-fed-rate-hike-what-s-driving-it) (83,8 %), cité hors fenêtre pour dater le mouvement. La page Kalshi refuse toujours la lecture (429) : non citée. Seconde recherche (procès-verbal du FOMC de décembre) : uniquement les minutes de janvier 2026 ; le titre Reuters du dossier indique seulement que les traders attendent les minutes.

**Conséquence.** Mon statu quo des taux directeurs (Fed 4,25 %, BCE 2,75 %, BoJ 1,50 % jusqu'aux réunions de janvier) tient jusqu'au 31/12, mais pour la Fed de janvier il est désormais **contraire au marché**. Le candidat de `us-economist` (DFEDTARU au-dessus de 4,40 % le 29/01, 0,55) se situe : il est 30 points sous le marché, donc un pari sur le maintien, pas sur la hausse. J'en dirais autant : PCE core à +0,246 % sur un mois, surprises d'activité à −0,19 et emplois à −6 k ne justifient pas 85 %. Mais je ne donne pas au maintien plus de 0,30 : il ne passe pas le seuil de 0,5 dans son propre sens.

**Proposition : aucune.**

## 3. Critique croisée (un tour)

- `central-bank-watcher` à `macro-strategist` : vous attendiez un retrait des hausses ; le marché en intègre une de plus à 85 %. Votre thèse IEF ne tient plus que par le CPI de janvier, et à 1 pb de l'invalidation ce n'est plus une thèse, c'est une sortie en attente.
- `macro-strategist` à `central-bank-watcher` : votre statu quo est contraire au marché sans être un pari : 0,30 sur le maintien est une queue que vous n'écrivez pas. Et votre prix à 85 % vient d'un site crypto relayant un autre site : c'est mieux que rien, pas un FedWatch daté.

## 4. Suite

Synthèse : [synthese-macro-et-strategie.md](synthese-macro-et-strategie.md). Aucun pari, aucune décision, aucun paramètre modifié.
