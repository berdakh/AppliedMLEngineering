---
title: "36 · OIDC and cloud authentication"
parent: Three-hour study plans
nav_order: 36
---
# Day 36 · OIDC and cloud authentication

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-36.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-36.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

OIDC exchanges an identity token for short-lived AWS credentials. The provider, audience and subject must be constrained; role permissions define subsequent actions. A workflow needs id-token permission only where identity exchange is required.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for OIDC and cloud authentication](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-36.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-36.md). Draw workflow → token → AWS trust → temporary credentials. Explain why a wildcard repository subject increases exposure.

### 40–60 min · Read a real public project

[AWS credential configuration action](https://github.com/aws-actions/configure-aws-credentials) — Public GitHub Action for AWS workflow authentication.

**Investigation:** Read the credential action's OIDC example and identify required trust conditions. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Write a placeholder trust policy and a workflow job with scoped id-token: write; do not add or run a deployment workflow.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-05.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Review claims for wrong repository/environment, audience mismatch and unapproved branch. Use local static validation only.

### 105–120 min · Compare with solution and record evidence

Use short-lived credentials and environment approvals, not permanent access keys in source.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-36.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-05.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-36.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
