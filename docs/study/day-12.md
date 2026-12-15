---
title: "12 · Reverse proxies and load balancing"
parent: Three-hour study plans
nav_order: 12
---
# Day 12 · Reverse proxies and load balancing

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-12.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-12.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A reverse proxy hides replica addresses and controls timeouts, request size and routing. Round robin distributes requests; least connections considers active upstream connections. Dynamic DNS and health checks solve different problems. Scaling speedup S(N)=T(N)/T(1), efficiency E=S/N, with diminishing returns from shared resources.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Reverse proxies and load balancing](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-12.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-12.md). For 50, 80 and 100 req/s with 1, 2 and 3 replicas, calculate speedup and efficiency. Explain why a local three-replica test does not represent three independent hosts.

### 40–60 min · Read a real public project

[Locust](https://github.com/locustio/locust) — Open-source Python-based load-testing tool.

**Investigation:** Compare Locust's reported latency and throughput metrics with a Python HTTP benchmark. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Add a local Nginx configuration with internal API replicas and a single published port; attach per-replica IDs. Run fixed-concurrency unique-input benchmarks.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Measure 1 versus 2 versus 3 replicas and one controlled replica failure. Record p50/p95/p99, errors, CPU and RAM; repeat measurements.

### 105–120 min · Compare with solution and record evidence

Remove host port conflicts by publishing only the proxy. Use reviewed Nginx dynamic-resolution support and do not retry side-effecting POST requests blindly.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-12.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-02.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-12.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
