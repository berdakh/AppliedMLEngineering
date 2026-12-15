# Day 9: Multi-stage builds

**Module:** Docker and Compose · **Target:** 150 minutes · **Environment:** Colab companion simulation; full infrastructure work requires local Linux or an explicitly authorized environment.

## Reading

Separate dependency preparation from runtime installation; pin compatible Python and package versions. Measure rather than assume image savings.

In MachineGuard, this principle is applied to an industrial failure-score service. The model, feature schema, deployment configuration and observed outcomes must be independently traceable. The AI4I dataset is a synthetic industrial benchmark; the educational application is not a safety controller.

## Guided lab

Calculate measured image-size reduction.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-09.ipynb) · [Notebook](../notebooks/day-09.ipynb) · [Solution](../solutions/day-09.ipynb)

The notebook is a compact executable concept lab, not a complete production implementation. For the cumulative project, implement the corresponding change in the service or infrastructure, capture evidence, and run regression tests before committing.

## Acceptance criteria

All assertions in the worked example should pass; printed numerical values are demonstrations unless measured on a real system. Document the failure case, the engineering tradeoff, and one limitation. Never provision paid cloud resources from notebook cells.

## Questions to ponder

**Question:** Why does multi-stage builds matter in an ML serving system?

**Answer:** Separate dependency preparation from runtime installation; pin compatible Python and package versions. Measure rather than assume image savings.

**Follow-up:** How would you verify it? Calculate measured image-size reduction. Record the expected result and actual evidence.

## Study plan

30 min reading; 30 min notebook; 70 min project integration; 20 min review and commit.

## Reference

[Official documentation](https://docs.docker.com/)
