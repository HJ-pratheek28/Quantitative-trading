# Project Ladder — From First Notebook to Research Capstone

Projects are evidence of skill, not decorations. Each project must include a README, environment lockfile, tests, data provenance, baseline, experiment log, limitations and a short demo.

## Level 0 — Computational foundations (Year 1)

### P0.1 Probability simulator
- **Build:** simulate Bernoulli, binomial, normal, Poisson and correlated random variables.
- **Learn:** sampling, expectation, variance, LLN, CLT, covariance.
- **Validation:** compare empirical estimates to theoretical values; plot convergence.
- **Deliverable:** notebook + reusable Python module + tests.

### P0.2 Linear regression from scratch
- **Build:** OLS using matrix algebra and gradient descent.
- **Learn:** loss functions, gradients, conditioning, regularization.
- **Validation:** compare with NumPy least squares / scikit-learn; test synthetic edge cases.
- **Deliverable:** derivation notebook, implementation, residual diagnostics.

### P0.3 Market data quality inspector
- **Build:** load public historical data and report duplicates, gaps, timezone issues, outliers and corporate-action caveats.
- **Learn:** time series, data contracts, SQL, data provenance.
- **Validation:** inject known data defects and confirm detection.
- **Deliverable:** CLI report + schema + tests.

## Level 1 — Quant methods (Year 2)

### P1.1 Time-series laboratory
- **Build:** simulate AR/MA/ARMA processes; fit models and diagnose residuals.
- **Learn:** stationarity, autocorrelation, estimation, forecasting.
- **Validation:** compare naive, mean, AR and ARIMA baselines on chronological splits.
- **Deliverable:** experiment report with forecast errors and residual checks.

### P1.2 Portfolio optimizer
- **Build:** mean-variance and minimum-variance portfolios with constraints.
- **Learn:** covariance estimation, convex optimization, turnover and constraints.
- **Validation:** compare equal-weight, minimum-variance and optimized portfolios; include estimation error discussion.
- **Deliverable:** tested Python package and risk report.

### P1.3 Event-driven backtester
- **Build:** chronological event loop with orders, fills, cash, positions, fees and slippage.
- **Learn:** market data semantics, execution assumptions, portfolio accounting.
- **Validation:** unit-test order lifecycle; compare a simple strategy to buy-and-hold; prevent future-data access.
- **Deliverable:** engine + strategy API + tests + reproducible report.

## Level 2 — Research engineering (Year 3)

### P2.1 Limit order book simulator
- **Build:** price-time-priority order book with add/cancel/execute events.
- **Learn:** spread, depth, queue priority, fill probability and event-driven simulation.
- **Validation:** invariants after every event; deterministic replay; stress tests.
- **Deliverable:** C++ implementation with Python analysis notebook.

### P2.2 Financial ML evaluation harness
- **Build:** temporal feature/label pipeline, baseline models, purged time-aware validation, costs and portfolio metrics.
- **Learn:** leakage, selection bias, calibration, model drift.
- **Validation:** synthetic leakage tests; compare simple baseline to ML; ablation and stability checks.
- **Deliverable:** reproducible model card and research report.

### P2.3 Execution simulator
- **Build:** compare market/limit orders and TWAP/VWAP-style schedules in a clearly specified simulator.
- **Learn:** implementation shortfall, impact, fill uncertainty and latency assumptions.
- **Validation:** vary spread, volatility, volume and fill model; disclose simulator limitations.
- **Deliverable:** experiment suite with confidence intervals.

### P2.4 Reinforcement learning sandbox
- **Build:** small finite-state execution environment; compare fixed heuristics, dynamic programming and RL.
- **Learn:** MDPs, reward design, policy evaluation and simulator gap.
- **Validation:** out-of-environment tests, sensitivity and multiple seeds; include a strong non-RL baseline.
- **Deliverable:** policy evaluation report; do not claim real-world profitability.

## Level 3 — Professional capstone (Year 4)

Choose one:
- Cross-sectional equity signal research with point-in-time data controls.
- Futures trend/carry/seasonality research across contracts and roll conventions.
- Options volatility surface construction, calibration and hedging simulation.
- Multi-asset portfolio construction with risk budgeting and turnover constraints.
- Market-making/execution simulation with queue position and adverse selection.
- Low-latency market-data and order-management prototype (simulation only).
- Robust financial ML study with independent replication and negative results.

## Required project report template

1. Research question and why it matters.
2. Prior art and citations.
3. Data source, rights, timestamp convention and survivorship caveats.
4. Hypothesis stated before experimentation.
5. Baseline and benchmark.
6. Mathematical model and assumptions.
7. Implementation architecture and tests.
8. Chronological split and leakage controls.
9. Fees, spread, slippage, market impact and capacity assumptions.
10. Results with uncertainty and robustness checks.
11. Failure modes, negative findings and limitations.
12. Reproduction instructions and exact environment.
13. 5-minute demo and 10-minute oral defense.

**Hard rule:** a backtest is not proof of a tradable edge. Treat every strategy as a hypothesis that can be rejected.
