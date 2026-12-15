# Module 7 — scalability and security

Days 46–52: bound DB connections, prevent cache stampedes, implement admission control and idempotency, redact logs, harden containers, run incident drills.

Use a fixed-concurrency benchmark at 1, 2 and 3 replicas, record p50/p95/p99, successful requests per second and errors. Compare unique vs repeated feature inputs; control cache state and hardware. A closed-loop client can underrepresent overload. Do not infer GPU scaling from CPU benchmarks.

Threat model: untrusted clients, artifact provenance, secret exposure, dependency tampering and cross-tenant access. Use non-root containers, minimal privileges, explicit input bounds, TLS in production and scoped roles. The core Compose file uses local-only port binding and read-only root filesystem. No claim of production-grade security is made.
