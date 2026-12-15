---
title: "42 · Service metrics and SLOs"
parent: Three-hour study plans
nav_order: 42
---
# Day 42 · Service metrics and SLOs

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-42.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-42.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-06.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

An SLI is a measured property, an SLO is its target, and an error budget is permitted failure over a defined window. Throughput, latency, errors and saturation measure service quality; prediction accuracy requires labels. Averages conceal tails.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Service metrics and SLOs](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-42.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-42.md). At 10,000 requests and 99.9% success SLO, calculate a 10-error budget and burn for 30 failures. Define eligibility and window.

### 40–60 min · Read a real public project

[Evidently examples](https://github.com/evidentlyai/evidently/blob/main/examples/README.md) — Public examples for monitoring and evaluation, including conventional ML.

**Investigation:** Inspect public Evidently examples and distinguish model metrics from service metrics. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Create a local request-metrics summary from synthetic events or real local logs. Report p50/p95/p99 and errors separately.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-06.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Check denominators and empty cases; compare successful-only latency against overall failure rate.

### 105–120 min · Compare with solution and record evidence

Use precise windows and metric definitions; never treat service availability as model performance.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-42.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-06.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-42.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
