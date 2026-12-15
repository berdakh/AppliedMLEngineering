---
title: "05 · Continuous integration and delivery"
parent: Handbook
nav_order: 5
---
# Continuous integration and delivery

## The mental model

CI validates a revision in a clean environment. CD promotes an immutable artifact under controlled permissions and verifies runtime behavior. Cache downloads to save time but preserve build outputs as distinct artifacts. Build once, promote by digest. Keep release and rollback records.

## Architecture

```text
Pull request → test → build → scan → immutable digest → approval → deploy → verify
```

## Distinctions that matter

Untrusted pull request code must not execute with deployment credentials. Use minimal workflow permissions and short-lived OIDC identity scoped to the repository and environment. Never store permanent cloud keys in source.

## Quantitative reasoning

For a test matrix with p runtime versions and q platforms, p·q jobs are created before additional dimensions. Wider coverage costs time; test the platforms you actually support. Failed required gates block release.

## Practical investigation

Inspect the included validation workflow, introduce and fix a failing test on a branch, then design an optional cloud promotion workflow.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 31: CI pipeline fundamentals](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-31.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-31.ipynb)
- [Day 32: Workflow triggers and permissions](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-32.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-32.ipynb)
- [Day 33: Dependency caching](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-33.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-33.ipynb)
- [Day 34: Test matrices and quality gates](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-34.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-34.ipynb)
- [Day 35: Container build and scanning](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-35.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-35.ipynb)
- [Day 36: OIDC and cloud authentication](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-36.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-36.ipynb)
- [Day 37: Deployment promotion and rollback](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-37.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-37.ipynb)
- [Day 38: CI/CD incident drill](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-38.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-38.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md) · [Primary documentation](https://docs.github.com/en/actions)
