---
title: "56 · Capstone testing and CI"
parent: Three-hour study plans
nav_order: 56
---
# Day 56 · Capstone testing and CI

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-56.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-56.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Release evidence includes pure unit checks, API contracts, real artifact tests, container smoke tests and optional dependency integration. Each test establishes a bounded claim. A green CI workflow cannot establish tests that were never run.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Capstone testing and CI](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-56.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-56.md). Build a release checklist identifying commands, prerequisites, expected results and evidence location for each check.

### 40–60 min · Read a real public project

[MLOps Zoomcamp project examples](https://github.com/DataTalksClub/mlops-zoomcamp/blob/main/07-project/README.md) — Collection of public learner capstones and assessment guidance.

**Investigation:** Compare the public capstone evaluation rubric with the course validation workflow. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Run notebook validation and core pytest, execute solved notebooks, then build/inspect the container locally if Docker is installed.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Collect actual output and mark skipped cloud, DB or queue extensions explicitly. Fix reproducible failures rather than editing evidence.

### 105–120 min · Compare with solution and record evidence

Gate required checks and preserve exact commit/runtime; no skipped task counts as a pass.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-56.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-08.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-56.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
