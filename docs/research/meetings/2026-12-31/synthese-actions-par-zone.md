# SYNTHÈSE — Actions par zone — 31/12/2026 (rédigée par `emerging-markets-analyst`, seul ; fonds modèle, aucune recommandation d'investissement)

*Débat : [PV](pv-actions-par-zone.md). Tableaux : [dossier](dossier-actions-par-zone.md), non recopiés. Séries : snapshot/live/data.parquet (relevé du 31/12 ; cours du 31/12 en séance). Le desk ne s'était pas réuni le 30/12 ; les autres membres sont absents et leurs paris ne sont pas relus ici.*

## 1. Fait nouveau : le dernier pilier de la thèse « hétérogène » est tombé

**INDA a clôturé sous sa moyenne mobile 50 jours le 30/12**, à 51,13 contre une moyenne d'environ 51,18. EEM était déjà sous la sienne, à 56,37 contre environ 58,42. Ma condition d'abandon du 15/12, reprise dans le statu quo du 18/12 (« INDA sous sa MM50 en même temps qu'EEM »), est donc remplie. J'abandonne la thèse d'un complexe émergent hétérogène, pas en capitulation. La marge est d'environ 0,1 %, sur des cours et non des rendements totaux, en fin d'année. L'abandon porte sur une lecture, pas sur un pari : rien n'est proposé à sa place.

## 2. Invalidation du pari ouvert du membre

- **EWZ < 28 $ au 29/01** (`emerging-markets-analyst`, p=0,25) : la condition d'abandon (EWZ au-dessus de 31 $ en clôture) n'est pas touchée, avec 29,98 le 30/12. Deux points sont signalés au comité, et le pari n'est pas modifié :
  - la naïve du dossier (0,31) diffère de celle de ma mémoire (0,20) ;
  - sous H64, le pari entre comme une vue **haussière** : la chute est jugée MOINS probable que l'histoire, avec 6 points d'écart, à l'inverse de l'intention minoritaire de novembre. À 0,25, c'est aussi un pari de queue selon les règles actuelles, qui lui sont postérieures.

## 3. Cuivre : aucun effet visible sur nos ETF

CPER fait +10,4 % en séance (z +5,0). Le dossier demande de recouper la cote, et le desk Secteurs la traite. DBB (+3,5 %) et COPX (+7,8 %) confirment qu'une partie du mouvement est réelle. EEM fait +0,07 %, EWZ +0,32 % et MCHI +0,92 %, tous en séance. Même EWZ, le canal minier naturel, ne réagit presque pas : rien à en tirer.

## 4. Chine et Inde

Les titres Reuters et Bloomberg du dossier (24 h) rapportent une croissance d'environ 4,6 % annoncée par Xi. L'indicateur avancé OCDE de la Chine perd 1,22 sur trois mois. MCHI reste à 0 % dans le modèle (tendance 100 %). La roupie baisse pour la neuvième année (Reuters, dossier). Une recherche web n'a donné aucune source primaire datée de moins de 72 h : rien n'est cité.

## 5. Contre-thèses

- **Statu quo** : une seule clôture à 0,1 % sous la moyenne, sur des volumes de fin d'année, ne fait pas un régime. Le CLI de l'Inde monte encore (+0,56 sur trois mois). Il faudrait attendre une deuxième clôture.
- **Baissier** : avec le dollar à 107,38, le 10 ans à 5,07 % et un taux réel au percentile 99, tout le bloc émergent suit le dollar. Ce risque est déjà porté par UUP et par le pari DXY du desk Taux et changes.

## 6. Propositions

Aucune. Un pari EEM ou INDA négatif suivrait une tendance déjà acquise : c'est le consensus du modèle, pas une idée. Un pari EWZ doublerait le pari ouvert, et un pari dollar relève d'un autre desk, où il serait un doublon.

```yaml
proposals: []
market: "EEM 56,37 et INDA 51,13 au 30/12, tous deux sous leur MM50 ; EWZ 29,98 ; CPER +10,4 % en séance le 31/12 sans effet sur EEM, EWZ ni MCHI ; DXY 107,00 (30/12)"
houses: "BlackRock (09/11) EEM +1 ; Amundi (05/11) EEM +0,5 ; J.P. Morgan AM (19/10) EEM −0,5 ; HSBC (20/10) MCHI +1, EWZ +1, INDA −1 ; rien de moins de 72 h"
model: "MCHI 0 % (tendance 100 %) dans why.csv ; aucune autre ligne émergente ; la tendance du complexe est déjà négative"
invalidation: "lecture « hétérogène » reprise si INDA et EEM repassent ensemble au-dessus de leur MM50 en clôture ; pari EWZ abandonné si EWZ clôture au-dessus de 31 $"
```

Aucun pari, aucune décision, aucun paramètre modifié.
