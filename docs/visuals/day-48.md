---
title: "48 · Rate limiting and backpressure"
parent: Industry examples and visual atlas
nav_order: 48
---
# Day 48 · Rate limiting and backpressure

## Why industry uses this

A customer sends a sudden burst of inference requests. Rate and in-flight limits protect other customers and ensure bounded memory rather than allowing endless queues.

*Illustrative industry scenario; no named company or measured deployment is asserted.*

## Visual mental model

![Incoming requests → Rate limiter → Concurrency admission → Serve or reject](https://raw.githubusercontent.com/berdakh/AppliedMLEngineering/main/docs/assets/diagrams/day-48.svg)

Read the diagram from top to bottom. Identify which component owns state, where a failure can occur, and what evidence would show correct behavior.

## Key equation or engineering invariant

```text
tokens(t+Δ)=min(B,tokens(t)+rΔ)
```

Token bucket capacity B and refill rate r; admitting one request consumes a token.

## Questions to ponder

1. Where would this mechanism fail in the illustrated workflow?
2. What observable test or metric would distinguish successful behavior from failure?
3. How would the decision change under a stricter latency, cost or reliability requirement?

## References and practice

[Technical reference](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html) · [Daily reading](https://github.com/berdakh/AppliedMLEngineering/blob/main/handbook/day-48.md) · [Notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/notebooks/day-48.ipynb) · [Solution](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-48.ipynb)
