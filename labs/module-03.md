# Module 3 — architecture and pytest

Days 15–21: extract the pure prediction service; inject repositories and estimators; write boundary tests, parametrized invalid-input tests, integration fixtures, migration scripts and an architecture decision record. Start with machineguard/tests/test_api.py.

```bash
cd machineguard
python -m pytest -q
```

Add an estimator fixture counting invocations. Assert malformed input invokes it zero times. Add a temporary directory test that copies an artifact, changes one byte, and expects ValueError before deserialization. Integration tests must use isolated databases and explicit setup/teardown; unit tests must not require Docker or credentials. Evaluate coverage of failure paths rather than chasing an arbitrary percentage.

Deliverables: test report, dependency graph, OpenAPI snapshot, migration rollback plan and ADR explaining why the API, domain and persistence boundaries are separated.
