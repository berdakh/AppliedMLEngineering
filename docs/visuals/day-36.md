---
title: "36 · OIDC and cloud authentication"
parent: Industry examples and visual atlas
nav_order: 36
---
# Day 36 · OIDC and cloud authentication

## Why industry uses this

A deployment workflow needs AWS permissions for several minutes. OIDC exchanges a signed identity token for short-lived credentials rather than storing a permanent access key.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![GitHub job → OIDC token → AWS trust policy → Temporary credentials](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-36.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
trust = issuer_ok ∧ audience_ok ∧ subject_ok
```

Actual evaluation also includes policy conditions and token validity. Scope subject to trusted repo/environment.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-36.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-36.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-36.ipynb)
