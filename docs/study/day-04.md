---
title: "04 · Concurrency and backpressure"
parent: Three-hour study plans
nav_order: 4
---
# Day 04 · Concurrency and backpressure

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-04.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-04.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Async I/O yields while waiting; it is not parallel CPU execution. Inference must have bounded in-flight work and queue time. Under steady stable conditions Little’s law L=λW relates average work, throughput and time in system. At high utilization queues grow; timeouts do not necessarily stop native computation.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Concurrency and backpressure](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-04.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-04.md). At 80 requests/s and 125 ms mean sojourn time, calculate average outstanding work. Explain why raising the thread count may increase p95 and why a closed-loop benchmark can hide overload.

### 40–60 min · Read a real public project

[Locust](https://github.com/locustio/locust) — Open-source Python-based load-testing tool.

**Investigation:** Read a Locust workload example; identify users, wait time and measured response time. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a semaphore or bounded executor, finite admission timeout and 503 response on saturation. Use a deliberately slow fixture and exercise 1, 4, 16 concurrent clients.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Measure peak in-flight work, successful throughput, queue delay and errors; verify permits are released on exceptions.

### 105–120 min · Compare with solution and record evidence

Bound actual work lifetime; do not release a permit while an abandoned thread still executes. Keep CPU work off the async event loop.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-04.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-01.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-04.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
