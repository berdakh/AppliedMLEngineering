---
title: "04 · Concurrency and backpressure"
parent: Daily lessons
nav_order: 4
---
# Day 4 · Concurrency and backpressure

**150 minutes · Colab and local project**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/berdakh/AppliedMLEngineering/blob/main/notebooks/day-04.ipynb) · [Solved notebook](https://github.com/berdakh/AppliedMLEngineering/blob/main/solutions/day-04.ipynb)

## Why this matters

Async I/O overlaps waiting but does not create CPU capacity. A synchronous estimator inside an async route blocks the event loop unless delegated to a worker. Bound in-flight work, queue time and thread counts. Little's law L=λW applies to a stable system. Cancellation of a client request may not cancel native compute, so release permits when work finishes.

## Objectives

Explain concurrency and backpressure, execute the worked example, solve a boundary-case exercise, and transfer the behavior into the cumulative service.

## Worked example

```python
import asyncio
async def measure(limit):
    sem=asyncio.Semaphore(limit)
    active=peak=0
    async def work():
        nonlocal active,peak
        async with sem:
            active+=1;peak=max(peak,active)
            await asyncio.sleep(.01)
            active-=1
    await asyncio.gather(*(work() for _ in range(12)))
    return peak
print(await measure(3))
```

## Exercise

Implement peak_concurrency(limit) by invoking measure with a positive limit and rejecting invalid limits.

```python
async def peak_concurrency(limit):
    raise NotImplementedError
```

### Automatic checks

```python
assert await peak_concurrency(1)==1
assert await peak_concurrency(4)==4
try: await peak_concurrency(0)
except ValueError: pass
else: raise AssertionError('zero capacity accepted')
print('PASS')
```

Expected: the tests print PASS after the exercise is correctly implemented. The worked demonstration uses educational fixtures, not measured industrial performance.

## Detailed solution

```python
async def peak_concurrency(limit):
    if limit < 1:
        raise ValueError('invalid capacity')
    return await measure(limit)
```

The solution implements the stated contract explicitly. The tests cover valid and invalid inputs; if a check fails, compare the failing input against the contract before modifying the implementation.

## Local MachineGuard lab

Measure the local service with 1, 4 and 16 simultaneous requests. Add a bounded admission mechanism and reject saturation with 503. Separate queue time from model execution. The async sleep demonstration is not a CPU benchmark.

[Project setup](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) · [Module lab](https://github.com/berdakh/AppliedMLEngineering/blob/main/labs/module-01.md)

## Questions to ponder

**Why can more concurrent requests increase latency?**

Near saturation, requests wait for shared CPU, memory or downstream connections. More outstanding work does not guarantee more throughput.

## Checklist

- [ ] Read and explain the mechanism.
- [ ] Predict and run the worked example.
- [ ] Implement the exercise and pass the checks.
- [ ] Perform the local transfer task and record actual results.

Suggested timing: 30 min reading, 35 min notebook, 65 min local lab, 20 min review.

[Further reading](https://docs.python.org/3/library/asyncio-sync.html)
