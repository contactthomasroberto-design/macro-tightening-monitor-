# Laboratoire des stratégies — 2026-12-26

*Calculé par GitHub Actions sur données réelles, net de coûts (scripts/strategy_lab.py). Hypothèses H57 à H59 pré-enregistrées le 14/12/2026 dans docs/research_log.md. Résultats hypothétiques : backtest, pas un track record.*

## Verdicts

- **H57** (TREND protège et rapporte) : **rejetée** — Sharpe 0.02, corrélation au 60/40 -0.17, rendement moyen dans les 10 % pires semaines du 60/40 +0.17 %.
- **H58** (CRISIS paie dans les baisses) : **rejetée** — positif dans 7 baisses sur 7, rendement annuel 0.6 % contre 3.3 % pour le cash.
- **H59** (le livre avec les stratégies) : **confirmée** — drawdown maximal +1.2 pt, Sharpe +0.038 ; 2022 : -2.4 % contre -4.2 %.

## 1. Chaque stratégie et véhicule seul (hebdomadaire)

| index | from | annual return | volatility | Sharpe | max drawdown | corr 60/40 | mean in worst 60/40 weeks |
|---|---|---|---|---|---|---|---|
| TREND | 1994-02 | 0.022 | 0.099 | 0.023 | -0.321 | -0.174 | 0.002 |
| CRISIS | 1994-02 | 0.006 | 0.063 | -0.258 | -0.391 | -0.462 | 0.008 |
| DBMF | 2019-05 | 0.092 | 0.115 | 0.590 | -0.199 | 0.142 | -0.004 |
| KMLM | 2020-12 | 0.050 | 0.139 | 0.199 | -0.310 | -0.263 | 0.011 |
| CTA | 2022-03 | 0.050 | 0.177 | 0.142 | -0.222 | -0.217 | 0.005 |
| WTMF | 2011-01 | 0.011 | 0.066 | -0.022 | -0.307 | 0.144 | -0.004 |
| TAIL | 2017-04 | -0.073 | 0.136 | -0.664 | -0.549 | -0.683 | 0.027 |
| VIXM | 2011-01 | -0.179 | 0.303 | -0.549 | -0.964 | -0.736 | 0.064 |
| BTAL | 2011-09 | -0.029 | 0.157 | -0.208 | -0.523 | -0.567 | 0.025 |
| QAI | 2009-04 | 0.034 | 0.058 | 0.372 | -0.149 | 0.882 | -0.013 |
| MNA | 2009-11 | 0.027 | 0.057 | 0.254 | -0.130 | 0.529 | -0.007 |
| RPAR | 2019-12 | 0.029 | 0.127 | 0.071 | -0.295 | 0.813 | -0.023 |
| SPY | 1993-02 | 0.106 | 0.171 | 0.535 | -0.546 | 0.952 | -0.041 |
| TLT | 2002-08 | 0.033 | 0.134 | 0.185 | -0.478 | -0.109 | 0.006 |
| GLD | 2004-11 | 0.095 | 0.175 | 0.508 | -0.447 | 0.193 | -0.007 |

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
| annual return | 0.088 | 0.083 | 0.065 |
| volatility | 0.096 | 0.094 | 0.113 |
| Sharpe | 0.751 | 0.713 | 0.466 |
| max drawdown | -0.175 | -0.187 | -0.382 |
| worst 52 weeks | -0.153 | -0.173 | -0.330 |
| Calmar | 0.502 | 0.442 | 0.171 |
| tracking error | 0.064 | 0.061 | nan |
| information ratio | 0.297 | 0.230 | nan |
| beta to benchmark | 0.696 | 0.697 | nan |

Poids moyens tenus par le modèle : TREND 1.9 %, CRISIS 0.8 %, BTAL 0.7 %, VIXM 0.5 %, CTA 0.3 %.
