---
title: "06 · MLOps and model observability"
parent: Handbook
nav_order: 6
---
# MLOps and model observability

## The mental model

A model lifecycle records dataset, code, runtime, parameters, metrics and artifact identity. An immutable version identifies bytes; an alias points to an approved version. Promotion requires quality and operational acceptance gates. Monitoring detects problems but does not establish causation.

## Architecture

```text
Data → train → candidate → validate → registry → serve → monitor
```

## Distinctions that matter

Covariate drift is a change in P(X); concept drift is a change in P(Y|X). Input drift may not reduce accuracy, and accuracy can degrade without visible input drift. Delayed ground truth must be joined by prediction ID; report label coverage.

## Quantitative reasoning

PSI = Σ(qᵢ−pᵢ) ln(qᵢ/pᵢ) for fixed bins with smoothing. Its magnitude depends on binning and sample size. Request error budget = N(1−SLO). Neither PSI nor service availability measures model correctness directly.

## Practical investigation

Inspect the training manifest, create a local experiment ledger, simulate drift and label coverage, and define candidate promotion and rollback rules.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 39: Experiment tracking](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-39.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-39.ipynb)
- [Day 40: Model registry and lineage](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-40.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-40.ipynb)
- [Day 41: Model validation gates](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-41.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-41.ipynb)
- [Day 42: Service metrics and SLOs](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-42.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-42.ipynb)
- [Day 43: Input drift](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-43.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-43.ipynb)
- [Day 44: Delayed labels and degradation](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-44.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-44.ipynb)
- [Day 45: Retraining and rollback](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-45.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-45.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-06.md) · [Primary documentation](https://mlflow.org/docs/latest/)
