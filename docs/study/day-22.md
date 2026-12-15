---
title: "22 · AWS architecture and billing"
parent: Three-hour study plans
nav_order: 22
---
# Day 22 · AWS architecture and billing

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-22.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-22.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Cloud cost depends on provisioned time, requests, bytes, storage and network topology. Fargate tasks, load balancers, NAT, logs and snapshots can incur independent charges. Budgets are alerts, not hard caps. A local-only portfolio can satisfy most engineering learning outcomes.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for AWS architecture and billing](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-22.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-22.md). Use symbolic cost C=Nhr+other charges; calculate an example with hypothetical rates and clearly label it. Then use current regional pricing in AWS Pricing Calculator for a real estimate.

### 40–60 min · Read a real public project

[AWS DevOps Agent sample trading platform](https://github.com/aws-samples/sample-trading-devops-agent-workshop) — AWS sample application using multiple FastAPI services and managed infrastructure. Read-only exploration; do not deploy.

**Investigation:** Read the AWS multi-service sample architecture; list managed services that could incur charges without deploying it. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Draft a resource inventory with service, region, owner, cost driver, creation dependency and deletion step. Compare one-task versus multi-service designs.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Produce an approval checklist and identify recurring costs after scaling tasks to zero. No cloud resources are needed.

### 105–120 min · Compare with solution and record evidence

Include all cost categories and retained resources; never treat an estimate as an authorization or guarantee.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-22.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-22.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
