# syntax=docker/dockerfile:1

# ---------- ui build stage: compile the React front-end ----------
FROM node:22-slim AS ui

WORKDIR /ui

# Install from the lockfile first so this layer caches well.
COPY ui/package.json ui/package-lock.json ./
RUN npm ci

COPY ui/ ./
# Vite writes straight into ../app/static (see ui/vite.config.js).
RUN npm run build


# ---------- build stage: resolve dependencies with uv ----------
FROM python:3.12-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

WORKDIR /app

# Install only runtime deps first so this layer caches well.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app
COPY alembic ./alembic
COPY alembic.ini ./
# Overwrite the committed build with a fresh one from the ui stage.
COPY --from=ui /app/static ./app/static
RUN uv sync --frozen --no-dev


# ---------- runtime stage ----------
FROM python:3.12-slim AS runtime

RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --create-home --uid 1000 appuser

WORKDIR /app

COPY --from=builder --chown=appuser:appuser /app /app

# Create writable data directories. Both must exist and be owned by appuser:
#   /app/data -> default SQLite location (ephemeral, dev only)
#   /data     -> Docker named-volume mount point
# Also chown /app itself: WORKDIR creates it as root, so COPY --chown only
# fixes the contents, leaving the directory unwritable for appuser.
RUN mkdir -p /app/data /data && chown -R appuser:appuser /app /data

# Default DATABASE_URL to the persistent volume. Railway should override this
# with a Postgres URL; a local `docker compose up` gets durable SQLite storage
# instead of writing into the throwaway image layer.
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    DATABASE_URL="sqlite:////data/bookings.db"

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD curl -fsS "http://localhost:${PORT:-8000}/api/health" || exit 1

# Run migrations then serve. Migrations are idempotent, so this is safe on
# every boot and keeps deploys a single step.
# PORT is injected by Railway/Render; defaults to 8000 locally.
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000} --proxy-headers --forwarded-allow-ips='*'"]
