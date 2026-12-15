---
title: "48 · Rate limiting and backpressure"
parent: Three-hour study plans
nav_order: 48
---
# Day 48 · Rate limiting and backpressure

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-48.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-48.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Rate limiting bounds arrivals over time; concurrency bounds in-flight work; queue limits bound waiting. Token buckets allow bursts up to capacity B and refill at r tokens/time. Quota rejection and unavailable capacity have different semantics.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Rate limiting and backpressure](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-48.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-48.md). Simulate six arrivals at times [0,0,0,0,1,2] with B=3,r=1; predict which are accepted. Explain why slow requests still exhaust concurrency.

### 40–60 min · Read a real public project

[Locust](https://github.com/locustio/locust) — Open-source Python-based load-testing tool.

**Investigation:** Inspect a Locust load model; contrast client-side rate with server-side admission capacity. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a local token bucket plus bounded admission checks; test deterministic timestamps without sleeping.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Verify burst rejection, refill and nonnegative tokens. Optionally benchmark a local proxy with bounded request sizes/rates.

### 105–120 min · Compare with solution and record evidence

Use monotonic time and synchronized state in real implementations. Do not rely only on a caller-controlled identity.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-48.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-07.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-48.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
