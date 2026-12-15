# MachineGuard starter

Educational predictive maintenance project using [UCI AI4I 2020](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset). The dataset is synthetic, not field-validated. Train on the six serving features; exclude identifiers, failure-mode labels and target from features. Use a stratified training/validation/test split, select the decision threshold on validation and report held-out results. This starter is not a complete implementation. The notebooks use independent simulations, and full project integration, containers, CI and AWS deployment still require implementation and testing.

Target API: POST /api/v2/predict, GET /health/live, GET /health/ready. Keep artifacts immutable and verify trusted checksums. Never deserialize unknown artifacts.
