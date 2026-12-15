---
title: "19 · Integration and contract tests"
parent: Industry examples and visual atlas
nav_order: 19
---
# Day 19 · Integration and contract tests

## Why industry uses this

A dashboard consumes a prediction endpoint maintained by another team. Contract tests detect a renamed response field; integration tests detect an actual model-loading or database incompatibility.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Client contract → HTTP serialization → Real adapter → Assert observed output](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-19.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
required_fields ⊆ response_fields
```

A necessary schema invariant; also verify field types, status codes and semantics.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://fastapi.tiangolo.com/tutorial/testing/) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-19.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-19.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-19.ipynb)
