# Synthèse — Macro et stratégie — 23/12/2026

*Rédigée par `central-bank-watcher`. Fonds modèle, portefeuille sur papier ; aucune recommandation d'investissement. Les tableaux restent dans le [dossier du jour](dossier-macro-et-strategie.md) ; on y renvoie par section. Détail des échanges : [pv-macro-et-strategie.md](pv-macro-et-strategie.md).*

## Verdict sur les deux alertes

- **EA_DFR (z +11,2) : décision réelle, pas une erreur de donnée.** La BCE a relevé ses taux de 25 pb le 17/12, en ligne avec l'attente (Anadolu et Newsquawk, 17/12). La série enregistre le nouveau niveau, **2,75 %, le 23/12/2026**, jour de prise d'effet (bulletin, section 2). Le desk avait lu « BCE inchangée » les 17-18/12 : erreur de lecture, pas de la série.
- **JP_CALL_D (z +9,1) : décision réelle, pas une erreur de donnée.** La BoJ a relevé son taux à 1,50 % le 18/12, par 7 voix contre 2 (MUFG, 21/12). La série montre **1,48 % le 21/12/2026**, contre 1,23 % le 16/12. L'écart d'environ 2 pb sous la cible est le même qu'avant la hausse.
- Écarts z mécaniques : un taux administré ne varie presque jamais, une marche de 25 pb ressort donc à 9 ou 11 écarts-types.
- **Pari « call rate au-dessus de 1,40 % fin décembre ».** La cible est JP_CALL_D, en niveau (archive/decisions.csv). Dernière clôture disponible : 1,48 % le 21/12, soit du bon côté avec 8 pb de marge. La naïve de 0,05 n'est pas adaptée à un événement annoncé ; ce gain ne mesurera aucun talent.

## Rien de neuf

1. Les trois hausses de décembre (Fed le 9/12, BCE le 17/12, BoJ le 18/12) étaient attendues.
2. Aucune réunion de la Fed avant le 22/01 : le calendrier quotidien de la section 7 est un artefact.
3. Le taux réel 10 ans US reste au percentile 99 (2,87 %, 21/12) ; VIX et MOVE restent au milieu de leur histoire.
4. Aucune nouvelle publication mensuelle depuis le bulletin précédent (section 1).
5. UUP (−2,6 %, 21/12) est à recouper ; il n'est pas utilisé.

## Accords

- Décisions réelles, aucune correction de donnée à demander. Une série de taux directeur se lit à sa date de prise d'effet.
- Pas de proposition : chaque idée était le consensus (EA_DFR inchangé jusqu'en février) ou un doublon (duration mondiale ; pari VGK d'un autre desk).

## Désaccords

- **Statu quo ou resserrement synchronisé.** `central-bank-watcher` : aucune surprise, la trajectoire attendue tient. `macro-strategist` : trois hausses en quinze jours, dont une BCE face à une surprise d'inflation de −2,0 écarts-types (section 5 bis), font un risque d'erreur de politique. Rien ne tranche ; pas d'OIS dans le dépôt.
- **10 ans JGB.** 2,75 % au 22/12, haut de la fourchette MUFG (2,600-2,800 %, 21/12). `macro-strategist` : MUFG juge 2,5 % trop bas si le taux terminal attendu est de 2 %. `central-bank-watcher` : 2,90 % suppose une révision du taux terminal que rien ne montre.

## À signaler au comité (paris en cours, aucun modifié)

Dernières clôtures : DGS10 5,02 % (21/12), à 3 pb de l'invalidation du pari IEF (5,05 %) ; T10YIE 2,16 % (22/12), à 4 pb de la sienne (2,20 %) ; JP_10Y 2,75 % (22/12), au-dessus de 2,55 % ; borne haute Fed 4,25 % (22/12) et taux réel 2,87 % (21/12), du bon côté. IEF, T10YIE et JP_10Y sont une seule exposition (duration mondiale) ; le scénario baissier du jour, des taux en hausse, va contre les deux premiers.

## Propositions

```yaml
proposals: []
# market : aucune donnée OIS BCE ou BoJ dans le dépôt ; les hausses du 17/12 et du 18/12 étaient
#          attendues (Newsquawk 17/12 : 2,75 % pour 2,75 % attendu ; BoJ annoncée) : rien à parier contre le prix.
# houses : aucune maison du dossier ne publie sur EA_DFR ni sur JP_CALL_D ; Morgan Stanley (16/11, FXY −1)
#          porte sur le yen, pas sur les taux directeurs.
# model  : le livre est déjà défensif (SPY −17,6 pts, AGG −11,6 pts ; dossier, « Ce que pense le modèle ») ;
#          un pari baissier de plus doublerait une exposition déjà portée.
# invalidation : sans objet.
```

## Sources

Liens complets dans le PV. Anadolu et Newsquawk (17/12), Al Jazeera (18/12) : plus de 72 h, cités seulement pour dater les décisions. MUFG Research (21/12) : moins de 72 h.
