---
title: "28 · Load balancers and ECS services"
parent: Three-hour study plans
nav_order: 28
---
# Day 28 · Load balancers and ECS services

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-28.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-28.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

ECS service desired count is not the same as healthy target count. ALB health checks identify eligible backends; deployments and autoscaling take time. Liveness and readiness differ, and capacity during one failure matters.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Load balancers and ECS services](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-28.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-28.md). Compute remaining ideal capacity for N=3 replicas with 40 req/s each and 70 req/s demand. Explain why headroom is still needed.

### 40–60 min · Read a real public project

[AWS DevOps Agent sample trading platform](https://github.com/aws-samples/sample-trading-devops-agent-workshop) — AWS sample application using multiple FastAPI services and managed infrastructure. Read-only exploration; do not deploy.

**Investigation:** Inspect the sample service topology and identify how a load balancer would select eligible tasks. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Design health-check path, grace period, rollout and rollback criteria for MachineGuard. Simulate task failure using local containers or a state table.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Record observed local recovery or explicitly label simulated results. Identify a single-host failure that local replicas cannot survive.

### 105–120 min · Compare with solution and record evidence

Use readiness that reflects required dependencies and model load; account for startup and passive versus active health detection.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-28.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-28.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
