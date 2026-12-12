"""Application settings loaded from environment variables / .env file."""

from functools import lru_cache
from pathlib import Path
from typing import Annotated

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    """All runtime configuration. Values come from the environment or `.env`."""

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    # --- app -------------------------------------------------------------
    app_name: str = "FinTax Insights API"
    environment: str = Field(default="development", description="development|staging|production")
    debug: bool = False
    public_url: str = "http://localhost:8000"

    # --- database --------------------------------------------------------
    # Defaults to a local SQLite file; set to a Postgres URL in production, e.g.
    # postgresql+psycopg://user:pass@host:5432/fintax
    database_url: str = f"sqlite:///{BASE_DIR / 'data' / 'bookings.db'}"

    # --- security --------------------------------------------------------
    admin_token: str = Field(default="", description="Required in x-admin-token header")
    # NoDecode stops pydantic-settings from trying to JSON-parse this value,
    # so it can be written as a plain comma-separated string in .env.
    cors_origins: Annotated[list[str], NoDecode] = Field(
        default_factory=lambda: ["http://localhost:8000"]
    )

    # --- email -----------------------------------------------------------
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_secure: bool = False
    smtp_user: str = ""
    smtp_password: str = ""
    mail_from: str = ""
    owner_email: str = ""
    reply_to: str = "supportteam@fintaxinsightsbycavivek.com"

    # --- HTTPS email provider (Resend) -----------------------------------
    # Railway/Render/Fly block outbound SMTP ports (25/465/587). An HTTPS API
    # on port 443 always works. When RESEND_API_KEY is set it wins over SMTP,
    # so production can deliver even where SMTP is firewalled.
    resend_api_key: str = ""
    # Verified sender, e.g. "FinTax Insights <supportteam@...>".
    resend_from: str = ""

    # --- rate limiting ---------------------------------------------------
    rate_limit_max: int = 5
    rate_limit_window_seconds: int = 600

    @field_validator("cors_origins", mode="before")
    @classmethod
    def _split_origins(cls, value: object) -> object:
        """Allow CORS_ORIGINS as a comma-separated string in .env."""
        if isinstance(value, str):
            return [origin.strip() for origin in value.split(",") if origin.strip()]
        return value

    @field_validator("database_url", mode="after")
    @classmethod
    def _normalise_postgres_driver(cls, value: str) -> str:
        """Add the psycopg (v3) driver prefix if a bare Postgres URL is given.

        Railway/Render hand out `postgresql://…`, which SQLAlchemy maps to the
        psycopg2 driver — not installed here. Rewriting it to
        `postgresql+psycopg://…` means a pasted connection string just works.
        """
        for prefix in ("postgresql://", "postgres://"):
            if value.startswith(prefix):
                return value.replace(prefix, "postgresql+psycopg://", 1)
        return value

    @property
    def email_enabled(self) -> bool:
        """True when an HTTPS provider or SMTP is fully configured."""
        if self.resend_api_key:
            return bool(self.owner_email)
        return bool(self.smtp_host and self.owner_email)

    @property
    def email_transport(self) -> str:
        """Active delivery mechanism: 'resend', 'smtp', or 'none'."""
        if self.resend_api_key and self.owner_email:
            return "resend"
        if self.smtp_host and self.owner_email:
            return "smtp"
        return "none"

    @property
    def is_sqlite(self) -> bool:
        return self.database_url.startswith("sqlite")

    @property
    def database_backend(self) -> str:
        """Human-readable backend name, handy for health checks and logs."""
        if self.is_sqlite:
            return "sqlite"
        if "postgresql" in self.database_url:
            return "postgresql"
        return "other"


@lru_cache
def get_settings() -> Settings:
    """Cached settings accessor — safe to use as a FastAPI dependency."""
    return Settings()


settings = get_settings()
