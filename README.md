# Acetra 4.0

Next-generation print design studio — FastAPI + HTMX + Jinja2 + PostgreSQL.

## Architecture

| Layer | Directory | Responsibility |
|-------|-----------|----------------|
| UI | `app/` | HTTP endpoints, template rendering, auth middleware |
| Business logic | `services/` | Framework-agnostic algorithms |
| Data access | `core/` | PostgreSQL queries (raw psycopg, no ORM), S3 storage |
| Workers | `workers/` | Background job processors |

## Quick Start

```bash
# Install dependencies
uv sync

# Copy environment config
cp .env.example .env

# Run the web server
uv run uvicorn app.main:app --reload --port 8000
```

## Docker

```bash
docker compose up -d --build
```

Health checks: `GET /healthz` (liveness), `GET /readyz` (readiness)
