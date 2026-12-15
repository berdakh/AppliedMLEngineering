---
title: "37 · Deployment promotion and rollback"
parent: Three-hour study plans
nav_order: 37
---
# Day 37 · Deployment promotion and rollback

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-37.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-37.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Promotion moves a verified artifact through environments without rebuilding. A release record links image digest, model digest, schema and configuration. Rollback restores an earlier compatible tuple; irreversible migrations complicate rollback. Health and regression gates must be defined before deploy.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for Deployment promotion and rollback](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-37.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-37.md). Draw candidate → staging → approval → production with a rollback edge. Identify data compatibility and previous-artifact prerequisites.

### 40–60 min · Read a real public project

[AWS ECS task deployment action](https://github.com/aws-actions/amazon-ecs-deploy-task-definition) — Open-source GitHub Action for ECS task-definition registration and deployment.

**Investigation:** Inspect the ECS action inputs and explain how an immutable image can be used in a release. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Implement a local release ledger with two immutable releases and a simulated failed health gate.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Test that failed promotion selects the previous approved release without overwriting artifact bytes.

### 105–120 min · Compare with solution and record evidence

Record compatible rollback targets and do not confuse restarting a task with restoring an earlier release.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-37.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-05.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-37.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
