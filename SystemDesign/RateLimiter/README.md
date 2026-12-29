# Redis-backed FastAPI Rate Limiter

A local demonstration of a distributed, per-user token-bucket rate limiter.
FastAPI workers share bucket state in Redis, and a Redis Lua script updates each
bucket atomically.

## Requirements

- Python 3.11+
- Docker with Docker Compose

## Setup

Run commands from the repository root (`Recursion`), because the application
imports modules using the `SystemDesign.RateLimiter` package path.

Create and activate a virtual environment if you do not already have one:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r SystemDesign/RateLimiter/requirements.txt
```

Start Redis:

```bash
docker compose -f SystemDesign/RateLimiter/docker-compose.yml up -d
```

## Run the API

From the repository root:

```bash
python -m uvicorn SystemDesign.RateLimiter.app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API docs are at
`http://127.0.0.1:8000/docs`.

Endpoints:

- `GET /health/live` — process liveness; does not consume quota.
- `GET /health/ready` — checks Redis connectivity.
- `GET /api/demo` — requires a demo API key and is rate limited by its mapped
  user ID.

Try a request:

```bash
curl -i -H 'X-API-Key: local-key-user-1' \
  http://127.0.0.1:8000/api/demo
```

The default bucket allows a burst of 10 requests and refills at 1 token per
second. When empty, the API responds with `429 Too Many Requests` and a
`Retry-After` header. If Redis is unavailable, the app fails closed: startup
requires Redis, and later Redis errors return `503 Service Unavailable`.

## Configuration

Environment variables and defaults:

| Variable | Default | Description |
| --- | --- | --- |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection URL |
| `RATE_LIMIT_CAPACITY` | `10` | Maximum burst size |
| `RATE_LIMIT_REFILL_PER_SECOND` | `1` | Tokens restored per second |
| `DEMO_API_KEY_USER_1` | `local-key-user-1` | Demo key mapped to `user-1` |
| `DEMO_API_KEY_USER_2` | `local-key-user-2` | Demo key mapped to `user-2` |

These demo API keys are for local testing only. Replace the demo authentication
with your real authentication system before exposing the service.

## Run tests

Keep Redis running, then run from the repository root:

```bash
python -m pytest -q SystemDesign/RateLimiter/tests
```

## Load test with Locust

Keep the API running in one terminal. From the repository root, launch Locust:

```bash
locust -f SystemDesign/RateLimiter/locustfile.py \
  --host http://127.0.0.1:8000
```

Open `http://localhost:8089` and start a test. Locust users share the same
default API key, so they exercise one user's shared bucket. The current
Locust script marks `429` responses as failures; those indicate that the
limiter is throttling requests, not necessarily an API defect.

## Stop Redis

```bash
docker compose -f SystemDesign/RateLimiter/docker-compose.yml down
```
