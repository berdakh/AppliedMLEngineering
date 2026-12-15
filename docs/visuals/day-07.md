---
title: "07 · API regression and release"
parent: Industry examples and visual atlas
nav_order: 7
---
# Day 07 · API regression and release

## Why industry uses this

A supplier releases a new inference build to a plant dashboard. Although HTTP requests succeed, a swapped class mapping could invert decisions; numerical regression and schema tests block that release.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Candidate build → Contract checks → Numerical checks → Release gate](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-07.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
pass = contract_ok ∧ |s_new − s_ref| ≤ ε
```

ε is a justified tolerance for an unchanged reference behavior, not a tolerance for arbitrary model updates.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://fastapi.tiangolo.com/tutorial/testing/) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-07.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-07.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-07.ipynb)
