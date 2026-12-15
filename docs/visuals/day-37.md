---
title: "37 · Deployment promotion and rollback"
parent: Industry examples and visual atlas
nav_order: 37
---
# Day 37 · Deployment promotion and rollback

## Why industry uses this

A new model-serving image passes unit tests but fails readiness after deployment. The release record identifies the previous compatible image and model for rollback.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Verified candidate → Deploy → Health + regression gate → Promote or rollback](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-37.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
next_release = candidate if gates pass else verified_previous
```

A release is a tuple of image, model, schema and configuration; database compatibility matters.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-ecs.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-37.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-37.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-37.ipynb)
