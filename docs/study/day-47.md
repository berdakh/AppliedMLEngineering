---
title: "47 · Caching and stampede control"
parent: Three-hour study plans
nav_order: 47
---
# Day 47 · Caching and stampede control

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-47.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-47.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Cache deterministic scores by immutable model digest and canonicalized features. TTL controls reuse duration, not correctness alone. Concurrent misses can cause stampedes. Per-key locks coalesce work within one process; distributed coordination requires stronger mechanisms and timeout handling.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Caching and stampede control](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-47.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-47.md). Derive expected latency approximately Tlookup+(1−h)(Tmodel+Twrite), ignoring queueing. Identify when caching adds overhead.

### 40–60 min · Read a real public project

[MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) — Public project-based MLOps curriculum, including deployment and monitoring.

**Investigation:** Locate deployment/monitoring material and identify where a shared score cache could sit in the architecture. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Simulate concurrent misses with and without per-key coordination; include model version in keys and do not cache threshold-dependent classes.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Assert one compute for repeated key under local coalescing, distinct results for different versions, and graceful cache failure.

### 105–120 min · Compare with solution and record evidence

Treat Redis as optional acceleration; do not claim a process-local lock coordinates multiple containers.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-47.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-07.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-47.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
