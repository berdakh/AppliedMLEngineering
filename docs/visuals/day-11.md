---
title: "11 · Compose and service discovery"
parent: Industry examples and visual atlas
nav_order: 11
---
# Day 11 · Compose and service discovery

## Why industry uses this

A predictive-maintenance SaaS records predictions in PostgreSQL and caches repeated sensor scores in Redis. The API resolves services by Compose name; Redis outages must not erase audit records.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![API container → DNS: db / redis → Database + cache → Durable audit](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-11.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
key = H(model_digest ∥ canonical_features)
```

Use unambiguous serialization before hashing; model identity prevents stale cache hits after updates.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.docker.com/compose/how-tos/networking/) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-11.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-11.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-11.ipynb)
