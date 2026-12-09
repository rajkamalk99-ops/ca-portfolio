"""SQLAlchemy engine/session setup."""

import logging
from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine, event
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

logger = logging.getLogger(__name__)


class Base(DeclarativeBase):
    """Declarative base for all ORM models."""


def _make_engine():
    url = settings.database_url

    if settings.is_sqlite:
        # Ensure the parent directory exists for file-based SQLite. Failure is
        # not fatal: the directory may already exist and be writable even when
        # we cannot create it, and SQLite will report a clear error if the path
        # really is unusable.
        if ":memory:" not in url:
            db_path = Path(url.replace("sqlite:///", "")).expanduser()
            try:
                db_path.parent.mkdir(parents=True, exist_ok=True)
            except (PermissionError, OSError) as exc:
                logger.warning(
                    "Could not create SQLite directory %s: %s", db_path.parent, exc
                )

        engine = create_engine(
            url,
            connect_args={"check_same_thread": False},
            pool_pre_ping=True,
            future=True,
        )

        @event.listens_for(engine, "connect")
        def _set_sqlite_pragmas(dbapi_connection, _connection_record):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA journal_mode=WAL")
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.close()

        return engine

    # Postgres / other: pool tuning matters under real traffic.
    return create_engine(
        url,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        pool_recycle=1800,
        future=True,
    )


engine = _make_engine()
SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db() -> Generator[Session, None, None]:
    """FastAPI dependency that yields a session and always closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
