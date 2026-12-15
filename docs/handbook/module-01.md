---
title: "01 · The inference boundary"
parent: Handbook
nav_order: 1
---
# The inference boundary

## The mental model

A trained model is a function; a service is a contract with other programs. The HTTP layer validates transport data, authenticates callers, maps input into a model pipeline, and converts the result into a versioned response. The estimator must not be loaded on every request.

## Architecture

```text
Client → schema validation → authentication → feature pipeline → estimator → threshold → response
```

## Distinctions that matter

HTTP 422 means the input violates the contract; 401 means authentication failed; 503 means the system cannot currently serve the request. An HTTP 200 does not establish statistical correctness.

## Quantitative reasoning

Batching can amortize fixed overhead: if T(n)=a+bn, throughput is n/T(n). As n increases, throughput approaches 1/b while request latency and memory increase. Under stable arrival conditions Little's law L=λW relates average outstanding requests, throughput and waiting time. Neither equation proves scalability; measure.

## Practical investigation

Train and serve the core MachineGuard model. Compare local and HTTP scores, then test invalid inputs and the missing API key.

## Check your understanding

Explain the architecture without reading the diagram; identify a failure at each boundary; predict how the system responds; distinguish what a test proves from what it cannot prove. Keep an evidence log of commands, observed output and limitations.

## Daily lessons

- [Day 1: Inference contract](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-01.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-01.ipynb)
- [Day 2: Batch inference](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-02.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-02.ipynb)
- [Day 3: Configuration and structured logs](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-03.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-03.ipynb)
- [Day 4: Concurrency and backpressure](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-04.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-04.ipynb)
- [Day 5: Authentication and versioning](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-05.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-05.ipynb)
- [Day 6: Training artifacts and manifests](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-06.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-06.ipynb)
- [Day 7: API regression and release](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-07.md) — [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-07.ipynb)

[Practical lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md) · [Primary documentation](https://fastapi.tiangolo.com/)
