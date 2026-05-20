"""Acetra 4.0 — FastAPI application entry point.

Follows Acetra 2.1 patterns:
- lifespan for startup/teardown
- /static mounted for static assets
- health check endpoints at /healthz and /readyz
- middleware stack for logging, security, CSRF
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Application lifespan: startup / shutdown."""
    # TODO: initialise DB pool, S3 client, etc.
    yield
    # TODO: tear down resources


def create_app() -> FastAPI:
    """Build and return the FastAPI application."""
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        lifespan=lifespan,
    )

    # ── Static files ─────────────────────────────────────────────────
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

    # ── Health checks ────────────────────────────────────────────────
    @app.get("/healthz")
    async def healthz():
        return {"status": "ok"}

    @app.get("/readyz")
    async def readyz():
        # TODO: check DB connectivity before returning ok
        return {"status": "ok"}

    # ── Routers ──────────────────────────────────────────────────────
    # TODO: register app routers (api, routes, auth)

    return app


app = create_app()
