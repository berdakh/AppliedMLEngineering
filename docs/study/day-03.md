---
title: "03 · Configuration and structured logs"
parent: Three-hour study plans
nav_order: 3
---
# Day 03 · Configuration and structured logs

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-03.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-03.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Configuration is deployment policy. Explicitly parse required values at startup, validate constraints and expose only nonsecret settings. Correlation identifiers connect requests to logs; monotonic timers measure durations; UTC timestamps identify events. A logging allowlist is safer than serializing arbitrary payloads or environment dictionaries.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Configuration and structured logs](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-03.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-03.md). Design an event schema containing request_id, model_version, status, duration_ms and timestamp. Distinguish monotonic elapsed time from wall time. Identify which fields would expose plant or client information.

### 40–60 min · Read a real public project

[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template) — Open-source web application reference with FastAPI, PostgreSQL, Docker Compose and CI.

**Investigation:** Inspect environment configuration and application startup in the FastAPI reference. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Add startup validation and structured middleware logging. Use a generated local key; intentionally remove it and verify startup fails without printing it.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Run valid/invalid requests and inspect logs for required keys and absence of secrets. Save a sanitized event and test result.

### 105–120 min · Compare with solution and record evidence

Validate settings once per process; preserve request IDs across boundaries. Do not log credentials, raw headers or full sensor payloads by default.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-03.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-01.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-03.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
