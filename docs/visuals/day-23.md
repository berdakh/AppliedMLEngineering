---
title: "23 · IAM least privilege"
parent: Industry examples and visual atlas
nav_order: 23
---
# Day 23 · IAM least privilege

## Why industry uses this

A container task downloads only approved model objects from S3. A narrowly scoped IAM role reduces exposure if its application process is compromised.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Task identity → IAM policy evaluation → Approved object prefix → Allow or deny](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-23.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
allow = applicable allow ∧ no applicable explicit deny
```

Simplified logic; boundaries, organization policies and resource policies also affect AWS evaluation.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-23.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-23.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-23.ipynb)
