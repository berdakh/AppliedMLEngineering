---
title: "01 · Inference contract"
parent: Daily lessons
nav_order: 1
---
# Day 1 · Inference contract

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-01.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-01.ipynb)

## Why this matters

A numerical array is not a sufficient API: clients need units, valid ranges, ordering and output semantics. A Kelvin temperature and a Celsius temperature can both be valid floats yet represent very different physical states. A boundary schema catches invalid values before the estimator can emit plausible nonsense. The six MachineGuard inputs are product type, air/process temperatures in kelvin, rotational speed in rpm, torque in Nm and tool wear in minutes. The score is not automatically calibrated. Return its model version and the threshold used.

## Objectives

Explain the inference contract, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class Reading:
    torque_nm: float
    def __post_init__(self):
        if not math.isfinite(self.torque_nm) or not 0 <= self.torque_nm <= 200:
            raise ValueError('torque outside contract')

print(Reading(40))
```

## Exercise

Implement a safe rotational-speed validator. Accept finite rpm strictly greater than zero and at most 10,000. Return float; reject invalid readings with ValueError.

```python
def validate_rpm(x):
    raise NotImplementedError('implement validation')
```

### Automatic checks

```python
assert validate_rpm(1500)==1500.0
assert validate_rpm(10000)==10000
for x in [0,-1,10001,float('nan'),float('inf')]:
    try: validate_rpm(x)
    except ValueError: pass
    else: raise AssertionError(f'accepted {x}')
print('PASS: five invalid inputs rejected')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def validate_rpm(x):
    if not math.isfinite(x) or not 0 < x <= 10000:
        raise ValueError('rpm outside contract')
    return float(x)
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Read app/contract.py. Run python -m pytest -q from machineguard. Add a test for zero rpm; expect 422. With a trained artifact and server running, send sample.json and inspect the model_version and threshold. Compare the HTTP response with local engine inference.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**Why validate units and ranges rather than relying on Python types?**

Types describe representation, not physical meaning. Explicit feature semantics prevent silent training-serving skew.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://fastapi.tiangolo.com/tutorial/body/)
