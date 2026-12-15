---
title: "04 · AWS architecture and cost"
parent: Handbook
nav_order: 4
---
# AWS architecture and cost

## The mental model

ECR holds images, ECS runs tasks and reconciles service replicas, ALB routes to eligible targets, S3 holds model artifacts and CloudWatch receives logs. IAM execution and task roles have different trust and permission requirements. Network placement determines ingress and egress.

## Architecture

```text
ECR → ECS tasks ← ALB; ECS task → S3; logs → CloudWatch
```

## Distinctions that matter

Task definition is configuration; task is execution; service reconciles desired state. Security groups are stateful allowlists. A private subnet does not automatically mean no egress. Budgets alert but do not cap spending.

## Quantitative reasoning

Estimate monthly cost as N·hours·rate + storage + network + load balancer + logs + optional database. Rates vary by region and time. NAT gateways and retained snapshots can outlive compute. Use current pricing; never assume a free tier.

## Practical investigation

Create a fictional resource inventory, cost estimate, scoped IAM policy and teardown order. Do not provision without explicit approval.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 22: AWS architecture and billing](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-22.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-22.ipynb)
- [Day 23: IAM least privilege](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-23.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-23.ipynb)
- [Day 24: AWS CLI and identity](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-24.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-24.ipynb)
- [Day 25: ECR image registry](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-25.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-25.ipynb)
- [Day 26: ECS task definitions](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-26.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-26.ipynb)
- [Day 27: VPC and security groups](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-27.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-27.ipynb)
- [Day 28: Load balancers and ECS services](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-28.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-28.ipynb)
- [Day 29: S3 artifacts and secrets](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-29.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-29.ipynb)
- [Day 30: Cloud deployment rehearsal and cleanup](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-30.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-30.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-04.md) · [Primary documentation](https://docs.aws.amazon.com/)
