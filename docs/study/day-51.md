---
title: "51 · Container hardening and supply chain"
parent: Three-hour study plans
nav_order: 51
---
# Day 51 · Container hardening and supply chain

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-51.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-51.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Non-root users, reduced capabilities, read-only filesystems and resource limits reduce exposure. A container is not a complete sandbox. Pin and review base images, scan runtime dependencies and avoid mounting the Docker socket. Runtime writable paths should be explicit.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Container hardening and supply chain](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-51.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-51.md). Compare root versus non-root, writable versus read-only and privileged versus minimal capabilities. Identify what remains necessary for model inference.

### 40–60 min · Read a real public project

[FastAPI Full Stack Template](https://github.com/fastapi/full-stack-fastapi-template) — Open-source web application reference with FastAPI, PostgreSQL, Docker Compose and CI.

**Investigation:** Inspect container security settings in the public template and compare with the course Dockerfile. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Inspect the local image and Compose settings; test that writes to a read-only path fail and that the model mount remains readable.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Verify effective user and resource limits using local inspection; record any required tmpfs and remaining dependency risks.

### 105–120 min · Compare with solution and record evidence

Fix file ownership rather than enabling privileged mode; use reviewed immutable base images for real releases.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-51.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-07.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-51.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
