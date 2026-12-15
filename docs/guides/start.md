---
title: Local setup and learning method
parent: Guides
nav_order: 1
---
# Start here

Read a handbook chapter, then run the worked example in Colab. Predict what each change will do before executing it. Attempt the exercise, open the solved notebook only after a genuine attempt, and transfer the result to the cumulative project. Keep a log of actual outputs, failures and limitations. The portable notebooks need no cloud account. For local deployment:

```bash
git clone https://github.com/berdakh/AppliedMLEngineering.git
cd AppliedMLEngineering/machineguard
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Follow the [project README](https://github.com/berdakh/AppliedMLEngineering/blob/main/machineguard/README.md) for dataset acquisition, training and serving. Exact Python patch version and library versions must match the training artifact. Docker exercises use a local terminal, not a hosted Colab runtime. AWS is optional and requires explicit cost approval.

Follow the [three-hour study plan](../../study/) each day: 60 minutes reading and 120 minutes practical work. The project investigations are read-only by default.
