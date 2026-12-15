---
title: "31 · CI pipeline fundamentals"
parent: Three-hour study plans
nav_order: 31
---
# Day 31 · CI pipeline fundamentals

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-31.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-31.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

CI evaluates a specific revision in a clean runner. Workflows have triggers, permissions, jobs and steps. A gate should fail on unmet required checks rather than proceed with an ambiguous status. Green CI means only the executed checks passed.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for CI pipeline fundamentals](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-31.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-31.md). Map the course validation pipeline: notebook structure, dependencies, API pytest and solved notebook execution. Identify which integration tasks are not included.

### 40–60 min · Read a real public project

[Made With ML](https://github.com/GokuMohandas/Made-With-ML) — Public production-ML learning project.

**Investigation:** Inspect CI configuration in Made With ML and compare its test stages with course-ci.yml. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Run the same checks locally, introduce a deliberately failing unit test on a disposable branch, and observe the failure.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Revert the test change, confirm recovery and capture the exact commit and logs. Do not modify main just to demonstrate a failure.

### 105–120 min · Compare with solution and record evidence

Use minimal permissions and required checks; preserve traceability between commit and evidence.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-31.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-05.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-31.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
