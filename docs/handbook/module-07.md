---
title: "07 · Scalability, security and reliability"
parent: Handbook
nav_order: 7
---
# Scalability, security and reliability

## The mental model

Bound in-flight requests, queue depth, database pools and model thread counts. Cache deterministic scores by immutable model identity. Coalesce concurrent misses to avoid stampedes. Persist idempotency identity and side effects together. Security requires an explicit trust model, not just a non-root container.

## Architecture

```text
Client → admission control → replica → cache/model → transactional persistence
```

## Distinctions that matter

Rate limits bound arrival rate; concurrency limits bound simultaneous work. Authentication identifies the caller; authorization limits operations. RTO is acceptable recovery time; RPO is acceptable data loss.

## Quantitative reasoning

If a database allows C connections with R reserved, N replicas should each use at most floor((C−R)/N) under a simple equal budget. Measure latency percentiles and errors together; successful-only latency hides timeouts.

## Practical investigation

Design local saturation and failure experiments, inspect container hardening, implement a local idempotency store and document remaining threats.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 46: Database connection pooling](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-46.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-46.ipynb)
- [Day 47: Caching and stampede control](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-47.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-47.ipynb)
- [Day 48: Rate limiting and backpressure](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-48.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-48.ipynb)
- [Day 49: Idempotency and retries](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-49.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-49.ipynb)
- [Day 50: API security and threat modeling](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-50.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-50.ipynb)
- [Day 51: Container hardening and supply chain](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-51.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-51.ipynb)
- [Day 52: Reliability and incident response](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-52.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-52.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-07.md) · [Primary documentation](https://owasp.org/www-project-api-security/)
