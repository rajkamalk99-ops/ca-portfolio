"""Configuration parsing tests."""

import pytest

from app.core.config import Settings


def test_cors_origins_from_comma_separated_string(monkeypatch: pytest.MonkeyPatch):
    """CORS_ORIGINS must accept a plain comma-separated string (not JSON)."""
    monkeypatch.setenv("CORS_ORIGINS", "https://a.com, https://b.com ,")
    settings = Settings()
    assert settings.cors_origins == ["https://a.com", "https://b.com"]


def test_cors_origins_empty_string(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("CORS_ORIGINS", "")
    assert Settings().cors_origins == []


def test_database_defaults_to_sqlite(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    settings = Settings(_env_file=None)
    assert settings.is_sqlite is True
    assert settings.database_url.startswith("sqlite:///")


def test_postgres_url_not_treated_as_sqlite(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://u:p@h:5432/db")
    settings = Settings()
    assert settings.is_sqlite is False


def test_email_requires_both_host_and_owner(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SMTP_HOST", "smtp.gmail.com")
    monkeypatch.setenv("OWNER_EMAIL", "")
    assert Settings().email_enabled is False

    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    assert Settings().email_enabled is True

    monkeypatch.setenv("SMTP_HOST", "")
    assert Settings().email_enabled is False
