# MachineGuard — executable core reference

Industrial failure-score classification using the [UCI AI4I 2020 dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset). AI4I is a synthetic industrial benchmark, not field validation. This service is not a safety controller.

## Setup and local training

From this directory, use Python 3.11.12 (or choose another exact patch version consistently for training and serving). Install the requirements in a clean virtual environment. Download AI4I from UCI, extract the CSV, and save it as data/ai4i2020.csv.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m app.train --csv data/ai4i2020.csv --output artifacts/ai4i-v1
export MG_ARTIFACT_PATH=artifacts/ai4i-v1
export MG_API_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python -m pytest -q
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The trainer selects the threshold on validation only and reports held-out average precision and classification metrics. Exact runtime matching is enforced. Only load trusted artifacts.

## Container lab

Train in the exact same Python/package environment as the serving image. For example, with Docker installed, build the image and train using it as a temporary container (create writable artifact directory owned by the host user first):

```bash
mkdir -p artifacts
docker build -t machineguard:course .
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD/data:/data:ro" -v "$PWD/artifacts:/artifacts" machineguard:course python -m app.train --csv /data/ai4i2020.csv --output /artifacts/ai4i-container-v1
```

Use the resulting directory in the Compose artifact path or train to ai4i-v1 in an empty artifacts directory. Ensure UID 10001 can read the artifact files. Then run docker compose up --build -d; inspect readiness and stop with docker compose down. Do not commit keys or artifacts.

## Scope

The core API, training pipeline, checksum verification, Docker configuration and fixture tests are authored, but not executed in this publishing session. PostgreSQL, Redis, queues, reverse proxy, full CI/CD deployment and monitoring integrations are subsequent labs, not implemented in this core reference.
