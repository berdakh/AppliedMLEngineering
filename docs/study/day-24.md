---
title: "24 · AWS CLI and identity"
parent: Three-hour study plans
nav_order: 24
---
# Day 24 · AWS CLI and identity

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-24.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-24.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

AWS CLI credential resolution can select different identities based on environment and profile. Before any mutation, verify caller and region. Read-only calls still reveal account metadata. Not every API has a dry-run switch.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for AWS CLI and identity](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-24.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-24.md). Write a preflight decision table for account mismatch, region mismatch, expired credentials and missing approval.

### 40–60 min · Read a real public project

[AWS credential configuration action](https://github.com/aws-actions/configure-aws-credentials) — Public GitHub Action for AWS workflow authentication.

**Investigation:** Read how the AWS credential action obtains workflow credentials; compare local profile selection. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Create a local script that prints intended region and runs sts get-caller-identity only when explicitly invoked with a read-only flag. Default to a fictional response.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Unit-test expected/mismatched identities without actual AWS credentials. Explain how to sanitize logs.

### 105–120 min · Compare with solution and record evidence

Fail closed on mismatch or absent approval, and never print tokens or include account details in a public notebook.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-24.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-24.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
