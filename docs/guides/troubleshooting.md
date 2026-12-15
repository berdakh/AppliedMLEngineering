---
title: Troubleshooting
parent: Guides
nav_order: 2
---
# Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Colab cannot open notebook | invalid path or temporary service failure | open the GitHub file and retry badge |
| ModuleNotFoundError | incorrect environment | activate virtualenv and install requirements |
| Artifact runtime mismatch | Python patch or libraries differ | retrain in serving runtime, never bypass |
| HTTP 401 | missing/invalid key | set local key and X-API-Key header |
| HTTP 422 | invalid fields or units | compare sample.json and OpenAPI |
| Docker port conflict | existing listener | inspect and stop only intended service or change host port |
| Data lost after teardown | volume deleted | restore verified backup; avoid down -v |
| Uncertain AWS cost | incomplete inventory | do not provision; use current calculator |

Report OS, Python version, commit SHA, command and sanitized traceback. Never post keys or sensitive data.
