---
title: "05 · Authentication and versioning"
parent: Industry examples and visual atlas
nav_order: 5
---
# Day 05 · Authentication and versioning

## Why industry uses this

A maintenance software provider updates a model while several plant dashboards still use the same API. Authentication controls access and separate API/model versions let compatible clients continue working.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Client key → Authenticate → API v2 → Model v1 or v2](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-05.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
allow = valid credential ∧ authorized operation
```

Authentication and authorization are distinct; the core course API implements only a local shared key.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://fastapi.tiangolo.com/tutorial/security/) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-05.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-05.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-05.ipynb)
