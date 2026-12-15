---
title: "54 · Real-data training and evaluation"
parent: Three-hour study plans
nav_order: 54
---
# Day 54 · Real-data training and evaluation

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-54.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-54.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

AI4I is synthetic tabular failure classification; C-MAPSS is simulated engine degradation with temporal structure. Evaluation splits must reflect deployment assumptions. Exclude failure-mode labels and IDs from AI4I features; use grouped/temporal splits for trajectory tasks. Tune thresholds only on validation.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Real-data training and evaluation](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-54.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-54.md). Compare inputs, labels, prediction horizon and split strategy for the two benchmarks. Derive F1 from precision and recall and discuss class imbalance.

### 40–60 min · Read a real public project

[Kaggle NASA C-MAPSS notebook](https://www.kaggle.com/code/californiadog/predictive-maintenance-with-nasa-c-mapss) — Public community example of simulated engine degradation analysis. Compare methods; do not assume field validation.

**Investigation:** Compare the Kaggle C-MAPSS engine-degradation notebook with the UCI AI4I classification task; distinguish remaining-useful-life from failure classification. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Train the course AI4I pipeline, inspect held-out metrics and compare against a baseline. Optionally inspect the Kaggle project without downloading restricted content.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Report data checksum, split seed, threshold, AP and confusion matrix. Explain why neither synthetic benchmark proves actual factory performance.

### 105–120 min · Compare with solution and record evidence

Keep tasks and evaluation protocols separate; do not transfer a random row split blindly to engine time series.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-54.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-08.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-54.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
