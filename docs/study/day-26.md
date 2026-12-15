---
title: "26 · ECS task definitions"
parent: Three-hour study plans
nav_order: 26
---
# Day 26 · ECS task definitions

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-26.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-26.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A task definition specifies container images, ports, resources, roles and configuration; a task runs that specification; a service reconciles desired count. Fargate supports defined CPU/memory combinations. Model load time affects startup and health behavior.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for ECS task definitions](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-26.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-26.md). Annotate a task definition's execution role, task role, container port and health check. Identify which model configuration must remain immutable.

### 40–60 min · Read a real public project

[AWS ECS task deployment action](https://github.com/aws-actions/amazon-ecs-deploy-task-definition) — Open-source GitHub Action for ECS task-definition registration and deployment.

**Investigation:** Inspect the documented task-definition input in the ECS action. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Write a placeholder Fargate task-definition JSON and locally validate its structure. Reference secret placeholders rather than plaintext credentials.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Review CPU/memory sizing against actual local measurements and define readiness checks. No registration or deployment.

### 105–120 min · Compare with solution and record evidence

Keep configuration independent from model artifacts, choose supported resource sizes and record exact image/model identity.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-26.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-26.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
