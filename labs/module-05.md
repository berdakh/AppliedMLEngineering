# Module 5 — CI/CD

Days 31–38: validate pull requests with least-privilege permissions; install dependencies in a clean environment; run unit/contract tests; build and scan a container; promote the exact digest; design OIDC trust scoped to repository/environment; rehearse rollback. The included workflow tests the course structure and core API only. It does not deploy or access secrets.

Create a deliberately failing assertion on a feature branch, observe the CI failure, then fix it. For deployment design, require an approved environment and immutable image digest, readiness gate and verified rollback artifact. Avoid pull_request_target with untrusted checkout. Pin third-party actions to reviewed full commit SHAs before production use.
