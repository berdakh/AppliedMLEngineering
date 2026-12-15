---
title: "02 · Containers and orchestration"
parent: Handbook
nav_order: 2
---
# Containers and orchestration

## The mental model

An image defines the packaged filesystem and runtime configuration. A container adds a running process, isolated namespaces and a disposable writable layer. A bind mount exposes a host directory; a named volume stores data outside the container lifecycle. Read-only mounting does not stop the host changing an artifact.

## Architecture

```text
Client → reverse proxy → API replicas → shared database; replicas → optional cache and immutable artifacts
```

## Distinctions that matter

Compose service names are DNS identities scoped to a network. localhost inside a container is that container. Health checks assess readiness; startup dependencies do not guarantee later availability. Redis can be an optional cache but must not be the only durable record.

## Quantitative reasoning

Scaling efficiency E(N)=T(N)/(N·T(1)). A workload with serial fraction s has idealized Amdahl speedup 1/(s+(1-s)/N). Real replicas compete for CPU, RAM, bandwidth and database connections. Separate cache-hit and cache-miss measurements.

## Practical investigation

Build the core Dockerfile, train in its exact runtime, mount artifacts and inspect readiness. Design multi-service extensions and record which components actually run.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 8: Containerizing inference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-08.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-08.ipynb)
- [Day 9: Multi-stage builds](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-09.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-09.ipynb)
- [Day 10: Volumes and model persistence](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-10.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-10.ipynb)
- [Day 11: Compose and service discovery](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-11.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-11.ipynb)
- [Day 12: Reverse proxies and load balancing](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-12.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-12.ipynb)
- [Day 13: Background workers and queues](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-13.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-13.ipynb)
- [Day 14: Container integration and release](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-14.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-14.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-02.md) · [Primary documentation](https://docs.docker.com/compose/)
