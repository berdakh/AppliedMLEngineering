---
title: "25 · ECR image registry"
parent: Three-hour study plans
nav_order: 25
---
# Day 25 · ECR image registry

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-25.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-25.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

A registry stores OCI image manifests and layers. Tags may move; digest-pinned references identify exact image content. Retention and rollback requirements constrain deletion. A local image ID is not necessarily a registry manifest digest.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for ECR image registry](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-25.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-25.md). Draw build → registry → task reference. Explain why a tag named latest cannot uniquely identify the release.

### 40–60 min · Read a real public project

[AWS ECS task deployment action](https://github.com/aws-actions/amazon-ecs-deploy-task-definition) — Open-source GitHub Action for ECS task-definition registration and deployment.

**Investigation:** Inspect how the ECS deployment action consumes a task definition and an image reference. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Build a local image and inspect its identity; draft ECR tag/push commands with fictional registry placeholders without executing them.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Construct a release record with image digest, model version and code revision. Check that a planned lifecycle policy preserves rollback targets.

### 105–120 min · Compare with solution and record evidence

Promote the same digest after testing/scanning, use scoped registry access, and do not actually push to paid cloud infrastructure without approval.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-25.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-25.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
