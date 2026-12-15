# Day 8: Containerizing inference

**Module:** Docker and Compose · **Target:** 150 minutes · **Environment:** Colab companion simulation; full infrastructure work requires local Linux or an explicitly authorized environment.

## Reading

An image packages the runtime; a container is a running instance. Bind the service to 0.0.0.0 inside the container and publish only loopback locally.

In MachineGuard, this principle is applied to an industrial failure-score service. The model, feature schema, deployment configuration and observed outcomes must be independently traceable. The AI4I dataset is a synthetic industrial benchmark; the educational application is not a safety controller.

## Guided lab

Distinguish image identity from container identity.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-08.ipynb) · [Notebook](../notebooks/day-08.ipynb) · [Solution](../solutions/day-08.ipynb)

The notebook is a compact executable concept lab, not a complete production implementation. For the cumulative project, implement the corresponding change in the service or infrastructure, capture evidence, and run regression tests before committing.

## Acceptance criteria

All assertions in the worked example should pass; printed numerical values are demonstrations unless measured on a real system. Document the failure case, the engineering tradeoff, and one limitation. Never provision paid cloud resources from notebook cells.

## Questions to ponder

**Question:** Why does containerizing inference matter in an ML serving system?

**Answer:** An image packages the runtime; a container is a running instance. Bind the service to 0.0.0.0 inside the container and publish only loopback locally.

**Follow-up:** How would you verify it? Distinguish image identity from container identity. Record the expected result and actual evidence.

## Study plan

30 min reading; 30 min notebook; 70 min project integration; 20 min review and commit.

## Reference

[Official documentation](https://docs.docker.com/)
