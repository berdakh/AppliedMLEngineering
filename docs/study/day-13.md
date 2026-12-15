---
title: "13 · Background workers and queues"
parent: Three-hour study plans
nav_order: 13
---
# Day 13 · Background workers and queues

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-13.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-13.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Long jobs should return an acknowledgement and durable identifier rather than keep HTTP open indefinitely. A worker claims work, performs inference, commits result and state, then acknowledges. At-least-once delivery can duplicate attempts, so completion must be idempotent. FastAPI background tasks are not durable queues.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Background workers and queues](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-13.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-13.md). Draw queued, running, succeeded and failed states; annotate lease expiry, retry limit and dead-letter behavior. Decide when an operation is visible as complete.

### 40–60 min · Read a real public project

[MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) — Public project-based MLOps curriculum, including deployment and monitoring.

**Investigation:** Find the orchestration workflow in MLOps Zoomcamp and identify task boundaries and retry behavior. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a local durable job table with a unique job ID, model version and status; simulate submission and an independent worker claim using SQLite or PostgreSQL.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Force a duplicate completion and a simulated worker interruption. Check that successful state and result agree and that retries are bounded.

### 105–120 min · Compare with solution and record evidence

Use transactional state transitions and stable identifiers. A cache database configured for eviction is unsuitable for durable jobs.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-13.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-02.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-13.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
