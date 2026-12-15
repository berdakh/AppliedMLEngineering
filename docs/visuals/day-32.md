---
title: "32 · Workflow triggers and permissions"
parent: Industry examples and visual atlas
nav_order: 32
---
# Day 32 · Workflow triggers and permissions

## Why industry uses this

An outside contributor opens a pull request with a new notebook. The CI job must run untrusted code without access to deployment credentials or repository write permissions.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Untrusted PR → Read-only test job → Review + approval → Separate deployment job](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-32.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
privileged_execution ⇒ trusted revision ∧ approved context
```

A trust-boundary rule. Avoid privileged pull_request_target jobs executing untrusted code.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.github.com/en/actions/security-for-github-actions) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-32.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-32.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-32.ipynb)
