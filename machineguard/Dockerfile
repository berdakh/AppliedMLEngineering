# syntax=docker/dockerfile:1
ARG PYTHON_BASE=python:3.11.12-slim
FROM ${PYTHON_BASE} AS build
WORKDIR /build
COPY requirements.txt .
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt && /opt/venv/bin/pip check
FROM ${PYTHON_BASE}
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY --from=build /opt/venv /opt/venv
COPY app app
RUN groupadd -g 10001 mg && useradd -u 10001 -g mg mg
USER 10001:10001
EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=5s CMD ["python","-c","import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/ready',timeout=3)"]
CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
