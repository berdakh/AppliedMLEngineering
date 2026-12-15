# Module 2 — containers and orchestration (days 8–14)

Start with the core Dockerfile and compose.yaml in machineguard. All infrastructure runs locally. Use the exact training Python version; a moving base tag is not reproducible.

| Day | Task | Evidence |
|---|---|---|
| 8 | Build and launch the core API | docker image inspect, readiness response |
| 9 | Compare single-stage and multi-stage images; generate hashed lock | image size and build time, equivalent predictions |
| 10 | Mount immutable artifacts read-only | rejected write, model version switch and rollback |
| 11 | Add PostgreSQL audit and optional Redis cache | SQL row per successful request, cache outage still permits inference |
| 12 | Put Nginx in front of multiple replicas | replica IDs, p95, throughput, error rate |
| 13 | Add durable asynchronous jobs | HTTP 202 and job ID, duplicate delivery safe |
| 14 | Automate stack smoke tests and teardown | clean test environment and preserved named volumes |

## Architecture

```mermaid
flowchart LR
  Client --> Proxy
  Proxy --> API1
  Proxy --> API2
  API1 --> DB[(PostgreSQL)]
  API2 --> DB
  API1 --> Cache[(Redis)]
  API2 --> Cache
  API1 --> Model[Read-only model]
  API2 --> Model
```

## Commands and acceptance

```bash
docker compose config --quiet
docker compose up --build -d
curl -fsS http://127.0.0.1:8000/health/ready
docker compose ps
docker stats --no-stream
docker compose down
```

Never add down -v unless deleting all local data is intentional. The reference Compose file currently implements only the core API. The multi-service extensions are design assignments. A cache must use an immutable model identifier plus canonical feature inputs; a durable queue must not share an evicting cache configuration. Use idempotent transactional completion in PostgreSQL for at-least-once delivery.
