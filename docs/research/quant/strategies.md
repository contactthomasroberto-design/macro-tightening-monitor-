# Laboratoire des stratégies — 2026-12-19

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/strategy_lab.py). Hypothèses H57 à H59 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record.*

## Verdicts

- **H57** (TREND protège et rapporte) : **rejetée** — Sharpe 0.19, corrélation au 60/40 -0.17, rendement moyen dans les 10 % pires semaines du 60/40 +0.17 %.
- **H58** (CRISIS paie dans les baisses) : **confirmée** — positif dans 7 baisses sur 7, rendement annuel 0.7 % contre 1.4 % pour le cash.
- **H59** (le livre avec les stratégies) : **rejetée** — drawdown maximal +0.2 pt, Sharpe +0.034 ; 2022 : +1.1 % contre -0.4 %.

## 1. Chaque stratégie et véhicule seul (hebdomadaire)

| index | from | annual return | volatility | Sharpe | max drawdown | corr 60/40 | mean in worst 60/40 weeks |
|---|---|---|---|---|---|---|---|
| TREND | 1994-02 | 0.022 | 0.099 | 0.188 | -0.321 | -0.174 | 0.002 |
| CRISIS | 1994-02 | 0.007 | 0.063 | 0.009 | -0.391 | -0.463 | 0.008 |
| DBMF | 2019-05 | 0.092 | 0.115 | 0.596 | -0.199 | 0.143 | -0.004 |
| KMLM | 2020-12 | 0.061 | 0.137 | 0.272 | -0.310 | -0.260 | 0.011 |
| CTA | 2022-03 | 0.053 | 0.177 | 0.160 | -0.221 | -0.216 | 0.005 |
| WTMF | 2011-01 | 0.011 | 0.066 | -0.028 | -0.307 | 0.143 | -0.004 |
| TAIL | 2017-04 | -0.071 | 0.136 | -0.653 | -0.549 | -0.683 | 0.027 |
| VIXM | 2011-01 | -0.178 | 0.303 | -0.545 | -0.964 | -0.736 | 0.064 |
| BTAL | 2011-09 | -0.031 | 0.157 | -0.215 | -0.523 | -0.568 | 0.025 |
| QAI | 2009-04 | 0.033 | 0.058 | 0.368 | -0.149 | 0.882 | -0.013 |
| MNA | 2009-11 | 0.027 | 0.057 | 0.252 | -0.130 | 0.529 | -0.007 |
| RPAR | 2019-12 | 0.028 | 0.127 | 0.067 | -0.295 | 0.813 | -0.023 |
| SPY | 1993-02 | 0.106 | 0.171 | 0.627 | -0.546 | 0.952 | -0.041 |
| TLT | 2002-08 | 0.033 | 0.134 | 0.228 | -0.478 | -0.109 | 0.006 |
| GLD | 2004-11 | 0.095 | 0.175 | 0.536 | -0.447 | 0.193 | -0.007 |

## 2. Les grandes baisses du S&P 500, du plus haut au plus bas

| index | TREND | CRISIS | SPY | TLT | GLD | WTMF | VIXM | QAI | MNA | BTAL | TAIL | DBMF | RPAR | KMLM | CTA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Crise financière 2007-09 | 0.271 | 0.239 | -0.552 | 0.251 | 0.239 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |
| Dette US et zone euro 2011 | 0.013 | 0.167 | -0.186 | 0.346 | 0.056 | -0.098 | 0.445 | -0.036 | -0.069 | nan | nan | nan | nan | nan | nan |
| Chine et pétrole 2015-16 | 0.020 | 0.089 | -0.130 | 0.132 | 0.029 | -0.018 | 0.232 | -0.073 | -0.021 | 0.216 | nan | nan | nan | nan | nan |
| Fed et taux, fin 2018 | -0.000 | 0.077 | -0.193 | 0.045 | 0.050 | -0.005 | 0.322 | -0.051 | -0.015 | 0.119 | 0.239 | nan | nan | nan | nan |
| Covid 2020 | 0.063 | 0.145 | -0.337 | 0.142 | -0.036 | 0.025 | 0.977 | -0.140 | -0.128 | 0.089 | 0.284 | -0.066 | -0.137 | nan | nan |
| Inflation et hausses de taux 2022 | 0.099 | 0.046 | -0.245 | -0.293 | -0.073 | -0.019 | 0.205 | -0.124 | -0.029 | 0.166 | -0.039 | 0.315 | -0.279 | 0.477 | nan |
| Droits de douane 2025 | -0.016 | 0.045 | -0.188 | 0.008 | 0.016 | -0.056 | 0.266 | -0.075 | 0.006 | 0.179 | 0.271 | -0.072 | -0.066 | -0.028 | -0.067 |

Case vide : le véhicule n'existait pas encore.

## 3. Le livre avec et sans les nouveaux instruments (walk-forward, même modèle)

| index | 0.4.0 (avec stratégies) | 0.3.2 (sans) | 60/40 |
|---|---|---|---|
| annual return | 0.091 | 0.087 | 0.065 |
| volatility | 0.095 | 0.095 | 0.113 |
| Sharpe | 0.832 | 0.798 | 0.502 |
| max drawdown | -0.174 | -0.176 | -0.382 |
| worst 52 weeks | -0.141 | -0.160 | -0.330 |
| Calmar | 0.522 | 0.493 | 0.170 |
| tracking error | 0.066 | 0.063 | nan |
| information ratio | 0.336 | 0.295 | nan |
| beta to benchmark | 0.681 | 0.695 | nan |

Poids moyens tenus par le modèle : TREND 2.2 %, BTAL 1.7 %, VIXM 0.4 %, CRISIS 0.4 %, CTA 0.4 %, WTMF 0.0 %.
