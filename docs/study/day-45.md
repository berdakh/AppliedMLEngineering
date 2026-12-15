---
title: "45 · Retraining and rollback"
parent: Three-hour study plans
nav_order: 45
---
# Day 45 · Retraining and rollback

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-45.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-45.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-06.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Retraining starts a candidate pipeline, not an automatic production rollout. Validate data, split integrity, metrics, serving compatibility and operational constraints. Shadow/canary evaluation has different risk than full replacement. Preserve rollback artifact and approval evidence.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Retraining and rollback](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-45.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-45.md). Draw candidate → validated → approved → deployed and failed/rollback states. Explain why drift is only one possible trigger.

### 40–60 min · Read a real public project

[MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) — Public project-based MLOps curriculum, including deployment and monitoring.

**Investigation:** Inspect experiment tracking and orchestration in MLOps Zoomcamp; identify where a retraining trigger could enter. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a local candidate state machine with quality/operational/approval gates and an immutable incumbent.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-06.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Simulate failed validation, missing approval, successful promotion and rollback. Assert no invalid candidate becomes production.

### 105–120 min · Compare with solution and record evidence

Make state transitions explicit and evidence-backed; do not enable automatic cloud retraining.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-45.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-06.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-45.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
