# Day 5: Authentication and versioning

**Module:** FastAPI and inference APIs · **Target:** 150 minutes · **Environment:** Colab or local Jupyter.

## Reading

API keys are secrets; compare safely and return a consistent unauthorized response. Version the API independently from the model.

In MachineGuard, this principle is applied to an industrial failure-score service. The model, feature schema, deployment configuration and observed outcomes must be independently traceable. The AI4I dataset is a synthetic industrial benchmark; the educational application is not a safety controller.

## Guided lab

Compare a supplied key without ordinary string equality.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-05.ipynb) · [Notebook](../notebooks/day-05.ipynb) · [Solution](../solutions/day-05.ipynb)

The notebook is a compact executable concept lab, not a complete production implementation. For the cumulative project, implement the corresponding change in the service or infrastructure, capture evidence, and run regression tests before committing.

## Acceptance criteria

All assertions in the worked example should pass; printed numerical values are demonstrations unless measured on a real system. Document the failure case, the engineering tradeoff, and one limitation. Never provision paid cloud resources from notebook cells.

## Interview practice

**Question:** Why does authentication and versioning matter in an ML serving system?

**Answer:** API keys are secrets; compare safely and return a consistent unauthorized response. Version the API independently from the model.

**Follow-up:** How would you verify it? Compare a supplied key without ordinary string equality. Record the expected result and actual evidence.

## Study plan

30 min reading; 30 min notebook; 70 min project integration; 20 min review and commit.

## Reference

[Official documentation](https://fastapi.tiangolo.com/)
