# PV — Macro et stratégie — 28/12/2026

*Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Entrée unique : [dossier-macro-et-strategie.md](dossier-macro-et-strategie.md) (tableaux non recopiés : s'y reporter). Présents : `central-bank-watcher` (ordre du jour : deux paris à échéance le 31/12 ; rédige la synthèse ; rôle statu quo) et `us-economist` (rôle baissier). Les paris de `macro-strategist` (IEF, T10YIE, JP_10Y) sont lus pour lui, sans rien modifier. Points précis tranchés hors dossier : série PCEPILFE et dernières clôtures DGS10, T10YIE, IEF, JP_CALL_D dans snapshot/live/data.parquet (relevé du 28/12, 17:59 UTC) ; décision 2026-12-15-chief-investment-officer-4 dans archive/decisions.csv.*

## 1. Position de `us-economist` (scénario baissier)

**Le PCE de novembre d'abord.** Le dossier donne le PCE core de novembre à +3,4 % sur un an (+3,3 % en octobre, section 5). La série PCEPILFE du dépôt, enfin chargée, donne la variation mensuelle : indice 131,710 en novembre contre 131,387 en octobre, soit **+0,246 % sur un mois** (+0,31 % en octobre). Publication BEA du 23/12 : [Fox Business, 23/12/2026](https://www.foxbusiness.com/economy/november-2026-pce-inflation) (core +0,2 % m/m, +3,4 % a/a ; global +0,1 % m/m). Article hors fenêtre de 72 h, cité pour dater la publication ; le chiffre vient du dépôt. Une recherche, aucune source de moins de 72 h.

**Conséquence pour ma thèse.** Mon critère d'abandon de la stagflation était « PCE core de novembre et CPI core de décembre sous +0,25 % m/m ». La moitié PCE est remplie, de justesse (0,246). La moitié CPI ne se lira qu'à la publication de janvier. Confiance ramenée de 25 % à 20 %, sans abandon : l'annualisé sur 3 mois reste à +3,7 % (docs/research/desk/us-economist.md) et le sur-un-an monte.

**Le scénario baissier du jour** n'est plus l'inflation qui repart mais des taux qui restent hauts pendant que l'activité ralentit : surprises d'activité US à −0,19, emplois −6 k, mises en chantier et ventes au détail sous leur tendance, taux réel 10 ans 2,86 % (percentile 99), taux hypothécaire 7,21 % (percentile 98). Actions et obligations baissent alors ensemble : SPY et AGG, la moitié du livre (why.csv). Contre-thèse : inscriptions à 181 000, WEI à 3,33 en hausse, nowcast GitHub du T4 à 2,6 %.

**IEF et T10YIE.** Le PCE n'est pas un critère d'invalidation de la décision IEF du 15/12 (IEF positif au 22/01, p=0,62) : ce sont DGS10 au-dessus de 5,05 % en clôture et le CPI core de décembre. Dernière clôture DGS10 : **5,02 % le 22/12**, à 3 pb ; non touchée. IEF vaut 90,65 au relevé du 28/12 contre 91,83 le 15/12 : la décision est du mauvais côté (environ −1,3 %). T10YIE : **2,17 % le 24/12**, invalidation 2,20 % non touchée ; un global à +0,1 % m/m par l'énergie va dans le sens du pari sous 2,00 %, mais il manque 17 pb. Candidat que j'avance : DFEDTARU au-dessus de 4,40 % le 29/01 (hausse au FOMC de fin janvier), probabilité 0,55 — sous réserve d'un prix de marché daté.

## 2. Position de `central-bank-watcher` (statu quo)

**Les deux paris à échéance (fiches complétées dans docs/research/postmortems/upcoming/).** Fed : DFEDTARU à 4,25 % au 28/12, seuil 4,10 % ; la hausse du 9/12 est faite et aucune réunion du FOMC n'a lieu avant le 31/12 (les « communiqués » quotidiens du calendrier, section 7, sont l'artefact déjà relevé le 15/12). Probabilité aujourd'hui : 0,99. BoJ : décision du 18/12 (1,50 %, 7 voix contre 2, MUFG 21/12), effet dans JP_CALL_D le 21/12 ; dernière valeur **1,478 % le 24/12**, 8 pb au-dessus du seuil, stable depuis le 21/12. Probabilité : 0,97, le seul risque étant un creux de fin d'année du taux au jour le jour, que rien n'indique.

**Ce que ces paris n'apprennent pas.** Les naïves (0,23 et 0,05) mesurent la fréquence d'un niveau sur dix ans, pas l'information disponible le 18/11 : les deux hausses étaient annoncées et intégrées. L'écart à la naïve sera grand et le Brier excellent ; ni l'un ni l'autre ne mesure un talent. Pour un événement annoncé, il faut se comparer au prix du marché au jour du pari.

**Correction de ma propre thèse.** Mon statu quo du 15/12 disait « 10 ans entre 4,75 et 5,00 %, abandon si sortie en clôture ». DGS10 a clôturé à 5,02 % les 21 et 22/12 : **la thèse est invalidée** et je l'avais laissée ouverte le 23/12. Statu quo restreint aux taux directeurs : Fed 4,25 %, BCE 2,75 % (effet le 23/12), BoJ 1,50 %, jusqu'aux réunions de janvier ; plus de fourchette sur le 10 ans.

**Recherches (deux).** BoJ : aucun résumé des opinions de décembre 2026 trouvé, résultats de 2025 ou de plus de 72 h ; seul le titre Bloomberg de la revue de presse du dossier (24 h) indique que la BoJ a relevé des inquiétudes sur la faiblesse du yen lors de la réunion de décembre. Fed : aucun FedWatch daté ; une page de marché de prédiction affiche des probabilités pour janvier mais n'a pas pu être ouverte : non citée. Je n'ai donc aucun prix de marché vérifiable pour le FOMC de janvier.

## 3. Critique croisée (un tour)

- `central-bank-watcher` à `us-economist` : votre candidat Fed n'a pas de champ `market` : sans prix daté, 0,55 peut être au-dessus ou au-dessous du marché, donc consensus ou contrarien sans qu'on le sache. Le PCE à 0,246 affaiblit d'ailleurs l'argument d'une hausse en janvier.
- `us-economist` à `central-bank-watcher` : votre statu quo est commode : il gagne tant que rien ne se passe. Une borne haute inchangée fin janvier, avec un taux réel au percentile 99 et le cœur à +3,4 %, est un pari que vous n'écrivez pas. Et la fourchette 10 ans invalidée depuis le 21/12 aurait dû être notée le 23/12.

## 4. Suite

Synthèse : [synthese-macro-et-strategie.md](synthese-macro-et-strategie.md). Aucun pari, aucune décision, aucun paramètre modifié.
