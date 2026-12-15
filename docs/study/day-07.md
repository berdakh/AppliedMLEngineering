---
title: "07 · API regression and release"
parent: Three-hour study plans
nav_order: 7
---
# Day 07 · API regression and release

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-07.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-07.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A successful HTTP response can contain an incorrect score or class. Contract tests check field semantics, status and compatibility; regression tests check behavior on known references. A model release may intentionally change scores, in which case the gate must compare the same model/runtime or use explicit acceptance criteria.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for API regression and release](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-07.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-07.md). Write acceptance criteria for health, authentication, invalid inputs, class mapping and numerical parity. Explain why high line coverage does not prove semantic correctness.

### 40–60 min · Read a real public project

[Made With ML](https://github.com/GokuMohandas/Made-With-ML) — Public production-ML learning project.

**Investigation:** Inspect the public project's testing organization and identify a unit versus integration test. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Run the core pytest suite; add a real-artifact test using the trained model and compare HTTP versus direct inference for a fixed feature record.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Export the OpenAPI JSON and record commit, runtime and test results. Introduce and revert a threshold equality bug to verify a test catches it.

### 105–120 min · Compare with solution and record evidence

Separate fixture tests from data/artifact integration. Compare numerical results with an explicit tolerance, and label skipped tests honestly.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-07.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-01.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-07.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
