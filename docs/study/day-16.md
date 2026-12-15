---
title: "16 · Dependency injection"
parent: Three-hour study plans
nav_order: 16
---
# Day 16 · Dependency injection

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-16.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-16.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Dependency injection supplies collaborators at construction or request time. Fakes implement simplified observable behavior; mocks check interactions. Test doubles are useful only if they respect the actual contract. Lifecycle management determines when resources open and close.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Dependency injection](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-16.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-16.md). List estimator, audit repository, settings and clock dependencies. Decide which are process-scoped, request-scoped or pure.

### 40–60 min · Read a real public project

[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template) — Open-source web application reference with FastAPI, PostgreSQL, Docker Compose and CI.

**Investigation:** Find dependency injection usage in the FastAPI template and compare with MachineGuard's engine factory. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Inject a fake estimator and a repository that can raise a controlled error; count estimator invocations and assert failure handling.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-03.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Run tests with no network, then repeat against the real API adapter where available. Record which failures only integration can reveal.

### 105–120 min · Compare with solution and record evidence

Use a factory/composition root to wire production adapters. Do not test incidental call order unless it is an explicit requirement.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-16.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-03.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-16.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
