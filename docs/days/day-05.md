---
title: "05 · Authentication and versioning"
parent: Daily lessons
nav_order: 5
---
# Day 5 · Authentication and versioning

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-05.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-05.ipynb)

## Why this matters

Authentication identifies the caller while authorization restricts what it may do. A local API key is a minimal authentication mechanism, not a substitute for TLS or tenant isolation. Compare secrets in constant time when practical. API version identifies interface compatibility; model version identifies learned behavior. A compatible new artifact need not introduce a new API version.

## Objectives

Explain authentication and independent versions, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
import hmac
print(hmac.compare_digest(b'lab',b'lab'))
print(hmac.compare_digest(b'lab',b'wrong'))
```

## Exercise

Implement authorized(supplied,expected) using hmac.compare_digest on UTF-8 bytes. A missing key must return False.

```python
def authorized(supplied,expected):
    raise NotImplementedError
```

### Automatic checks

```python
assert authorized('lab','lab')
assert not authorized(None,'lab')
assert not authorized('wrong','lab')
assert authorized('é','é')
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def authorized(supplied,expected):
    return supplied is not None and hmac.compare_digest(supplied.encode(),expected.encode())
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Run the core API tests and verify missing and invalid keys return 401. Inspect the OpenAPI schema. Plan how two compatible artifact versions can use the same /api/v2/predict route. Never commit the actual key.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**Why separate model and API versions?**

A weights update may preserve the request/response interface while a breaking schema change requires client coordination.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://fastapi.tiangolo.com/tutorial/security/)
