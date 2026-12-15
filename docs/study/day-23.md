---
title: "23 · IAM least privilege"
parent: Three-hour study plans
nav_order: 23
---
# Day 23 · IAM least privilege

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-23.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-23.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

IAM identity policies define actions, resources and conditions; trust policies define who may assume a role. Explicit deny overrides allows, with boundaries and organization policies affecting evaluation. ECS execution role handles platform tasks and task role supplies application permissions.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for IAM least privilege](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-23.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-23.md). Trace a model download: task identity, s3:GetObject, approved prefix and trusted metadata. Distinguish an object ARN from bucket ARN.

### 40–60 min · Read a real public project

[AWS DevOps Agent sample trading platform](https://github.com/aws-samples/sample-trading-devops-agent-workshop) — AWS sample application using multiple FastAPI services and managed infrastructure. Read-only exploration; do not deploy.

**Investigation:** Read the AWS sample's architecture/role descriptions and identify which permissions belong to the platform versus app. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Write a placeholder least-privilege policy for reading model objects; add a separate trust-policy sketch and no real account data.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Review allowed and denied example requests by hand, including wrong prefix and unnecessary ListBucket. Use no live cloud actions.

### 105–120 min · Compare with solution and record evidence

Scope resource and action narrowly. Avoid AdministratorAccess, hardcoded access keys and broad wildcard trust.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-23.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-23.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
