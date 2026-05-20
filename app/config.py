"""Application configuration via pydantic-settings.

Follows Acetra 2.1 pattern: single Settings class in app/config.py,
loaded via get_settings() with LRU caching.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment / .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── App ──────────────────────────────────────────────────────────
    app_name: str = "Acetra 4.0"
    debug: bool = False
    secret_key: str = "change-me-in-production"

    # ── Server ────────────────────────────────────────────────────────
    host: str = "0.0.0.0"
    port: int = 8000

    # ── Database ──────────────────────────────────────────────────────
    database_url: str = "postgresql+psycopg://localhost:5432/acetra4"
    db_pool_max_size: int = 10
    db_pool_timeout: int = 10

    # ── Storage ───────────────────────────────────────────────────────
    s3_endpoint_url: str | None = None
    s3_access_key_id: str | None = None
    s3_secret_access_key: str | None = None
    s3_bucket_designs: str = "acetra4-designs"
    s3_region: str = "us-east-1"

    # ── Auth ──────────────────────────────────────────────────────────
    session_cookie_secure: bool = True
    session_cookie_name: str = "acetra_session"

    # ── Logging ───────────────────────────────────────────────────────
    log_level: str = "info"
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
