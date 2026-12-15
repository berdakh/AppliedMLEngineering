---
title: "06 · Training artifacts and manifests"
parent: Three-hour study plans
nav_order: 6
---
# Day 06 · Training artifacts and manifests

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-06.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-06.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

The artifact must contain preprocessing and estimator together, with feature order, class order, threshold, dataset digest and runtime versions in its manifest. SHA-256 checks integrity relative to a trusted expected digest, not authenticity. Joblib/pickle can execute arbitrary code on load. Threshold tuning belongs to validation, not test.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Training artifacts and manifests](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-06.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-06.md). Write a lineage tuple (data hash, split seed, code revision, runtime, artifact hash, threshold). Explain why failure-mode columns and IDs are excluded and why AI4I's synthetic nature limits generalization.

### 40–60 min · Read a real public project

[UCI AI4I 2020](https://archive.ics.uci.edu/dataset/601/ai4i) — Primary source for the synthetic predictive-maintenance benchmark used in MachineGuard.

**Investigation:** Inspect the AI4I dataset description and identify the target and outcome-derived columns. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Download AI4I from UCI using the project instructions. Train into a fresh artifact directory, inspect manifest metrics, and compare local inference with the saved pipeline.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Copy the artifact to a disposable location, modify one byte and verify rejection before deserialization. Record the actual validation and test metrics without retuning.

### 105–120 min · Compare with solution and record evidence

Fit preprocessing on training only, choose the threshold on validation, evaluate held-out test once, preserve immutable versions and load only trusted artifacts.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-06.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-01.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-06.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
