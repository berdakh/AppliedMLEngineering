# Day 54: Real-data training and evaluation

**Module:** Capstone · **Target:** 150 minutes · **Environment:** Colab companion simulation; full infrastructure work requires local Linux or an explicitly authorized environment.

## Reading

Use AI4I with leakage-safe feature selection; its synthetic origin limits claims about actual industrial deployment.

In MachineGuard, this principle is applied to an industrial failure-score service. The model, feature schema, deployment configuration and observed outcomes must be independently traceable. The AI4I dataset is a synthetic industrial benchmark; the educational application is not a safety controller.

## Guided lab

Exclude targets and failure-mode labels from serving features.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-54.ipynb) · [Notebook](../notebooks/day-54.ipynb) · [Solution](../solutions/day-54.ipynb)

The notebook is a compact executable concept lab, not a complete production implementation. For the cumulative project, implement the corresponding change in the service or infrastructure, capture evidence, and run regression tests before committing.

## Acceptance criteria

All assertions in the worked example should pass; printed numerical values are demonstrations unless measured on a real system. Document the failure case, the engineering tradeoff, and one limitation. Never provision paid cloud resources from notebook cells.

## Questions to ponder

**Question:** Why does real-data training and evaluation matter in an ML serving system?

**Answer:** Use AI4I with leakage-safe feature selection; its synthetic origin limits claims about actual industrial deployment.

**Follow-up:** How would you verify it? Exclude targets and failure-mode labels from serving features. Record the expected result and actual evidence.

## Study plan

30 min reading; 30 min notebook; 70 min project integration; 20 min review and commit.

## Reference

[Official documentation](https://fastapi.tiangolo.com/)
