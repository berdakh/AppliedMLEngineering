---
title: "03 · Architecture and testing"
parent: Handbook
nav_order: 3
---
# Architecture and testing

## The mental model

Keep domain rules independent of transport and infrastructure. A service receives explicit estimator and repository dependencies; the composition root wires real adapters. A fake implements a simplified contract and enables deterministic failure injection. Tests should focus on observable behavior.

## Architecture

```text
HTTP adapter → domain service → model/repository interfaces ← concrete adapters
```

## Distinctions that matter

Unit tests verify isolated logic; integration tests exercise real boundaries; contract tests protect schemas; end-to-end tests exercise deployed workflows. Fixtures own setup and teardown. Wider fixture scopes risk leaking mutable state.

## Quantitative reasoning

Coverage is exercised lines divided by executable lines, not a measure of correctness. A test suite can have high coverage and miss threshold equality or class mapping errors. A transaction must commit all related writes or none.

## Practical investigation

Run pytest in machineguard and add boundary tests. Reproduce transaction rollback with SQLite and design versioned migrations for PostgreSQL.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 15: Package boundaries](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-15.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-15.ipynb)
- [Day 16: Dependency injection](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-16.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-16.ipynb)
- [Day 17: Unit tests](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-17.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-17.ipynb)
- [Day 18: Fixtures and parameterization](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-18.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-18.ipynb)
- [Day 19: Integration and contract tests](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-19.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-19.ipynb)
- [Day 20: Database transactions and migrations](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-20.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-20.ipynb)
- [Day 21: Architecture review](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-21.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-21.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md) · [Primary documentation](https://docs.pytest.org/en/stable/)
