---
title: "53 · Capstone requirements and architecture"
parent: Three-hour study plans
nav_order: 53
---
# Day 53 · Capstone requirements and architecture

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-53.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-53.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A capstone starts with measurable requirements and explicit non-goals. Trace each criterion to a test or artifact. The AI4I service is an educational prototype, not a safety controller; optional cloud deployment is not necessary to demonstrate core skills.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Capstone requirements and architecture](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-53.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-53.md). Define a charter with request contract, model lineage, tests, resource limits, latency target and exclusions.

### 40–60 min · Read a real public project

[MLOps Zoomcamp project examples](https://github.com/DataTalksClub/mlops-zoomcamp/blob/main/07-project/README.md) — Collection of public learner capstones and assessment guidance.

**Investigation:** Read the Zoomcamp capstone rubric and adapt its evidence requirements to MachineGuard. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Create a requirements-to-evidence table, architecture diagram and milestone backlog. Use realistic local capacity.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-08.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Review every criterion for verifiability and identify which planned extensions remain unimplemented.

### 105–120 min · Compare with solution and record evidence

Accept only evidenced capabilities and keep safety and dataset limitations explicit.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-53.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-08.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-53.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
