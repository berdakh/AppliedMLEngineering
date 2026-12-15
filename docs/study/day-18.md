---
title: "18 · Fixtures and parameterization"
parent: Three-hour study plans
nav_order: 18
---
# Day 18 · Fixtures and parameterization

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-18.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-18.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Fixtures establish test resources and clean them with yield. Function scope isolates mutations; session scope may help expensive immutable artifacts. Parameterization turns edge cases into independently reported cases. Shared mutable state can make tests order-dependent.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Fixtures and parameterization](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-18.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-18.md). Decide fixture scopes for fake engine, trained artifact, temporary DB and HTTP client. Explain why a session-wide mutable audit repository is risky.

### 40–60 min · Read a real public project

[Made With ML](https://github.com/GokuMohandas/Made-With-ML) — Public production-ML learning project.

**Investigation:** Inspect fixture/parameter patterns in the public training project; identify setup reuse and isolation. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Extend MachineGuard tests with a fresh client fixture and a table of invalid categories, missing fields, negative torque and invalid rpm.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Run pytest in different orders or independently per test. Add a counter asserting rejected input never reaches the estimator.

### 105–120 min · Compare with solution and record evidence

Use narrowly scoped mutable fixtures; parameterize named inputs and expected status/error. Do not use real keys.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-18.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-03.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-18.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
