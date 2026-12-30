# Assessment and Mastery System

Completion is evidence-based. A topic is not mastered because a video was watched or a checkbox was clicked.

## Five dimensions

Score each from 0 to 4:

| Score | Meaning |
|---:|---|
| 0 | Not started |
| 1 | Can recognize terms; cannot solve independently |
| 2 | Can solve guided/basic problems; needs references |
| 3 | Can derive and implement independently; explains assumptions |
| 4 | Can transfer the idea to a new setting, critique limitations and teach it |

Dimensions:
1. **Conceptual:** accurate definitions, intuition and assumptions.
2. **Mathematical:** derivation, proof sketch or numerical reasoning.
3. **Computational:** correct implementation, tests and complexity awareness.
4. **Empirical:** experimental design, baselines, uncertainty and interpretation.
5. **Communication:** concise written and oral explanation.

A topic is "mastered" when the average is at least 3, no dimension is below 2, and the learner can answer an unseen transfer question. For core prerequisites, require a score of 3+ in mathematical and computational dimensions.

## Assessment cycle

- **Weekly:** 5–10 questions, one derivation, one coding task, one oral explanation.
- **Monthly:** cumulative problem set and one mini-project/research memo.
- **Semester:** timed exam + project demonstration + oral defense.
- **Yearly:** integrated capstone, independent code review and skill-gap audit.

## Oral defense prompts

For every concept, prepare answers to:
- What problem does this solve?
- What assumptions are required?
- Can you derive the central equation?
- What is the simplest counterexample?
- How does numerical error or data quality affect it?
- How would you test an implementation?
- How does it connect to a market or trading decision?
- What would make you reject your conclusion?

## Example gates

### Probability gate
- Derive Bayes' rule and conditional expectation examples.
- Simulate a distribution and verify empirical moments.
- Explain why correlation does not imply causation.
- Diagnose a flawed independence assumption.

### Regression gate
- Derive OLS normal equations.
- Implement OLS from scratch.
- Test rank-deficient and ill-conditioned cases.
- Interpret residual diagnostics and explain omitted-variable bias.

### Backtesting gate
- Explain event time and signal availability.
- Demonstrate that no future data enters a decision.
- Include realistic costs and benchmark.
- Show chronological validation and sensitivity analysis.
- Explain why a high Sharpe ratio can be misleading.

### ML gate
- Build a baseline before a complex model.
- Demonstrate temporal validation and leakage tests.
- Report calibration, uncertainty, stability and costs.
- Perform ablation and explain negative results.

## Weekly review record

Copy this template into a weekly journal:

```markdown
# Week NN — Topic

- Planned hours:
- Actual focused hours:
- Lectures/sections completed:
- Derivations written from memory:
- Exercises attempted / solved:
- Code implemented and tests:
- Project progress:
- Oral explanation link / notes:
- Mastery scores (0–4): conceptual / math / code / empirical / communication
- Biggest misconception:
- What failed and why:
- Remediation action:
- Next week's milestone:
```

## Integrity

- Do not inflate completion or mastery scores.
- Separate "attempted", "passed", and "mastered".
- Keep failed experiments and negative results.
- Never optimize a metric after repeatedly inspecting the test set.
- Never present a simulated result as live trading performance.
