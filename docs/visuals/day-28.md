---
title: "28 · Load balancers and ECS services"
parent: Industry examples and visual atlas
nav_order: 28
---
# Day 28 · Load balancers and ECS services

## Why industry uses this

An inference task fails during a production shift. A load balancer routes to healthy targets while ECS replaces the task. Remaining tasks need enough capacity to absorb the traffic.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Incoming traffic → ALB health checks → Healthy ECS tasks → Replace failed task](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-28.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
(N−1)μ ≥ λ_peak
```

Under an ideal equal-capacity assumption, N replicas with capacity μ can tolerate one loss at peak demand λ. Allow additional headroom.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-load-balancing.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-28.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-28.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-28.ipynb)
