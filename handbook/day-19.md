# Day 19: Integration and contract tests

**Module:** Software architecture and pytest · **Target:** 150 minutes · **Environment:** Colab or local Jupyter.

## Reading

Integration tests verify real boundaries; contracts protect clients against breaking changes.

In MachineGuard, this principle is applied to an industrial failure-score service. The model, feature schema, deployment configuration and observed outcomes must be independently traceable. The AI4I dataset is a synthetic industrial benchmark; the educational application is not a safety controller.

## Guided lab

Check required response fields independently of field order.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-19.ipynb) · [Notebook](../notebooks/day-19.ipynb) · [Solution](../solutions/day-19.ipynb)

The notebook is a compact executable concept lab, not a complete production implementation. For the cumulative project, implement the corresponding change in the service or infrastructure, capture evidence, and run regression tests before committing.

## Acceptance criteria

All assertions in the worked example should pass; printed numerical values are demonstrations unless measured on a real system. Document the failure case, the engineering tradeoff, and one limitation. Never provision paid cloud resources from notebook cells.

## Questions to ponder

**Question:** Why does integration and contract tests matter in an ML serving system?

**Answer:** Integration tests verify real boundaries; contracts protect clients against breaking changes.

**Follow-up:** How would you verify it? Check required response fields independently of field order. Record the expected result and actual evidence.

## Study plan

30 min reading; 30 min notebook; 70 min project integration; 20 min review and commit.

## Reference

[Official documentation](https://docs.pytest.org/en/stable/)
