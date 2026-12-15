---
title: "30 · Cloud deployment rehearsal and cleanup"
parent: Three-hour study plans
nav_order: 30
---
# Day 30 · Cloud deployment rehearsal and cleanup

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-30.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-30.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Resource ownership and lifecycle matter more than stopping compute. Keep a ledger of created versus deleted resources, intentional retention and dependencies. Shared resources must never be removed by a blanket cleanup script. Verify billing and resource inventory after teardown.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Cloud deployment rehearsal and cleanup](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-30.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-30.md). Create an ordered deletion dependency graph: service/tasks, load balancer, optional database/cache, retained storage, network, logs and registry as applicable.

### 40–60 min · Read a real public project

[AWS DevOps Agent sample trading platform](https://github.com/aws-samples/sample-trading-devops-agent-workshop) — AWS sample application using multiple FastAPI services and managed infrastructure. Read-only exploration; do not deploy.

**Investigation:** Review the AWS sample's deployment scope; identify resources requiring independent teardown. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Rehearse cleanup using fictional resource IDs and a dry-run ledger. Add an approval gate and owner tags to the proposed plan.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Calculate set difference between created/deleted records; identify unexpected leftovers and state what would be checked in billing.

### 105–120 min · Compare with solution and record evidence

Delete only explicitly owned resources in approved environments; preserve evidence and retained data by design.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-30.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-30.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
