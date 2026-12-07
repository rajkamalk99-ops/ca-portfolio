"""Tests for database URL normalisation.

Railway/Render hand out `postgresql://…` URLs, which SQLAlchemy maps to the
psycopg2 driver. This project installs psycopg 3 (`psycopg[binary]`), so a bare
Postgres URL must be rewritten to `postgresql+psycopg://` or every query fails
with ModuleNotFoundError.
"""

import pytest

from app.core.config import Settings


@pytest.mark.parametrize(
    "raw",
    [
        "postgresql://user:pass@host:5432/db",
        "postgres://user:pass@host:5432/db",
    ],
)
def test_bare_postgres_url_gets_psycopg_driver(monkeypatch, raw):
    monkeypatch.setenv("DATABASE_URL", raw)
    settings = Settings(_env_file=None)
    assert settings.database_url == "postgresql+psycopg://user:pass@host:5432/db"
    assert settings.database_backend == "postgresql"
    assert settings.is_sqlite is False


def test_existing_psycopg_prefix_is_preserved(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://user:pass@host:5432/db")
    settings = Settings(_env_file=None)
    assert settings.database_url == "postgresql+psycopg://user:pass@host:5432/db"
    assert "+psycopg+psycopg" not in settings.database_url


def test_ssl_parameters_survive_rewrite(monkeypatch):
    monkeypatch.setenv(
        "DATABASE_URL",
        "postgresql://u:p@host:5432/db?sslmode=require&connect_timeout=10",
    )
    settings = Settings(_env_file=None)
    assert settings.database_url == (
        "postgresql+psycopg://u:p@host:5432/db?sslmode=require&connect_timeout=10"
    )


def test_sqlite_url_untouched(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./data/bookings.db")
    settings = Settings(_env_file=None)
    assert settings.database_url == "sqlite:///./data/bookings.db"
    assert settings.database_backend == "sqlite"
    assert settings.is_sqlite is True


def test_absolute_sqlite_path_untouched(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:////data/bookings.db")
    settings = Settings(_env_file=None)
    assert settings.database_url == "sqlite:////data/bookings.db"
    assert settings.is_sqlite is True


def test_engine_can_be_built_from_rewritten_url(monkeypatch):
    """The normalised URL must be accepted by create_engine (no driver import error)."""
    from sqlalchemy import create_engine

    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost:5432/db")
    settings = Settings(_env_file=None)

    # create_engine imports the DBAPI immediately; this proves psycopg resolves.
    engine = create_engine(settings.database_url)
    assert engine.dialect.name == "postgresql"
    assert engine.dialect.driver == "psycopg"
    engine.dispose()
