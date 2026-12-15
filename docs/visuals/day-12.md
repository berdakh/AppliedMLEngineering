---
title: "12 · Reverse proxies and load balancing"
parent: Industry examples and visual atlas
nav_order: 12
---
# Day 12 · Reverse proxies and load balancing

## Why industry uses this

A monitoring provider adds inference replicas during a shift change. Nginx distributes requests, but the shared database and CPU limit gains. Measure throughput and tail latency before scaling further.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Client traffic → Nginx proxy → API replicas 1…N → Shared dependencies](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-12.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
S(N)=T(N)/T(1); E(N)=S(N)/N
```

T is measured successful throughput at controlled workload. Example: 50 to 80 req/s with two replicas gives 80% efficiency.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://nginx.org/en/docs/http/load_balancing.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-12.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-12.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-12.ipynb)
