# Module 6 — MLOps

Days 39–45: capture dataset, code and artifact digests; track experiment metrics; compare candidate and incumbent on a fixed held-out set; define SLOs; monitor feature drift and label coverage; design retraining and rollback. The model manifest already records dataset identity, validation AP and test metrics.

For a binned feature, compute PSI = sum((q-p) log(q/p)), with smoothing for empty bins and fixed reference edges. PSI is sensitive to bin choice and does not prove accuracy degradation. Join delayed failure labels by prediction ID and report coverage alongside performance. Establish operational thresholds from validation and costs, not from test tuning.

Deliverables: model card, candidate comparison, simulated drift report, rollback plan and monitoring dashboard specification. No automatic retraining or cloud monitoring is enabled.
