---
title: "08 · The evidence-driven capstone"
parent: Handbook
nav_order: 8
---
# The evidence-driven capstone

## The mental model

The capstone is a reproducible educational service, not a safety-certified industrial product. AI4I is a synthetic benchmark. Exclude failure-mode labels and identifiers from features, fit transforms on training data, choose thresholds on validation and report test metrics only after decisions are frozen.

## Architecture

```text
Requirements → data → train → immutable artifact → API → tests → local demo → evidence
```

## Distinctions that matter

Keep implemented, executed, simulated and planned capabilities separate. A portfolio README should describe setup, actual results, intended use and limitations. A model card identifies data, evaluation and risks.

## Quantitative reasoning

Report AP and threshold-dependent precision/recall, p50/p95/p99, successful requests per second, errors and measurement conditions. Use repeated runs to quantify variability. No claim of field performance follows from this benchmark.

## Practical investigation

Train MachineGuard, run core tests, build the image locally, capture actual results and submit the capstone rubric. Cloud deployment remains optional.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 53: Capstone requirements and architecture](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-53.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-53.ipynb)
- [Day 54: Real-data training and evaluation](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-54.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-54.ipynb)
- [Day 55: End-to-end serving integration](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-55.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-55.ipynb)
- [Day 56: Capstone testing and CI](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-56.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-56.ipynb)
- [Day 57: Deployment and cost review](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-57.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-57.ipynb)
- [Day 58: Monitoring and load test report](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-58.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-58.ipynb)
- [Day 59: Portfolio documentation and demo](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-59.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-59.ipynb)
- [Day 60: Final assessment and retrospective](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-60.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-60.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md) · [Primary documentation](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset)
