---
title: "15 · Package boundaries"
parent: Three-hour study plans
nav_order: 15
---
# Day 15 · Package boundaries

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-15.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-15.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A layered design separates transport, domain and adapters. Dependency inversion means core behavior receives abstractions rather than importing infrastructure. Over-abstraction adds overhead; introduce interfaces at actual substitution or failure boundaries.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Package boundaries](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-15.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-15.md). Draw a dependency graph of app/contract.py, app/artifact.py and app/main.py. Identify where FastAPI-specific concepts leak into domain code.

### 40–60 min · Read a real public project

[Made With ML](https://github.com/GokuMohandas/Made-With-ML) — Public production-ML learning project.

**Investigation:** Inspect the public project's package organization and locate domain/model code separately from serving. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Extract a pure threshold decision or prediction service accepting an estimator callable. Keep HTTP status mapping in the transport layer.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Write a unit test that imports no FastAPI objects; then run API tests to confirm unchanged behavior.

### 105–120 min · Compare with solution and record evidence

Use explicit inputs and return values for domain rules. Avoid hidden singleton state and circular imports.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-15.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-03.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-15.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
