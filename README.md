# Microservice Framework Benchmark

This repo contains equivalent microservices built with Flask, FastAPI, Starlette, and Tornado, plus a full benchmarking stack with Docker Compose, Prometheus, Grafana, and Locust.

## Services

Each service exposes:

- `GET /health`
- `POST /work` with JSON: `{ "input": "text", "iterations": 2000 }`
- `GET /metrics` (Prometheus)

All services use the same shared domain and application logic in `shared/`.

## Start The Stack

```bash
docker compose up --build
```

Ports:

- Flask: `http://localhost:5001`
- FastAPI: `http://localhost:5002`
- Starlette: `http://localhost:5003`
- Tornado: `http://localhost:5004`
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000` (admin/admin)
- Locust UI: `http://localhost:8089`
- cAdvisor: `http://localhost:8080`

## Load Testing With Locust

The Locust UI defaults to Flask. To target another service, set the host:

- Flask: `http://flask:8000`
- FastAPI: `http://fastapi:8000`
- Starlette: `http://starlette:8000`
- Tornado: `http://tornado:8000`

You can override the target with:

```bash
docker compose run --rm -e LOCUST_HOST=http://fastapi:8000 locust -f /mnt/locust/locustfile.py
```

Headless example (10 -> 1000 users):

```bash
docker compose run --rm -e LOCUST_HOST=http://fastapi:8000 locust \
  -f /mnt/locust/locustfile.py --headless -u 1000 -r 50 --run-time 5m
```

## Grafana Dashboard

Grafana is pre-provisioned with a dashboard named **Microservice Performance**. It shows:

- Requests per second by service
- P95 latency by service
- 5xx error rate by service

## Tests

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```
