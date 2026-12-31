# SYNTHÈSE — Desk « Secteurs » — 31/12/2026

*Fonds modèle, portefeuille sur papier : aucune recommandation d'investissement. Rédigée par `metals-analyst`. Chiffres : [dossier](dossier-secteurs.md), [PV](pv-secteurs.md), scan_universe.csv, snapshot/live/data.parquet (clôtures du 30/12 ; le 31/12 à 16:53 UTC = point de séance).*

## Le cuivre : un mouvement réel, de nature réglementaire

Le dossier demandait de recouper CPER (+10,4 %, z +5,0). Trois émetteurs montent le même jour : CPER (Comex) +10,4 %, COPX (mineurs, Global X) +7,8 %, DBB (LME, Invesco) +3,5 %. FCX, hors scanner, prend 11 à 12 % avant l'ouverture selon la presse. Une distribution ferait baisser la cote, pas monter. **Le mouvement est réel.**

L'écart est ordonné, Comex devant les mineurs et loin devant le LME : c'est une prime américaine. Cause datée : droit de 15 % sur le cuivre raffiné importé dès le 01/01/2027, porté à 30 % en 2028 ([Unusual Whales, 31/12](https://unusualwhales.com/news/freeport-mcmoran-stock-jumps-premarket-copper-tariff-2026-12-30) ; [ZeroHedge, 31/12](https://www.zerohedge.com/markets/futures-slide-oil-and-copper-soar-trump-rings-out-2026-iran-strike-threat-metal-tariffs) : Comex jusqu'à +18 % en séance, LME revenu de +9 % à environ +2 %). Limite : c'est de la presse agrégée, pas le texte du décret.

## Invalidations relues contre la clôture du 30/12

- **CPER positif au 15/01** : 32,55 $ (+3,3 % depuis le 15/12), 35,855 $ en séance le 31/12 (+13,8 %). Non touchées : CPER au-dessus de 29,5 $, SPY à 729,61 $ au-dessus de 660 $. Du bon côté, mais pour une cause autre que le rebond écrit.
- **GLD au-dessus de −2 %** : 322,23 $ (environ −5,0 %), contre le pari ; non touchées (GLD au-dessus de 310 $, taux réel 2,89 au 29/12).
- **XLF > +2 %** (+5,4 %) et **LQD négatif** (−0,9 %) : du bon côté, non touchées (OAS HY 3,56, OAS IG 0,96). **XLF < −3 %** : touchée depuis le 23/12, déjà signalée.
- **MU négatif** : −13,4 % depuis le 18/12 ; non touchées.

## Post-mortem NVDA

Perdu : −9,95 % réalisé selon le code, Brier 0,303. La thèse « résultats battus » ignorait ce que la note du 18/11 disait déjà : marge guidée en baisse, HSBC à Conserver, risque d'export. Aucune invalidation n'était écrite. Le libellé vise le 17/11, alors que la cible part du 18/11. Le Brier de la naïve sur ce pari vaut 0,426 (analyst_scoreboard.csv) : l'écart à l'histoire allait dans le bon sens, la thèse écrite non.

## Désaccords

- **CPER.** `financials-analyst` : le gain tient à une prime de douane que le LME ne suit pas, et il peut se défaire si l'écart Comex-LME se referme. Admis : seul le prix est confirmé, pas la thèse.
- **Mémoire.** `semis-tech-analyst` voit dans les craintes d'inflation un risque pour le long mémoire du modèle (environ 5 points). Contre : SOXX fait +7,3 % depuis le 15/12, et aucune série ne relie le cuivre aux semis.

## Propositions

Aucune. CPER, MU et XLF sont déjà portés ; COPX, DBB et FCX sont hors univers. Un pari SOXX négatif doublerait MU, puisque SOXX couvre la mémoire dans config/portfolio.yaml.

```yaml
proposals: []
market: "Comex environ +10 % et LME environ +2 % le 31/12 après le décret (presse du 31/12) : la prime américaine est déjà dans les prix ; aucune courbe Comex-LME ni option dans le dépôt pour s'en distinguer"
houses: "aucune maison sur le cuivre dans le dossier ; HSBC neutre sur NVDA (14/11) ; mémoire à +1 (13/11)"
model: "CPER absent des lignes principales de why.csv ; mémoire longue (MU +2,0, SAMSUNG +1,7, HYNIX +1,5 pt), NVDA −1,7 pt"
invalidation: "CPER relu s'il rend sa séance du 31/12 (sous 32,55 $) ; invalidations écrites inchangées (CPER sous 29,5 $, SPY sous 660 $) ; statu quo abandonné si OAS HY au-dessus de 4,50 ; baissier mémoire abandonné si HYNIX et SAMSUNG gagnent chacun plus de 5 % depuis le 24/12"
```

## Signalements (sans modification)

- `2026-12-15-metals-analyst-2` : du bon côté pour une cause réglementaire, pas pour la cause écrite.
- Fiche NVDA : il y a un écart entre le −9,95 % du code et le point de séance du magasin (134,92 $). `data-quality-engineer` doit confirmer la clôture du 31/12.
