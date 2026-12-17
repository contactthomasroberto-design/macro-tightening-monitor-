# Model changelog

Every change to a model specification, estimation sample, input set or evaluation design is
recorded here with its reason (BRIEF §2.6). Code that produces an archived forecast is frozen
within an evaluation window (one calendar month): changes merged during a window take effect
in the next window and are logged with that effective date.

| Effective window | Model | Version | Change | Reason | Commit |
|---|---|---|---|---|---|
| 2026-10 | inflation | 0.1.0 | Initial version | Project start | — |
| 2026-10 | policy | 0.1.0 | Initial version | Project start | — |
| 2026-10 | fincond | 0.1.0 | Initial version | Project start | — |
| 2026-10 | curves | 0.1.0 | Initial version | Project start | — |
| 2026-10 | growth | 0.1.0 | Initial version | Project start | — |
| 2026-10 | recession | 0.1.0 | Initial version | Project start | — |
| 2026-10 | transmission | 0.1.0 | Initial version | Project start | — |
| 2026-10 | positioning | 0.1.0 | Initial version | Project start | — |
| 2026-10 | scenarios | 0.1.0 | Initial version | Project start | — |
| 2026-10 | regimes | 0.1.0 | Initial version | Project start | — |
| 2026-11 | inflation | 0.1.1 | Euro area HICP from Eurostat (ECOICOP v2, 2025=100) instead of the discontinued ECB ICP series | Source discontinued after 2025-12 | — |
| 2026-11 | recession | 0.1.1 | Euro area recession indicator = technical recession from Eurostat real GDP (lag 135 days) | OECD-based EUROREC no longer updated | — |
| 2026-11 | growth | 0.1.1 | Survey block: Dallas Fed TMOS production index replaces Empire State current activity | Empire series removed from FRED (404) | — |
| 2026-11 | transmission | 0.1.1 | Euro Stoxx 50 and SOX optional (event study and betas run without them when Yahoo is unavailable); S&P 500 falls back to FRED SP500 (about 10 years) | Yahoo rate limits | — |
| 2026-10 | history | 0.1.0 | Initial version (Global Macro Database cycles, base rates, current position) | New module | — |
| 2026-11 | policy | 0.1.1 | Fed priced path from the Atlanta Fed Market Probability Tracker when fresh (else the dated assumption, else the 2Y yield); BoJ priced proxy from the MOF 2Y JGB yield; JP policy rate from the BoJ API | Fresher, published market pricing | — |
| 2026-11 | curves | 0.1.1 | Japan 10Y daily from the MOF instead of the monthly OECD series | Freshness | — |
| 2026-11 | markets | 0.1.0 | Initial version: cross-asset monitor, stress index, regimes, correlations, sensitivities, curve recession probit | Markets tab | — |
| 2026-11 | markets | 0.2.0 | Universe unchanged; dashboard gains stress testing and recession-signal pages fed by new modules | Markets tab extension | — |
| 2026-11 | leading | 0.1.0 | Initial version: five recession probits (10Y-3M, near-term forward spread proxy, EBP, combinations) with pseudo-out-of-sample evaluation | Recession signals from markets | — |
| 2026-11 | stress_test | 0.1.0 | Initial version: conditional-normal scenarios, coverage backtest, historical episodes and analogs, principal-component factors | Stress testing | — |
| 2026-11 | scenarios | 0.2.0 | Unemployment noise bootstrapped from expansion quarters only | With recession quarters in the noise, the no-shock path triggered the Sahm signal 43% of the time (16% after); research log H24 | — |
| 2026-11 | stress_test | 0.2.0 | Student-t option for conditional scenarios (degrees of freedom from the median excess kurtosis); coverage reported for both | Research log H23 | — |
| 2026-11 | backtest | 0.1.0 | Initial version: Fed rule against the 1-year yield, inflation combination against the SPF; DM and encompassing tests | Does the model beat the market? | — |
| 2026-11 | forecast_book | 0.1.0 | Initial version: 13-week directional probabilities from momentum, value and carry, pseudo-OOS scores, live archive | Measurable record | — |
| 2026-11 | markets | 0.3.0 | Removed the regime forward-moves table (in-sample, no |t| above 2, used by no decision) | Remove what serves no decision | — |
| 2026-11 | stress_test | 0.3.0 | Removed the PCA factor view from the bundle and the app (H19 rejected; no decision used it) | Remove what serves no decision | — |
| 2026-11 | backtest | 0.2.0 | Real-time Fed rule backtest on ALFRED vintages (runs once FRED_API_KEY is set, H26); inflation interval coverage, normal and empirical (H25) | Real-time discipline; honest bands | — |
| 2026-11 | portfolio | 0.1.0 | Initial version: Black-Litterman balanced portfolio against 60/40, trend/macro/micro views, Ledoit-Wolf, drawdown overlay, semiconductor conviction sleeve, paper book and hourly monitor | Systematic portfolio requested by the owner | — |
| 2026-11 | portfolio | 0.2.0 | News: FinBERT headline scoring (relevance² × novelty² × credibility × freshness), point-in-time archive, per-name GDELT tone views behind the pre-registered H32 gate; comparison with equal weight, minimum variance, ERC and HRP | News primordial for the owner; validate before using | — |
| 2026-11 | portfolio | 0.3.0 | Alternative-fund mandate: 51 global instruments, long/short with gross ≤ 160%, weekly rebalancing with costs and borrow in a convex optimiser, regime, value, carry and dated house-view families, synthetic S&P 500 put tail hedge, factor exposures, market scanner, research tracker, evening report | Owner's mandate: a fund that can buy, sell, short and use complex vehicles | — |
| 2026-11 | portfolio | 0.3.1 | Bug fix: `regime_series` applied its validity mask after shifting the dates by the publication lag, so the mask never aligned and the regime series was empty on every input; the regime-conditional view family (confidence 0.15, pre-registered) never contributed. The mask is now applied before the shift. Also adds diagnostics (risk budget, style exposures) and candidate signals at confidence 0 | Restores the pre-registered v0.3 specification; every v0.3 result before this fix (H33-H44 of 2026-11-17) was obtained without the regime family and is re-run on 0.3.1 | — |
| 2026-11 | backtest | 0.2.1 | Portfolio backtests re-run with the regime family restored (portfolio 0.3.1) | The regime series was empty before the fix | — |
| 2026-11 | portfolio | 0.3.2 | New view family `committee`: the CIO decisions of the nightly investment committee (archive/decisions.csv) enter Black-Litterman as stances direction × (2p − 1) from their date to their horizon, at confidence 0.05, then 0.05 + 0.10 × Brier skill once 20 decisions are scored (0 if the skill is negative, cap 0.15) | Owner request: apply the committee's results to the book, with a weight earned by its track record (H52); no effect on the backtest (no decisions before 2026-11-17) | — |
| 2026-12 | portfolio | 0.4.0 | In-house strategies TREND (global trend, time-series momentum on 17 markets) and CRISIS (downturn protection), held like instruments (synthetic: true, NAV built point in time in usd_prices); seven alternative vehicles (CTA, WTMF, QAI, MNA, RPAR, BTAL, VIXM); alternative sleeve cap 0.15 → 0.35 | Owner decision: use trend-following, systematic and downturn strategies like a hedge fund; verdicts H57-H59 to follow (scripts/strategy_lab.py) | — |
| 2026-12 | portfolio | 0.4.1 | Published house views leave Black-Litterman (confidence 0.10 → 0); they stay a mandatory reading for the analysts, the desk meetings and the committee (config/house_views.yaml, desk coverage table). Complexity budget 8 → 7 families | Owner decision 2026-12-15: a family that cannot be backtested (views exist only since 2026) should not move the book | — |
| 2026-12 | portfolio | 0.4.2 | Committee stance measured against history (H64): direction × 2 × (p − naive), naive = historical frequency of the same event at the decision date (forecast_check.naive_probability); a bet with a non-zero threshold and no price history is left out | Owner decision 2026-12-16: the former direction × (2p − 1) ignored the threshold and read e.g. « VIXM below −5 % at 0.38 » as a bullish view. Live effect on 18/12: SPY +0.20 → −0.51, SHY +0.16 → +0.49, VIXM −0.25 → −0.05, IEF +0.24 → +0.17 (committee confidence 0.05) | — |
| 2026-12 | portfolio | 0.4.3 | TREND sized on its covariance (H68): raw position = signal / 60-day volatility, the sleeve scaled to its 10% target on a Ledoit-Wolf covariance of the last 252 daily returns, instead of target/√n per market (correlated markets counted as independent). Signal, markets and costs unchanged | Construction lab 17/12/2026, since 1994: volatility 12.1% → 10.4% (target 10%), Sharpe 0.167 → 0.187, max drawdown −39.8% → −32.8%; model without picks: Sharpe 0.580 → 0.573 (no material effect) | H68 pre-registered; owner go of 17/12 |
