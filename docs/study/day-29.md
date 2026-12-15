---
title: "29 · S3 artifacts and secrets"
parent: Three-hour study plans
nav_order: 29
---
# Day 29 · S3 artifacts and secrets

**180 minutes: 60 reading + 120 learning by doing.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-29.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-29.ipynb) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md)

## Reading — 60 minutes

### 0–20 min · Mechanism and mental model

Object stores provide independent artifact lifecycle. Trusted manifests tie object version and digest to the model runtime. Secret stores control access and rotation; injected environment values can be exposed to privileged inspection. Checksums do not authenticate an unknown pickle.

### 20–40 min · Visual explanation, industry scenario and mathematical reasoning

![Visual workflow for S3 artifacts and secrets](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-29.svg)

Read the [industry scenario, key equation or formal rule and primary reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-29.md). Design a manifest containing object key, version, digest, feature schema and runtime. Explain how expected digest provenance is trusted.

### 40–60 min · Read a real public project

[MLflow examples](https://github.com/mlflow/mlflow/blob/master/examples/README.md) — Public examples of tracking, training and evaluation.

**Investigation:** Inspect public model-artifact examples in MLflow and contrast local storage with versioned object storage. Identify the relevant code or documentation path, explain the design in your own words and compare it with MachineGuard. This is a reading exercise; do not run unknown external code or provision resources.

## Learning by doing — 120 minutes

### 0–20 min · Reproduce the portable worked example

Open the notebook using the Colab badge. Run the setup/worked cells, make one controlled input change and predict the outcome. Attempt the exercise before comparing the solution. Some earlier notebook pairs are compact concept companions; the longer practical task below is essential. Docker/cloud work belongs in a local terminal or a design-only rehearsal.

### 20–75 min · Implement the project task

Create a local manifest validator and a placeholder S3 prefix policy; draft secret references without real credentials.

Start from the [MachineGuard reference](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) and [module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md). Use a disposable branch for changes. If a dependency is unavailable, complete the local simulation or design and mark actual integration as not run.

### 75–105 min · Test and investigate failure behavior

Tamper with a local copy and check rejection; review which IAM identity is allowed to retrieve the object.

### 105–120 min · Compare with solution and record evidence

Retrieve a versioned, approved object, verify metadata before loading and never deserialize unknown content.

Write an evidence note: commit/runtime, exact command or test, expected vs observed output, failure case, limitation, and next improvement. For cloud exercises, include the no-provisioning decision and optional cost/cleanup plan.

## Questions to ponder

- What assumptions connect the mathematical rule or design invariant to the real workflow?
- Which failure is caught by the proposed test, and which failure could still pass unnoticed?
- How does the external project solve the same problem differently, and why might that design fit its workload better?

## Resources

[Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-29.md) · [Conceptual handbook](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/module-04.md) · [Visual companion](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/visuals/day-29.md) · [Public project library](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/project-library.md)
