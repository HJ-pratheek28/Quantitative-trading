# Four-Year Curriculum — 208 Weekly Milestones

The plan assumes approximately **15 hours/week**: 7 hours quant, 7 hours CS/placements, 1 hour review. Each week is a milestone, not a rigid daily timetable. If a university exam or internship requires more time, shift the calendar; do not compress prerequisites to preserve a date.

## Milestone protocol

For each week:
1. **Learn:** lectures / chapter / notes from the resource map.
2. **Derive:** write key results from assumptions, not copied notes.
3. **Solve:** complete a small, recorded problem set.
4. **Implement:** code at least one concept or experiment.
5. **Explain:** record a short oral explanation and answer "why does this fail?"
6. **Review:** score mastery and plan remediation.

Use the following weekly rhythm as a template: 3 quant sessions (about 7h), 3 CS/placement sessions (about 7h), and one short review (about 1h). A session may be 45–90 minutes.

---

# Year 1 — Foundations

**Outcome:** reliable mathematical, statistical and programming foundations; solid undergraduate CS placement base; first reproducible market-data projects.

## Semester 1 — Weeks 1–26: calculus, linear algebra, Python/C++, CS fundamentals

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 01–02 | Diagnostic; functions, graphs, algebra, logarithms, exponentials. Deliverable: prerequisite notebook. | C++ setup, compiler, Git/GitHub, terminal; 20 easy implementation exercises. |
| 03–04 | Limits, continuity, derivatives; derivative as local sensitivity. | C++ control flow, functions, arrays, strings; complexity analysis. |
| 05–06 | Differentiation rules, chain rule, Taylor approximation, optimization intuition. | Pointers, references, memory, structs/classes; debugging with sanitizers. |
| 07–08 | Integration, FTC, substitution, integration by parts; numerical integration. | STL vector, string, pair, map, set, stack, queue; 25 pattern problems. |
| 09–10 | Multivariable functions, partial derivatives, gradients, Hessians. | Recursion, binary search, sorting, two pointers, sliding window. |
| 11–12 | Vectors, matrices, linear systems, rank, span, basis, linear transformations. | Linked lists, trees, heaps, hashing; 25 problems with complexity notes. |
| 13–14 | Orthogonality, projections, least squares, Gram–Schmidt. | Graph representations, BFS, DFS, topological sort; 20 problems. |
| 15–16 | Determinants, eigenvalues/eigenvectors, diagonalization, SVD intuition. | OOP, templates, STL algorithms, unit testing and CMake basics. |
| 17–18 | Probability axioms, counting, conditional probability, Bayes' rule. | Python core, functions, modules, exceptions, virtual environments. |
| 19–20 | Discrete random variables, expectation, variance, common distributions. | NumPy arrays, broadcasting, vectorization, plotting; reproduce math examples. |
| 21–22 | Continuous distributions, density/CDF, transformations, joint distributions. | Pandas, data cleaning, CSV/Parquet basics, SQL SELECT/JOIN/GROUP BY. |
| 23–24 | Covariance, correlation, conditional expectation, LLN and CLT. | OS/process/thread basics, shell scripting, Git branching and pull requests. |
| 25–26 | Semester synthesis: simulate distributions and estimate risk metrics. | DSA checkpoint, SQL mini-project, technical explanation recording. |

## Semester 2 — Weeks 27–52: statistics, algorithms, databases and finance literacy

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 27–28 | Descriptive statistics, sampling, estimators, bias/variance, consistency. | DSA arrays/strings/hash maps; 15–20 timed problems. |
| 29–30 | Likelihood, MLE, method of moments, confidence intervals. | SQL schema design, keys, normalization, constraints, transactions. |
| 31–32 | Hypothesis testing, p-values, power, multiple testing and effect sizes. | OS processes, threads, synchronization, deadlocks. |
| 33–34 | Simple/multiple linear regression, residuals, assumptions, diagnostics. | Networking: TCP/IP, DNS, HTTP, sockets; build a simple client/server. |
| 35–36 | Matrix formulation of OLS, regularization intuition, cross-validation. | DSA trees, heaps, binary search trees, greedy patterns. |
| 37–38 | Numerical methods: floating point, conditioning, root finding, interpolation. | C++ memory model, RAII, smart pointers, move semantics. |
| 39–40 | Optimization: convexity, gradients, constraints, Lagrange multipliers. | DBMS indexing, query plans, isolation levels, transactions. |
| 41–42 | Financial-market vocabulary: instruments, exchanges, orders, bid/ask, returns. | Python data pipeline: download/import, validate, transform, store. |
| 43–44 | Return arithmetic, compounding, log returns, volatility, drawdowns. | DSA graphs, shortest paths, union-find; timed practice. |
| 45–46 | Portfolio basics: diversification, covariance, risk/return, benchmark. | OS + CN + DBMS revision; interview-style explanations. |
| 47–48 | Market data: timestamps, corporate actions, missing data, survivorship. | SQL analytics project on a documented public dataset. |
| 49–50 | Mini-research: compare simple momentum and buy-and-hold with costs. | Build tests, CLI, README, reproducible environment. |
| 51–52 | Year 1 comprehensive exam and oral defense; remediate weak areas. | DSA mock, CS core mock, resume v1, project demo. |

**Year 1 gate:** derive and implement OLS; explain conditional expectation and CLT; solve standard DSA patterns; use SQL confidently; build a clean data analysis pipeline; explain basic OS/DBMS/networking concepts.

---

# Year 2 — Quantitative methods and professional engineering

**Outcome:** understand time-series/econometrics, portfolio construction, derivatives foundations and realistic backtesting; become strong in core CS interviews.

## Semester 3 — Weeks 53–78: time series, econometrics, optimization, derivatives

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 53–54 | Stationarity, autocorrelation, white noise, time-series visualization. | DSA dynamic programming fundamentals; 15 problems with recurrence derivations. |
| 55–56 | AR, MA, ARMA; identification, estimation and residual diagnostics. | C++ STL fluency, iterators, algorithms, complexity and code review. |
| 57–58 | ARIMA, differencing, forecasting baselines, forecast evaluation. | Linux processes, permissions, pipes, signals, shell tools. |
| 59–60 | Volatility clustering, ARCH/GARCH, conditional variance. | Networking deeper: TCP congestion, UDP, sockets, latency measurement. |
| 61–62 | Stationarity tests, unit roots, cointegration, spurious regression. | DBMS indexing, B-trees, query optimization and transaction isolation. |
| 63–64 | Econometric inference, heteroskedasticity, autocorrelation, robust errors. | DSA graphs, shortest paths, MST, advanced greedy and DP. |
| 65–66 | Convex optimization, quadratic programming, constrained portfolios. | C++ templates, concurrency primitives, thread safety and profiling. |
| 67–68 | Numerical linear algebra, condition numbers, iterative solvers. | Build a tested portfolio-optimization library in Python/C++. |
| 69–70 | No-arbitrage, forwards, futures, options, put-call parity. | API design, REST, FastAPI, testing and documentation. |
| 71–72 | Binomial pricing, risk-neutral valuation, replication and hedging. | System design basics: caching, queues, databases, observability. |
| 73–74 | Black–Scholes assumptions, Greeks, implied volatility. | SQL window functions, query tuning, data modeling. |
| 75–76 | Monte Carlo pricing, variance reduction, convergence. | Implement benchmarked numerical routines in C++. |
| 77–78 | Semester project: time-series forecast and portfolio-risk report. | DSA + OS/DBMS/CN mock interviews. |

## Semester 4 — Weeks 79–104: market structure, backtesting, risk and data engineering

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 79–80 | Exchanges, order types, limit order books, auction mechanisms. | Operating systems: virtual memory, paging, file systems. |
| 81–82 | Spread, depth, liquidity, adverse selection, market impact. | C++ profiling, cache locality, memory allocation and benchmarks. |
| 83–84 | Execution algorithms: TWAP, VWAP, POV; implementation shortfall. | Build a streaming ingestion service and tests. |
| 85–86 | Backtest architecture, event time, signal timing, portfolio accounting. | Data structures for event processing; queues and heaps. |
| 87–88 | Transaction costs, spread, fees, slippage, borrow and funding. | Docker, Linux deployment, CI workflows and logs. |
| 89–90 | Leakage, look-ahead, survivorship, selection bias, data snooping. | DSA advanced DP and graph revision. |
| 91–92 | Walk-forward evaluation, purged/embargoed validation concepts. | SQL performance and data pipeline reliability. |
| 93–94 | Risk: VaR, expected shortfall, stress tests, scenario analysis. | Distributed systems foundations, consistency, failure handling. |
| 95–96 | Portfolio constraints, turnover, capacity, concentration, drawdown. | Rust fundamentals: ownership, borrowing, lifetimes, error handling. |
| 97–98 | Multi-asset overview: equities, futures, FX, rates, commodities. | Rust CLI/data parser; compare with Python/C++ implementation. |
| 99–100 | Pairs/stat-arb foundations; cointegration caveats and regime risk. | System design interview: market-data and order-management service. |
| 101–102 | Strategy research project with benchmark, costs, validation and report. | Internship applications, resume review, mock coding rounds. |
| 103–104 | Year 2 exam, oral defense and code audit. | Placement readiness audit and remediation sprint. |

**Year 2 gate:** fit and diagnose ARIMA/GARCH models; explain cointegration pitfalls; price simple derivatives; implement a cost-aware event-driven backtest; articulate market microstructure; demonstrate strong CS fundamentals.

---

# Year 3 — Financial ML, systematic research and low-latency foundations

**Outcome:** conduct defensible ML research on financial data; understand execution and market microstructure; build robust performance-aware systems.

## Semester 5 — Weeks 105–130: financial ML and deep learning

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 105–106 | ML workflow, leakage, temporal splits, baselines, feature provenance. | Advanced DSA: DP optimization, tries, segment trees and graphs. |
| 107–108 | Linear/logistic models, regularization, calibration, decision thresholds. | C++ concurrency, atomics, memory ordering, race detection. |
| 109–110 | Trees, random forests, gradient boosting; feature importance caveats. | Linux perf tools, flamegraphs, CPU/memory profiling. |
| 111–112 | Feature engineering for time series; lagging, rolling windows, labels. | Rust traits, generics, async fundamentals, testing. |
| 113–114 | Cross-validation for temporal data; nested selection and overfitting. | Build robust ETL with schema validation and data quality checks. |
| 115–116 | Imbalanced outcomes, precision/recall, ROC/PR, utility-aware metrics. | SQL analytics and query tuning practical. |
| 117–118 | PCA, factor models, dimensionality reduction, latent structure. | Numerical programming and optimized matrix operations. |
| 119–120 | Neural network fundamentals, backpropagation, optimization. | PyTorch training loops, reproducibility, GPU basics. |
| 121–122 | Sequence models and temporal architectures; benchmark against simple models. | Build a model-serving API with monitoring and tests. |
| 123–124 | Representation learning and embeddings; regime/cluster analysis. | Distributed data processing concepts and batch/stream design. |
| 125–126 | Model interpretability, stability, drift, uncertainty and calibration. | Reliability engineering: retries, idempotency, observability. |
| 127–128 | Financial ML project: baseline → model → ablation → cost-aware evaluation. | DSA and system-design interview practice. |
| 129–130 | ML exam and oral defense; write reproducible research report. | Internship/placement applications and portfolio polish. |

## Semester 6 — Weeks 131–156: market microstructure, RL, HFT and multi-asset systems

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 131–132 | Limit order book dynamics, queue priority, order-flow imbalance. | Linux networking, kernel/user boundary, sockets and packet tools. |
| 133–134 | Execution quality, market impact models, fill probability. | C++ data structures for order books; benchmark complexity. |
| 135–136 | Event-driven simulation, discrete-event systems, latency distributions. | Multithreading, lock contention, lock-free concepts (carefully). |
| 137–138 | RL foundations: MDPs, Bellman equations, dynamic programming. | Implement generic state/action simulation in Python. |
| 139–140 | Value-based and policy-gradient methods; stability and evaluation. | GPU training pipeline and experiment tracking. |
| 141–142 | RL limitations in markets: non-stationarity, simulator gap, costs. | Build a replayable event simulator with deterministic tests. |
| 143–144 | HFT architecture: feed handling, order gateway, risk checks, monitoring. | C++/Rust performance benchmarks; profiling before optimization. |
| 145–146 | Clock synchronization, timestamping, queueing and tail latency. | Networking, serialization, memory layout and CPU cache behavior. |
| 147–148 | Futures, FX, rates, commodities and cross-asset risk. | Multi-service architecture, messaging and fault tolerance. |
| 149–150 | Volatility, options surfaces, Greeks and hedging across regimes. | Build a market-data normalization service. |
| 151–152 | Portfolio construction: factor risk, constraints, turnover and capacity. | Production quality: CI, containers, logging, monitoring. |
| 153–154 | Research project: execution or microstructure simulation. | Interview sprint: DSA, CS core, systems and behavioral. |
| 155–156 | Year 3 defense: model, simulator, performance and limitations. | Internship review; update evidence-based skills matrix. |

**Year 3 gate:** design time-aware ML evaluation; explain model leakage and non-stationarity; implement an order-book simulator; discuss RL limitations; profile C++/Rust code; defend a research result with ablations and costs.

---

# Year 4 — Advanced research and professional readiness

**Outcome:** independent research, advanced quantitative methods, production-minded engineering and a strong placement/quant interview portfolio.

## Semester 7 — Weeks 157–182: stochastic calculus, advanced derivatives and research

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 157–158 | Measure/probability foundations; sigma-algebras and convergence overview. | Advanced systems design and coding interview practice. |
| 159–160 | Markov processes, Brownian motion, martingales. | C++/Rust architecture review and code-quality audit. |
| 161–162 | Stochastic integration, Itô's lemma and SDE intuition. | Numerical simulation and testing of stochastic processes. |
| 163–164 | Risk-neutral measures, change of measure, Girsanov overview. | Build a documented derivatives-pricing library. |
| 165–166 | PDE methods, finite differences, stability and boundary conditions. | Numerical performance and parallelization. |
| 167–168 | Volatility surfaces, local/stochastic volatility overview. | Production API, data validation and deployment. |
| 169–170 | Fixed income: yield curves, duration, convexity, curve risk. | SQL + data modeling capstone. |
| 171–172 | Portfolio risk models, factor models, covariance estimation. | Distributed systems and reliability interview preparation. |
| 173–174 | Advanced time series: state-space, Kalman filtering, regime switching. | Reproducible experiment infrastructure. |
| 175–176 | Research design: hypothesis, prior art, baselines, robustness. | Open-source contribution or engineering capstone. |
| 177–178 | Independent research proposal; define data, method and failure criteria. | Quant/tech interview mock and resume revision. |
| 179–180 | Research implementation, experiment log and interim report. | Systems demo and technical communication. |
| 181–182 | Proposal defense and independent review. | Internship/graduate-role applications. |

## Semester 8 — Weeks 183–208: capstone, specialization and transition

| Weeks | Quant curriculum and deliverable | CS / placement parallel |
|---|---|---|
| 183–184 | Capstone data audit, hypothesis and baseline replication. | Final DSA and CS-core gap analysis. |
| 185–186 | Implement research method; unit/integration tests. | Production hardening, CI and documentation. |
| 187–188 | Robustness: alternate periods, instruments, costs, parameter sensitivity. | Performance benchmark and profiling report. |
| 189–190 | Statistical uncertainty, bootstrap, multiple testing and selection bias. | System design and behavioral mock interviews. |
| 191–192 | Risk/capacity/execution evaluation; define deployment constraints. | Reliability, security and operational runbook. |
| 193–194 | Independent replication and negative-result analysis. | Open-source contribution and portfolio review. |
| 195–196 | Final research paper and reproducibility package. | Interview loop simulation; revise project explanations. |
| 197–198 | Oral defense: mathematics, assumptions, implementation, failure modes. | Quant coding/math interview practice. |
| 199–200 | Specialist depth: choose one track and complete advanced reading. | Targeted placement preparation. |
| 201–202 | Final project demo; publish notebooks, code and data documentation. | Resume, GitHub, technical writing and networking. |
| 203–204 | Comprehensive quant exam and market-risk case study. | Full placement mock: DSA + CS + system design. |
| 205–206 | Career transition plan; identify skill gaps from actual role descriptions. | Applications, referrals, interview feedback loops. |
| 207–208 | Four-year review; write lifelong research agenda and next 12-month plan. | Final portfolio audit and personal development plan. |

**Year 4 gate:** present a defensible research paper and reproducible code; explain stochastic and derivatives foundations; demonstrate robust testing; pass quant math/coding and CS placement mocks.

---

# Lifelong research tracks (after Week 208)

Choose one primary track and one secondary track. Do not attempt all specializations simultaneously.

1. **Statistical arbitrage and asset pricing:** factor models, cross-sectional prediction, portfolio constraints, causal inference, alternative data.
2. **Derivatives and volatility:** stochastic volatility, rough volatility, local volatility, calibration, XVA and numerical PDEs.
3. **Market microstructure and execution:** order-flow models, queue-reactive models, optimal execution, impact, market design.
4. **HFT and systems:** feed handlers, kernel bypass concepts, NICs, clock synchronization, lock-free structures, FPGA concepts, distributed risk.
5. **Financial ML:** robust validation, representation learning, graph models, probabilistic ML, online learning, uncertainty.
6. **Reinforcement learning and control:** stochastic control, offline RL, safe exploration, simulator calibration, policy evaluation.
7. **Macro, rates and commodities:** term structure, macroeconometrics, carry, seasonality, storage and convenience yield.
8. **Research mathematics:** measure-theoretic probability, stochastic analysis, convex analysis, optimal transport, random matrices.

## Prerequisite rule

Advanced material is optional until the relevant foundations are secure. A research-level label does not imply that a topic is required for every quant role. Hiring differs across quant research, quant trading, quant development, systematic portfolio research and HFT engineering.
