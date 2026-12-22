# Registre des bugs

Tenu par l'équipe ingénierie (software-engineer, qa-engineer). Chaque correction : symptôme, cause, correctif,
test de non-régression. La détection automatique tourne à chaque rafraîchissement (docs/engineering/health.md).

| Date | Symptôme | Cause | Correctif | Test |
|---|---|---|---|---|
| 2026-11-17 | Famille de vues « régime » toujours vide | Masque de validité appliqué après le décalage de publication | Masque avant le décalage (version 0.3.1) | test_regime_series_is_not_empty_on_monthly_data |
| 2026-11-17 | Refresh en échec sur l'indice des conditions financières | Une variable sans donnée exploitable vidait toutes les lignes | Variable écartée et signalée | test_fci_lite_survives_a_lagging_variable |
| 2026-11-18 | CPI « 12 mois » du desk = 13 mois (octobre 2025 non collecté) | Variation comptée en lignes | Variation en mois calendaires (desk.monthly_change) ; le modèle n'était pas touché | test_monthly_change_does_not_bridge_a_missing_month |
| 2026-11-18 | Régime affiché daté dans le futur (desk, rapport) | Série décalée par le délai de publication, dernier point affiché | Affichage limité à la date du modèle | contrôle health « regime … not dated after » |
| 2026-11-18 | Spreads souverains présentés comme quotidiens | Moyennes mensuelles BCE | Libellé explicite dans le desk | — (affichage) |
| 2026-11-18 | Fausse alerte de saut sur les titres coréens | Comparaison au proxy US le même jour alors que Séoul clôture avant New York | Proxy comparé le jour même et le suivant | test_jump_explained_by_next_day_proxy_is_not_an_anomaly |
| 2026-11-18 | Prix ajustés négatifs (SK Hynix 2000-2002) | Donnée source | Prix ≤ 0 écartés dans usd_prices | test_usd_prices_drop_non_positive_prices |
| 2026-11-18 | Vue ING sur le franc encodée sur FXF | Prévision EUR/CHF appliquée à CHF/USD | Vue corrigée à 0 (comité) | — (donnée) |
| 2026-12-15 | Plus de news ni de rafraîchissement automatique depuis le 25/11 | GitHub ne déclenche plus les `schedule:` du dépôt (les lancements manuels marchent) | Relais scheduler.yml qui lance chaque workflow à son créneau, saute un créneau déjà couvert et se relance seul (issue s'il échoue) | test_due_slots, test_already_ran_dedupes_late_schedule_and_previous_dispatch |
| 2026-12-15 | Refresh #93 en échec au push (conflits sur les fichiers régénérés) | Run en file construit sur l'ancien commit, `git pull --rebase` sans résolution | Checkout de main, scripts/ci_push.sh (rebase -X theirs, abort et nouvel essai) | — (workflow) |
| 2026-12-15 | Prime de terme ACMTP10 mensuelle (écart médian 31 j) | Lecture du premier onglet NY Fed contenant la colonne, l'onglet mensuel | Onglet avec le plus d'observations retenu | test_excel_column_prefers_densest_sheet |
| 2026-12-15 | Rapport quotidien et page santé figés au 21/11 | Boucle sur tout l'univers avec try_series, plantage sur TREND (stratégie maison sans série) | portfolio.listed() exclut les stratégies synthétiques | test_listed_excludes_in_house_strategies |
| 2026-12-15 | Flux en direct figé sur PC, animé sur téléphone | L'option système « réduire les animations » arrêtait tous les événements | Les événements avancent toujours, seules les particules décoratives sont coupées | — (affichage, vérifié dans Chromium avec reducedMotion=reduce) |

## À traiter (signalé par le comité du 16/12/2026)

| Signalé par | Symptôme | Piste |
|---|---|---|
| chief-investment-officer | La fiche `postmortems/upcoming/2026-11-18-risk-manager-1.md`, complétée par l'auteur en réunion de desk (fusion #65, 18:20 UTC), a été remise à blanc par le rafraîchissement de 18:27 ; le comité l'a restaurée depuis f5e773d | `scripts/evening_prep.py` l. 375-385 : `unlink()` puis réécriture de toutes les fiches à chaque passage ; **corrigé le 17/12** : `prep.refresh_bet_prep` rafraîchit l'en-tête GitHub et garde le texte de l'auteur ; une fiche complétée n'est plus supprimée (test `test_bet_prep_keeps_author_text`) |
| chief-investment-officer | `proposals_check` : un `metric:` en texte libre est lu comme `return` sans avertissement (T10YIE à 2,00 : naïve 1,00 au lieu d'un niveau) ; `target:` sert de référence de paire chez les auteurs (QUAL → SPY, KRE → XLF) mais est lu comme la série scorée, d'où une naïve calculée sur SPY pour un pari QUAL − SPY | Refuser ou signaler un `metric` hors `level`/`return` ; prévoir un champ `versus:` pour les paris relatifs, ou les marquer « naïve non calculable » |
| chief-investment-officer (17/12) | Alertes scanner du 17/12 sur des ETF Vanguard (VTIP z −6,7, BNDX −6,3, EDV −2,8, BND −2,6) : à exposition identique, VTIP −1,60 % contre STIP −0,13 %, BND −0,83 % contre AGG −0,40 %, EDV −3,31 % contre TLT −1,30 % (scan_universe.csv) | Distributions de fin d'année Vanguard non ajustées dans les clôtures du scanner : ajuster les dividendes ou filtrer les alertes un jour de détachement ; vérifier que les ETF de l'univers ne sont pas touchés |
| volatility-tail-strategist (17/12) | Série VIXCLS du magasin arrêtée à 23,77 le 16/12 alors que le bulletin donne 20,38 le 17/12 : la naïve de la proposition VIX du 17/12 part probablement du mauvais point ; VIXM à −5,52 % depuis l'ouverture dans bets_live.csv contre −3,7 % sur la série du dépôt | Dater le point de départ de chaque naïve dans proposals_check.csv ; aligner bets_live et la série (prix ajusté ou non ?) |
| chief-investment-officer (18/12) | **Univers touché** : le 18/12, les ETF iShares de l'univers reculent tous de 0,24 à 0,31 % (SHY −0,31, AGG −0,28, LQD −0,24, HYG −0,29, EMB −0,30, TIP −0,31) alors que leurs jumeaux Vanguard/SPDR montent (BND +0,11, VCIT +0,20, JNK +0,24) ; IGOV −3,61 contre BWX −0,34 (scan_universe.csv). Le pari `2026-11-18-risk-manager-1` a été noté à +0,37 % sur ce point (résultat inchangé : perdu) | Distribution de fin d'année non encore ajustée dans la clôture Yahoo du jour : vérifier au prochain rafraîchissement que la série est rétro-ajustée, que `fund_process.resolve` et le livre papier lisent des clôtures ajustées, et re-noter un pari si son résultat change |
| chief-investment-officer (18/12) | Livre papier depuis le 20/11 : +0,9 % dans le calcul `portfolio` du 17/12 (`paper_nav`), +3,2 % dans archive/strategy_metrics.csv à la même date | Deux définitions ou deux points de départ différents : documenter et unifier ; un seul chiffre affiché |
| chief-investment-officer (22/12) | Lignes détenues touchées par des distributions non ajustées le 22/12 : KMLM 29,56 → 28,24 (−4,5 %), dont 1,084 $ de distribution annoncée par KraneShares (3,7 % du prix) ; BIL 91,58 → 91,28 (−0,33 %), environ un mois de portage ; JNK et SRLN aussi (snapshot/live/data.parquet, synthèses taux et alternatives du 22/12) | Vérifier au prochain rafraîchissement que les séries sont rétro-ajustées ; sinon la tendance de KMLM, le livre papier et le scanner lisent une fausse baisse. Même cause que les iShares du 18/12 et les Vanguard du 17/12 : un contrôle « jour de détachement » dans le scanner éviterait trois faux signaux par an et par émetteur |
| chief-investment-officer (22/12) | Le comité du 15/12 (22:41 UTC) disposait de la clôture du S&P 500 du 14/12 (6 984,58), pas de celle du 15/12 (6 893,46) : la décision `2026-12-15-chief-investment-officer-1` a reçu une invalidation (6 910) déjà franchie le jour même | Vérifier la source et l'heure de publication de la série SPX (FRED la publie le lendemain) ; afficher en tête du dossier la date de la dernière clôture de chaque série utilisée pour un seuil |
| financials-analyst | KRE (scanner, z −2,1) n'a pas de série dans le magasin de données : la naïve du pari KRE − XLF est vide et le pari ne pourra pas être noté | Ajouter KRE au catalogue des séries ou interdire les paris hors magasin |

## À traiter (signalé par le comité du 15/12/2026)

| Signalé par | Symptôme | Piste |
|---|---|---|
| financials-analyst | Rapport, section 4 : « Goldman Sachs → US financials + » renvoie à un article sur les banques chinoises (ICBC) ; « Citi » à un article sur Jefferies et l'Inde ; « Amundi » à un article coréen sans recommandation | Attribution institution / instrument du collecteur de publications ; le consensus XLF +1,0 en dépend |
| rates-credit-analyst | IEF : vues publiées +0,1 (4 vues) dans le desk, consensus −1,0 dans le rapport | Deux agrégations différentes des mêmes vues |
| metals-analyst | Vues publiées « +0,5 » sur l'or alors que BofA et Goldman ont baissé leurs cibles | Le signe vient de cible > spot, pas de la révision ; horizons mélangés (cibles 2027-28 contre signaux à une semaine) |
| metals-analyst | Corrélations au S&P 500 du desk (GLD +0,23) non retrouvées sur les rendements quotidiens à 63 séances (0,54) | Fenêtre ou fréquence du desk à documenter |
| us-equity-analyst | z du mouvement d'un mois : S&P 500 −3,0 contre SPY −2,5 pour −8,0 % et −7,9 % | Méthode du z à documenter et unifier |
| metals-, rates-credit-analyst | « Livre papier depuis l'origine +27 % annualisé » sur un mois | Ne pas annualiser sous 6 mois |
| rates-credit-analyst | OAS HY +0,50 sur un mois dans le desk, +0,60 dans le rapport | Fenêtres différentes |
| rates-credit-analyst | IC 13 semaines de carry à +0,308 contre +0,077 sur 52 semaines | Vérifier le nombre de semaines et les valeurs extrêmes |
| volatility-tail-strategist | VIX du desk à la clôture du 11/12, S&P 500 du desk à une autre date | Aligner les dates du desk ; afficher la date de chaque série |
| financials-analyst | Desk : « −0.0 pt/an » pour LQD | Arrondi signé |
| desk (réunions du 15/12) | Scanner : EWY −13,9 % et EWT −11,0 % le 15/12 (cours Yahoo en séance), alors que SK Hynix −3,0 %, Samsung −2,2 % et USD/KRW +1,2 % le même jour ; volatilité annuelle affichée 67-69 % | Probable cotation en séance aberrante ; ne pas traiter comme un mouvement réel tant que la clôture ne le confirme pas ; filtrer les variations du scanner contre une seconde source |
| desks Macro et Taux (réunions du 15/12) | Le calendrier du bulletin macro affiche un communiqué du FOMC chaque jour du 15/12 au 29/12 | Une réunion FOMC listée une fois ; vérifier la récurrence dans config/calendar.yaml ou l'estimation des publications |
