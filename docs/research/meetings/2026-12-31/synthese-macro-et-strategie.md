# SYNTHÈSE — Macro et stratégie — 31/12/2026 (rédigée par `us-economist` ; fonds modèle, aucune recommandation d'investissement)

*Présents : `us-economist` (statu quo) et `central-bank-watcher` (baissier). Débat : [PV](pv-macro-et-strategie.md). Tableaux : [dossier](dossier-macro-et-strategie.md), non recopiés. Séries : snapshot/live/data.parquet (relevé du 31/12, 16:52-16:55 UTC).*

## 1. Le fait du jour : le 10 ans a franchi 5,05 % en clôture

DGS10 a clôturé à **5,07 % le 29/12** (section 2 du dossier). Le 30/12, nous avions écrit que cette clôture n'était « pas mesurée ». Elle l'est maintenant, et le seuil de 5,05 % est **touché**. Deux invalidations tombent sur la même clôture :

- **le pari IEF de `macro-strategist`** (IEF > +1 % au 22/01 ; invalidation « DGS10 au-dessus de 5,05 % en clôture ») : invalidé selon ses propres termes. L'auteur était absent ; le pari n'est pas modifié et le point est signalé au comité ;
- **la décision IEF du 15/12** : elle relève du desk Taux, qui la vérifie dans sa synthèse du jour.

Les autres paris de `macro-strategist` ne sont pas touchés. T10YIE vaut 2,16 % le 30/12, à 4 pb de 2,20 %. Le taux réel est à 2,89 % le 29/12, bien au-dessus de 2,70 %. JP_10Y est à 2,77 % le 25/12, entre 2,55 et 2,90 %. Comme IEF, T10YIE et JP_10Y forment une seule exposition (leçon du 23/12), le comité doit savoir que la jambe la plus directe est tombée.

## 2. Lecture du mouvement

Sur un mois, le 10 ans gagne +13 pb. Le taux réel en prend +10, la prime de terme ACM +3, et le point mort reste à peu près stable (2,16 %). La hausse vient donc surtout du **taux réel**, autrement dit des anticipations de Fed, et non de l'inflation anticipée. La critique de `central-bank-watcher` sur ce point est retenue. Le bulletin ne signale aucune publication nouvelle. Les surprises d'activité restent à −0,24 et celles d'inflation à +0,06. Les titres du dossier (24 h) relient le mouvement au pétrole, au cuivre, à l'Iran, aux nouveaux droits de douane et à la « peur d'une hausse de la Fed » qui pèse sur l'or. Le MOVE monte à 96,05 (+7,41 pt le 31/12). Une source secondaire de moins de 72 h (Stockanalysis, 29/12) donnait le 10 ans à 5,054 % en début de séance ce jour-là, ce qui concorde avec FRED.

## 3. Statu quo et scénario baissier

- **Statu quo (`us-economist`)** : les taux directeurs restent inchangés jusqu'aux réunions de janvier (Fed 4,25 % au 31/12, BCE 2,75 %, BoJ 1,48 % au jour le jour le 28/12). La thèse stagflation reste à 20 % en attendant le CPI core de décembre. Les emplois de décembre sont attendus vers le 07/01.
- **Baissier (`central-bank-watcher`)** : une hausse de la Fed confirmée en janvier, dans un choc d'offre qui pousse les taux longs sans soutenir l'activité. Le seul prix daté reste 85 % de hausse en janvier (CME FedWatch relayé le 26/12, plus de 72 h). Aucun compte rendu daté des minutes de décembre n'a été trouvé ; leur contenu n'est donc pas cité.

## 4. Paris du 31/12

- **Fed (`2026-11-18-central-bank-watcher-1`) : noté juste**, Brier 0,005. La section du comité est complétée dans [la fiche](../../postmortems/bets/2026-11-18-central-bank-watcher-1.md). Le pari est juste, mais par un événement annoncé dans son propre énoncé (hausse du 9/12, effet le 10/12). Il n'avait pas d'invalidation écrite et rien de contraire n'est arrivé. Ni la naïve ni le Brier ne mesurent un talent ; la seule mesure honnête aurait été le prix des futures le 18/11, qui n'a pas été noté. Leçon : écrire ce prix dans `market`.
- **BoJ (`-2`)** : pas encore noté. JP_CALL_D vaut 1,477-1,478 % depuis le 21/12 (dernière valeur au 28/12). Aucun fait ne change : la fiche upcoming ne reçoit aucune ligne.

## 5. Propositions

Aucune. Un pari sur le 10 ans au-dessus de son niveau serait le miroir de l'invalidation IEF et doublerait la duration du livre (AGG, SHY). Un pari Fed au-dessus de 4,40 % le 29/01 serait le consensus du prix à 85 %. Placé sous ce prix, il deviendrait une vue sur le maintien déguisée.

```yaml
proposals: []
market: "DGS10 5,07 % (29/12), réel 2,89 % (29/12), point mort 2,16 % (30/12), MOVE 96,05 (31/12) ; hausse Fed de janvier intégrée à 85 % (CME FedWatch relayé le 26/12, aucun prix plus récent)"
houses: "ING taux (04/11) IEF −0,5 ; Goldman (16/11) et J.P. Morgan AM (19/10) IEF +0,5 ; rien de moins de 72 h"
model: "AGG 28,4 % porté à 80 % par la macro (why.csv) ; toute vue baissière sur la duration irait contre AGG mais doublerait l'invalidation IEF déjà touchée"
invalidation: "à relire à la prochaine séance : T10YIE au-dessus de 2,20 % en clôture et CPI core de décembre à +0,4 % m/m ou plus (paris macro-strategist) ; JP_10Y sous 2,55 % ; statu quo abandonné si une banque centrale bouge hors réunion"
```

Aucun pari, aucune décision, aucun paramètre modifié.
