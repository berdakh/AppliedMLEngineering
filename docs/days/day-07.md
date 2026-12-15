---
title: "07 · API regression and release"
parent: Daily lessons
nav_order: 7
---
# Day 7 · API regression and release

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-07.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-07.ipynb)

## Why this matters

An API can return HTTP 200 while emitting an incorrect score or class. Contract tests verify required fields, types and status codes; numerical regression tests compare known predictions within justified tolerance. End-to-end tests use the actual artifact, not only a fake estimator. Freeze the OpenAPI contract and explicitly review breaking changes.

## Objectives

Explain release contracts and regression tests, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
response={'failure_score':.7,'threshold':.5,'model_version':'fixture','failure_detected':True}
print(response['failure_detected']==(response['failure_score']>=response['threshold']))
```

## Exercise

Implement contract_ok(r): check required fields, score and threshold ranges, nonempty model version, boolean decision and threshold consistency.

```python
def contract_ok(r):
    raise NotImplementedError
```

### Automatic checks

```python
assert contract_ok(response)
assert not contract_ok({**response,'failure_detected':False})
assert not contract_ok({**response,'failure_score':1.2})
assert not contract_ok({**response,'model_version':''})
assert not contract_ok({})
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def contract_ok(r):
    keys={'failure_score','threshold','model_version','failure_detected'}
    if not keys<=r.keys(): return False
    s,t=r['failure_score'],r['threshold']
    return (isinstance(s,(int,float)) and isinstance(t,(int,float)) and 0<=s<=1 and 0<=t<=1 and isinstance(r['model_version'],str) and bool(r['model_version']) and isinstance(r['failure_detected'],bool) and r['failure_detected']==(s>=t))
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Run python -m pytest -q; export /openapi.json from the local server; compare HTTP predictions with Engine.predict on sample.json. Record Python and package versions and actual output. Do not claim real-artifact tests passed if only the fixture tests ran.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**How do contract and regression tests differ?**

Contract tests protect the client-visible interface; regression tests detect behavioral changes on defined reference cases.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://fastapi.tiangolo.com/tutorial/testing/)
