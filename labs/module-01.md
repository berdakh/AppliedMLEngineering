# Module 1 — API engineering (days 1–7)

**Milestone:** a reproducible trained pipeline and authenticated prediction API. Read the [reference implementation](../machineguard/README.md). Work from the machineguard directory. Use a fresh virtual environment and the provided requirements. Do not use failure-mode labels as model features.

| Day | Implementation task | Acceptance evidence |
|---|---|---|
| 1 | Implement the six-field Pydantic contract and a prediction route | valid request returns 200; negative torque returns 422 |
| 2 | Add a bounded batch endpoint with ordered responses | compare individual and batch scores; reject empty and oversized lists |
| 3 | Inject model path/key from environment, add structured request logs | no keys or raw payloads in logs; missing key fails startup |
| 4 | Add a bounded inference limiter | saturation rejects with 503; measure queue time separately |
| 5 | Add constant-time key comparison and versioned routes | wrong/missing key returns 401; OpenAPI contract stable |
| 6 | Train pipeline and create immutable manifest | checksum and runtime check pass; corrupted copy rejected |
| 7 | Add regression tests and freeze API contract | test report, held-out metrics and reproducible commands |

## Worked core

The provided app/contract.py, app/train.py, app/artifact.py and app/main.py implement the single-prediction baseline. The following extension is a worked design for Day 2, not yet wired into the application:

```python
from pydantic import RootModel
from app.contract import Features
from typing import Annotated
from pydantic import Field

class Batch(RootModel[Annotated[list[Features], Field(min_length=1,max_length=128)]]):
    pass
# Within a protected route: return [engine.predict(x) for x in batch.root]
```

For Day 4, bound request admission separately from CPU thread counts. Use a semaphore or bounded executor; reject after a short queue timeout and release in finally. Never run CPU-heavy synchronous inference directly inside an async event loop. A cancellation does not necessarily stop an already-running native computation.

## Assessment

A release passes only if invalid data never reaches the estimator, the exact model version is returned, authentication rejects missing credentials, and the artifact can be reproduced from a recorded dataset hash and seed. Report AP and operational threshold on the held-out split without retuning on test labels.
