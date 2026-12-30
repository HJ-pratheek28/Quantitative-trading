# Research Protocol and Lifelong Track

## The research loop

1. **Question:** define a narrow, falsifiable question.
2. **Prior art:** search papers, textbooks and existing implementations.
3. **Hypothesis:** state expected direction and mechanism before running tests.
4. **Data audit:** source, licensing, timestamps, revisions, missingness and survivorship.
5. **Baseline:** simple, transparent model or no-skill benchmark.
6. **Method:** define labels, features, universe, constraints and decision timing.
7. **Validation:** chronological splits, walk-forward tests, nested selection where needed.
8. **Costs:** fees, spread, slippage, market impact, borrow, funding and capacity.
9. **Uncertainty:** confidence intervals, bootstrap where appropriate, sensitivity and multiple-testing awareness.
10. **Ablation:** remove components and test alternate assumptions.
11. **Reproduction:** fixed environment, data manifest, config and deterministic run instructions.
12. **Communication:** concise paper, limitations, code review and oral defense.

## Research anti-patterns

- Random train/test split on dependent time series without justification.
- Using revised or future-known data as if it were available at decision time.
- Selecting features, parameters or universes after inspecting final test performance.
- Ignoring delisted assets, contract rolls, corporate actions, borrow constraints or exchange calendars.
- Assuming fills at mid-price or close without execution evidence.
- Reporting only the best strategy or best parameter configuration.
- Treating Sharpe ratio as sufficient evidence.
- Using RL because it sounds advanced rather than because the problem formulation justifies it.
- Equating low latency in a local benchmark with production HFT readiness.

## Paper reading template

- Citation / link:
- Research question:
- Main contribution:
- Data and sample:
- Assumptions:
- Model / identification strategy:
- Baselines:
- Evaluation:
- Main result:
- Limitations:
- Reproduction attempt:
- What would falsify the claim?
- Follow-up question:

## Lifelong cadence

After the four-year roadmap:
- Read one relevant paper every 1–2 weeks.
- Reproduce one result every quarter.
- Write one research memo every quarter.
- Contribute to a relevant open-source project at least twice a year.
- Revisit mathematical foundations when a paper exposes a gap.
- Keep a living bibliography and research question backlog.

## Responsible use

Use public data within its license and provider terms. Do not scrape restricted sources, bypass exchange controls, or publish sensitive data. Simulations and historical backtests are educational research, not promises of returns or personalized investment recommendations.
