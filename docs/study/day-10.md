---
title: "10 · Volumes and model persistence"
parent: Three-hour study plans
nav_order: 10
---
# Day 10 · Volumes and model persistence

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-10.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-10.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Container writable state is disposable. Bind mounts expose host paths; named volumes have independent Docker-managed lifecycles. Model versions should be immutable and separate from image lifecycle. A read-only mount prevents container writes, not host tampering. Backups require tested restoration.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Volumes and model persistence](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-10.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-10.md). Draw image, writable layer, read-only artifact mount and durable audit volume. Predict what remains after stop, down and down -v.

### 40–60 min · Read a real public project

[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template) — Open-source web application reference with FastAPI, PostgreSQL, Docker Compose and CI.

**Investigation:** Inspect named volumes and bind mounts in the FastAPI Compose example. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Use a uniquely named disposable local volume to write and recover a marker across container replacement. Mount a trusted model read-only and demonstrate a rejected write.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Switch to a separately trained model version by changing the artifact path, then roll back. Verify the original data volume remains intact.

### 105–120 min · Compare with solution and record evidence

Retain artifacts and data across container replacement; never delete shared volumes. Do not mistake a volume for a backup.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-10.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-02.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-10.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
