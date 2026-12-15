---
title: "03 · Configuration and structured logs"
parent: Daily lessons
nav_order: 3
---
# Day 3 · Configuration and structured logs

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-03.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-03.ipynb)

## Why this matters

Configuration is deployment policy rather than model logic. Read required values at startup and fail before accepting traffic. Structured logs identify a request, model version, status and duration without exposing raw inputs or credentials. A secret environment variable is useful locally but is visible to privileged process inspection. Never log the environment wholesale.

## Objectives

Explain runtime configuration and logs, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
import json
from uuid import uuid4
record={'request_id':str(uuid4()),'model_version':'demo-v1','status':200,'elapsed_ms':3.2,'api_key':'example-only'}
print(json.dumps({k:v for k,v in record.items() if k!='api_key'}))
```

## Exercise

Implement safe_log(record) using an allowlist of request_id, model_version, status and elapsed_ms. Reject accidental credential and payload inclusion by omitting all other fields.

```python
def safe_log(record):
    raise NotImplementedError
```

### Automatic checks

```python
assert safe_log({'status':200,'api_key':'x','payload':[1]})=={'status':200}
assert safe_log({})=={}
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
def safe_log(record):
    allowed={'request_id','model_version','status','elapsed_ms'}
    return {k:v for k,v in record.items() if k in allowed}
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Inspect app/main.py lifespan. Start the service with no MG_API_KEY and confirm failure. Generate a local key, add an allowlisted middleware log record and check it never exposes the key. Preserve the model version from the manifest.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**Why fail startup on invalid settings?**

Fail-fast behavior prevents a broken instance accepting traffic and makes deployment errors diagnosable.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
