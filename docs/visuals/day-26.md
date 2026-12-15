---
title: "26 · ECS task definitions"
parent: Industry examples and visual atlas
nav_order: 26
---
# Day 26 · ECS task definitions

## Why industry uses this

A maintenance SaaS needs two continuously running inference processes. An ECS task definition describes one execution unit; the service reconciles the desired number of tasks.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Task definition → ECS scheduler → Running tasks → Service reconciliation](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-26.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
desired_count − running_count = reconciliation gap
```

A conceptual count; replacement and deployment policies constrain actual scheduling.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definitions.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-26.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-26.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-26.ipynb)
