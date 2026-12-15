---
title: "02 · Batch inference"
parent: Daily lessons
nav_order: 2
---
# Day 2 · Batch inference

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-02.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-02.ipynb)

## Why this matters

A batch can amortize fixed per-request cost. If a call costs T(n)=a+bn, throughput is n/T(n), approaching 1/b at large n. Increasing batch size also increases latency and memory. Define whether validation is atomic, preserve input order, bound the batch size and reuse the same model contract. A vectorized estimator is usually faster than a Python loop, but compare measured results.

## Objectives

Explain bounded batch inference, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
def total_ms(n, overhead=5, per_item=2):
    return overhead+n*per_item
for n in [1,4,16,64]:
    print(n,round(1000*n/total_ms(n),1),'illustrative items/s')
```

## Exercise

Implement batch_predict(values, predict, limit=128). Reject empty or oversized batches, preserve order and return the predictions.

```python
def batch_predict(values,predict,limit=128):
    raise NotImplementedError
```

### Automatic checks

```python
assert batch_predict([40,60,20],lambda x:x/100)==[.4,.6,.2]
for v in [[],[1]*129]:
    try: batch_predict(v,lambda x:x)
    except ValueError: pass
    else: raise AssertionError('bad batch accepted')
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def batch_predict(values,predict,limit=128):
    if not 1 <= len(values) <= limit:
        raise ValueError('invalid batch size')
    return [predict(v) for v in values]
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Add a /api/v2/predict/batch route using a Pydantic bounded list and existing Features and Prediction types. Reuse authentication and engine. Test ordering, equivalence, empty and oversized requests. This route is a learner extension, not yet in the core.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**When is batching a bad choice?**

When waiting for a batch violates latency targets or memory grows beyond capacity; throughput benefits must justify the tradeoff.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://fastapi.tiangolo.com/tutorial/body-nested-models/)
