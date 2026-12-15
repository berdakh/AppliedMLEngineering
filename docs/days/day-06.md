---
title: "06 · Training artifacts and manifests"
parent: Daily lessons
nav_order: 6
---
# Day 6 · Training artifacts and manifests

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-06.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-06.ipynb)

## Why this matters

A trained artifact includes the estimator and preprocessing pipeline, feature schema, positive-class mapping, threshold, dataset digest and runtime versions. Fit transforms on training data, choose thresholds on validation, report held-out results. SHA-256 detects differences from a trusted expected digest; it does not authenticate an arbitrary manifest. Never deserialize untrusted pickle/joblib files.

## Objectives

Explain artifact integrity and provenance, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
import hashlib,json
blob=b'trusted educational fixture'
manifest={'sha256':hashlib.sha256(blob).hexdigest(),'features':['torque_nm'],'model_version':'demo-v1'}
print(json.dumps(manifest,indent=2))
```

## Exercise

Implement verify(blob,expected) to compare SHA-256 hex digests; accept identical bytes, reject altered bytes.

```python
def verify(blob,expected):
    raise NotImplementedError
```

### Automatic checks

```python
assert verify(blob,manifest['sha256'])
assert not verify(blob+b'changed',manifest['sha256'])
assert not verify(b'',manifest['sha256'])
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def verify(blob,expected):
    return hashlib.sha256(blob).hexdigest()==expected
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Acquire AI4I using the project README, train into a fresh artifact directory with python -m app.train --csv data/ai4i2020.csv --output artifacts/ai4i-v1. Inspect runtime and held-out metrics. Corrupt only a separate copy and verify Engine rejects it before deserialization. AI4I is synthetic, not field validation.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**Does a valid checksum make an unknown pickle safe?**

No. It only confirms consistency with an expected digest. The digest and artifact source must be trusted.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://scikit-learn.org/stable/model_persistence.html)
