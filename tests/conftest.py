"""Shared pytest fixtures."""

import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

# Ensure settings load deterministically in tests.
os.environ.setdefault("ADMIN_TOKEN", "test-token")
os.environ.setdefault("SMTP_HOST", "")
os.environ.setdefault("OWNER_EMAIL", "")

from app.db.session import Base, get_db
from app.main import app


@pytest.fixture()
def db_engine():
    """In-memory SQLite shared across connections within a test."""
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture()
def db_session(db_engine) -> Generator[Session, None, None]:
    TestingSession = sessionmaker(bind=db_engine, autoflush=False, expire_on_commit=False)
    session = TestingSession()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def client(db_session) -> Generator[TestClient, None, None]:
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture(autouse=True)
def _reset_rate_limiter():
    """Keep the module-level limiter from leaking state between tests."""
    from app.core.security import rate_limiter

    rate_limiter.reset()
    yield
    rate_limiter.reset()


@pytest.fixture()
def admin_headers() -> dict[str, str]:
    return {"x-admin-token": os.environ["ADMIN_TOKEN"]}


@pytest.fixture()
def valid_payload() -> dict:
    return {
        "name": "Priya Sharma",
        "phone": "+91-9123456789",
        "email": "priya@example.com",
        "country": "India",
        "city": "Hyderabad",
        "preferred_date": "2026-12-18",
        "consult_type": "gst-notice",
        "message": "Need help with a GST notice for FY 2024-25 regarding an ITC mismatch.",
    }
