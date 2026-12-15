---
title: "11 · Compose and service discovery"
parent: Three-hour study plans
nav_order: 11
---
# Day 11 · Compose and service discovery

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-11.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-11.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Compose creates service DNS on shared networks. An API connects to db:5432, not localhost:5432. PostgreSQL is a durable source of truth and Redis is a cache. Use model-aware keys with canonical serialization; cache loss should degrade gracefully, while required audit failure must be explicit.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Compose and service discovery](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-11.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-11.md). Draw two networks and decide which ports are published. Explain startup readiness versus runtime failure handling and why an evicting cache cannot be a durable job queue.

### 40–60 min · Read a real public project

[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template) — Open-source web application reference with FastAPI, PostgreSQL, Docker Compose and CI.

**Investigation:** Trace API-to-PostgreSQL connectivity and health dependencies in the template. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Extend local Compose with PostgreSQL and Redis; use unpublished backend ports, health checks and named database storage. Add audit insert and optional cache-aside behavior as learner extensions.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Verify cache hit on repeated input, cache-miss after model switch, Redis outage behavior and a controlled mandatory DB failure. Record actual SQL row count.

### 105–120 min · Compare with solution and record evidence

Keep audit and cache lifecycles separate, parameterize SQL, use bounded timeouts and preserve model identity in cache keys. Do not claim these extensions exist in the core until implemented.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-11.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-02.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-11.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
