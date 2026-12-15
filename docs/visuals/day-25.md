---
title: "25 · ECR image registry"
parent: Industry examples and visual atlas
nav_order: 25
---
# Day 25 · ECR image registry

## Why industry uses this

An inference team builds a container once and promotes the same verified image to staging and production. Deploy by registry digest rather than a mutable latest tag.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Build image → Push to registry → Record digest → Promote exact digest](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-25.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
digest(staging)=digest(production)
```

This invariant identifies the same image manifest; deployment configuration may still differ.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.aws.amazon.com/AmazonECR/latest/userguide/what-is-ecr.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-25.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-25.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-25.ipynb)
