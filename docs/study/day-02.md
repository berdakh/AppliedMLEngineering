---
title: "02 · Batch inference"
parent: Three-hour study plans
nav_order: 2
---
# Day 02 · Batch inference

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-02.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-02.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Batching combines N independent examples into one request. A simple latency model T(N)=a+bN separates fixed request overhead from per-example work; throughput N/T(N) approaches 1/b. Vectorization may change b, and batching adds waiting and memory pressure. Decide whether one invalid item rejects the whole batch or yields a per-item error.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Batch inference](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-02.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-02.md). Calculate throughput for a=5 ms and b=2 ms at batch sizes 1, 8, 32 and 128. Compare response latency as well as throughput; sketch the knee of the curve.

### 40–60 min · Read a real public project

[Made With ML](https://github.com/GokuMohandas/Made-With-ML) — Public production-ML learning project.

**Investigation:** Locate a model prediction interface and compare single-record and batched input handling. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a bounded batch endpoint accepting 1–128 validated records, preserving order and returning the model version with each response.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Compare 10 batch outputs with individual outputs using a justified numerical tolerance. Test empty, 129-record and malformed batches; record wall-clock times without claiming general performance.

### 105–120 min · Compare with solution and record evidence

Use a bounded Pydantic list and reuse the same authenticated engine. If using vectorized predict_proba, construct a frame in declared feature order and map results back by index.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-02.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-01.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-02.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
