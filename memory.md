# memory.md — Project Architecture Reference

> Purpose: fast, low-context orientation for AI/dev work on this repo.
> **Read only the section you need** — each section is self-contained.
> Keep this file updated when architecture, deployment, or data model changes.

**Repo:** `rajkamalk99-ops/ca-portfolio` · **Branch:** `main` · **Python:** 3.12 · **Pkg mgr:** `uv`

---

## 0. Index

| § | Section | Use when |
|---|---|---|
| 1 | [One-paragraph summary](#1-summary) | Need the gist |
| 2 | [Architecture diagram](#2-architecture) | Understanding request flow |
| 3 | [Repo map](#3-repo-map) | Finding a file |
| 4 | [Backend layers](#4-backend-layers) | Changing API/DB/email logic |
| 5 | [Data model & migrations](#5-data-model--migrations) | Schema changes |
| 6 | [Frontend / UI hosting](#6-frontend--ui-hosting) | Editing pages or form JS |
| 7 | [Config & env vars](#7-config--env-vars) | Adding a setting |
| 8 | [Deployment](#8-deployment) | Shipping / infra questions |
| 9 | [Local dev & commands](#9-local-dev--commands) | Running things |
| 10 | [Tests](#10-tests) | Adding/validating tests |
| 11 | [Gotchas & invariants](#11-gotchas--invariants) | Before you break something |
| 12 | [Change log](#12-change-log) | Recent history |

---

## 1. Summary

Single-container **FastAPI** app that serves both a **static marketing site** and a
**consultation-booking REST API** for "FinTax Insights by CA Vivek" (a CA practice).
SQLAlchemy 2.0 ORM + Alembic migrations; SQLite locally, PostgreSQL in production.
Bookings are persisted first, then **SMTP** notifications are sent (owner alert +
client acknowledgement) — email failure never loses a booking. Admin endpoints are
guarded by a shared `x-admin-token` header. No frontend build step, no JS framework.

---

## 2. Architecture

```mermaid
flowchart LR
  B[Browser] -->|GET / , /admin.html| F[FastAPI static handlers]
  B -->|POST /api/bookings| R[bookings router]
  B -->|GET/PATCH /api/bookings* + x-admin-token| R
  R --> RL[RateLimiter in-process]
  R --> S[services/bookings.py]
  S --> DB[(SQLite / Postgres)]
  R --> E[services/email.py SMTP]
  E --> M[Owner + Client mail]
  H[/api/health/] --> C[settings]
```

**Request path:** `app/main.py` (app factory, CORS, static mounts, 404 SPA fallback)
→ `app/api/routes/*` → `app/services/*` → `app/db/session.py` engine.

**Lifespan startup:** logs environment, verifies SMTP transport (non-fatal), warns if
`ADMIN_TOKEN` is empty (admin routes then return 404).

---

## 3. Repo map

```
app/
  main.py                 # create_app(): routers, CORS, static, 404 fallback, lifespan
  api/routes/
    bookings.py           # POST public + GET/GET{id}/PATCH{id} admin
    health.py             # GET /api/health
  core/
    config.py             # pydantic-settings Settings + get_settings() (lru_cache)
    constants.py          # CONSULT_TYPES, BookingStatus, BRAND_* copy
    security.py           # require_admin, RateLimiter, client_ip
  db/session.py           # Base, engine factory, SessionLocal, get_db
  models/booking.py       # Booking ORM model
  schemas/booking.py      # Pydantic request/response contracts
  services/
    bookings.py           # CRUD helpers
    email.py              # SMTP transport + HTML/text templates
  static/
    index.html            # SERVED marketing site (hash-routed SPA, ~63KB)
    admin.html            # SERVED bookings viewer (token in localStorage-less input)
alembic/                  # env.py reads URL from settings; versions/
tests/                    # pytest: bookings, config, database_url, email_transport
scripts/
  dev_smtp.py             # local SMTP sink (aiosmtpd)
  verify_email.py         # SMTP login check + real test send
index.html                # ⚠️ STALE demo copy at repo root — NOT served, ignore
Dockerfile, docker-compose.yml, pyproject.toml, uv.lock, alembic.ini
.github/workflows/ci.yml  # lint + pytest, then docker build on main
.vscode/                  # launch.json (uvicorn/pytest/alembic), settings.json
```

---

## 4. Backend layers

**Routes** (`app/api/routes/bookings.py`, prefix `/api/bookings`)
| Method | Path | Auth | Notes |
|---|---|---|---|
| POST | `/api/bookings` | public | rate-limited by IP; returns `BookingCreated` (201) |
| GET | `/api/bookings` | admin | `?status=&limit=1..200&offset=` |
| GET | `/api/bookings/{id}` | admin | 404 if missing |
| PATCH | `/api/bookings/{id}` | admin | body `{status}` only (`extra="forbid"`) |

**Auth** (`core/security.py`): `require_admin` compares `x-admin-token` with
`hmac.compare_digest`. Empty `ADMIN_TOKEN` ⇒ **404** (feature hidden), wrong token ⇒ **401**.

**Rate limit**: module-level `RateLimiter` (sliding window, `threading.Lock`,
`time.monotonic`). In-process only — breaks with multiple workers/replicas (would need Redis).
Key = `client_ip()` which honours `x-forwarded-for`.

**Services**: `create_booking` commits + refreshes; `list_bookings` returns
`(rows, total)` ordered by `created_at desc, id desc`; `update_booking_status` commits.

**Schemas**: `BookingCreate` (`extra="forbid"`, strips whitespace, blank email/date/source
→ `None`), `BookingRead`, `BookingCreated` (includes `EmailDeliveryStatus`),
`BookingList`, `BookingStatusUpdate`, `HealthResponse`.

---

## 5. Data model & migrations

**Table `bookings`** (`app/models/booking.py`)

| Column | Type | Notes |
|---|---|---|
| id | int PK autoincrement | |
| name | String(120) | required |
| phone | String(20) | required, regex `^[+()\d\s.\-]+$`, 7–20 chars |
| email | String(160) | nullable |
| country | String(80) | nullable, display name e.g. "United Arab Emirates" |
| city | String(80) | nullable |
| preferred_date | Date | nullable |
| consult_type | String(40) | one of `CONSULT_TYPES` keys |
| message | Text | required, 10–4000 chars |
| status | Enum(native_enum=False, len 20) | default `new` |
| source | String(60) | defaults to `"website"` in service |
| ip / user_agent | String(64) / String(300) | captured from request |
| created_at / updated_at | DateTime(tz) | server_default `now()`, `onupdate` |

Indexes: `ix_bookings_created_at`, `ix_bookings_status`, `ix_bookings_phone`.

**Consult types:** `it-notice`, `gst-notice`, `compliance`, `planning`, `nri`, `business`.
**Statuses:** `new`, `contacted`, `scheduled`, `completed`, `cancelled`.

**Migrations:** `f229a689583a` (create bookings) → `b7c1d4e2a9f0` (add country/city).
`alembic/env.py`
overrides `sqlalchemy.url` from `settings.database_url`; uses `render_as_batch` on SQLite.
New migration: `uv run alembic revision --autogenerate -m "msg"` → review → commit.

---

## 6. Frontend / UI hosting

- **React + Vite** source lives in `ui/`; `npm run build` emits the bundle into
  `app/static/` (`index.html`, `admin.html`, hashed `assets/*`). Never edit
  `app/static/*` by hand — it is generated.
- Served by FastAPI from `app/static/`:
  - `GET /` → `static/index.html`
  - `GET /admin.html` → `static/admin.html`
  - `/assets/*` → `StaticFiles(directory=app/static)`
  - Unknown non-`/api/` path → `index.html` (SPA shell fallback); `/api/*` → JSON 404.
- **Routing:** hash router in `ui/src/hooks/useHashRoute.js` (`#page`, `#page/anchor`,
  `#page?query`). `ui/src/App.jsx` maps route ids to pages; `ServicePage` renders any
  practice area from `ui/src/data/services/*`.
- **Navigation:** `ui/src/data/navigation.js` derives every dropdown from the service
  content, so a tab always lists what that page actually offers. Children are
  `{ label, href }` links to `#page/<group-slug>` or `#page/item-<slug>` (guided items
  link to `#page/<guide-slug>`); `{ heading }` entries separate merged practice areas.
  Anchor ids are produced by `ui/src/data/slug.js` and applied in `ServicePage`.
  The Income Tax / GST / Compliance tab is intentionally compact (one entry per
  practice area + TDS/TCS), not one entry per service.
- **Header** (`ui/src/components/layout/Header.jsx`): dropdowns open on click *and*
  hover, close on outside click / Escape / mouse-leave; the last dropdown is
  right-aligned. The header bar spans the full viewport — brand pinned left, nav
  pinned right. Below 1280px the nav collapses to the burger + `<details>` panel.
- **`admin.html`** is a read-only table viewer: user pastes the admin token into an
  input, JS calls `GET /api/bookings?limit=200[&status=]` with `x-admin-token`.

---

## 7. Config & env vars

`app/core/config.py` — `Settings(BaseSettings)`, reads `.env` at repo root, `extra="ignore"`,
case-insensitive. `settings` is a module-level cached singleton (`get_settings()`).

| Var | Default | Notes |
|---|---|---|
| `ENVIRONMENT` | `development` | |
| `DEBUG` | `false` | sets log level |
| `PUBLIC_URL` | `http://localhost:8000` | used in email links |
| `DATABASE_URL` | `sqlite:///<repo>/data/bookings.db` | auto-rewrites `postgresql://`/`postgres://` → `postgresql+psycopg://` |
| `ADMIN_TOKEN` | `""` | empty ⇒ admin disabled (404) |
| `CORS_ORIGINS` | `http://localhost:8000` | comma-separated (`NoDecode` + validator) |
| `RATE_LIMIT_MAX` / `RATE_LIMIT_WINDOW_SECONDS` | `5` / `600` | |
| `SMTP_HOST`, `SMTP_PORT`(587), `SMTP_SECURE`(false), `SMTP_USER`, `SMTP_PASSWORD` | | |
| `MAIL_FROM`, `OWNER_EMAIL`, `REPLY_TO` | `REPLY_TO=supportteam@fintaxinsightsbycavivek.com` | |

Derived properties: `email_enabled` (needs **both** `smtp_host` and `owner_email`),
`is_sqlite`, `database_backend` (`sqlite`/`postgresql`/`other`).

**Email subsystem** (`services/email.py`): builds text + HTML (`_shell`, `_row`) for owner
and client; `_resolve_ipv4()` forces IPv4 (Railway/Render have no IPv6 route);
`_open_connection()` uses `SMTP_SSL` for port 465/`SMTP_SECURE`, else STARTTLS if offered;
`send_booking_emails()` **never raises** and returns `EmailDeliveryStatus`.

---

## 8. Deployment

**Dockerfile** — multi-stage:
1. `builder`: `python:3.12-slim` + `uv`; `uv sync --frozen --no-dev` (deps layer cached
   before copying `app/`, `alembic/`, `alembic.ini`).
2. `runtime`: `python:3.12-slim`, installs `curl`, creates non-root `appuser` (uid 1000),
   copies `/app`, creates writable `/app/data` and `/data`, `chown`s `/app` itself.
   - `ENV DATABASE_URL="sqlite:////data/bookings.db"` (4 slashes = absolute; volume-backed)
   - `EXPOSE 8000`; `HEALTHCHECK` → `curl /api/health`
   - `CMD`: `alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000} --proxy-headers --forwarded-allow-ips='*'`
   - Migrations run on every boot (idempotent) ⇒ deploy is one step.

**docker-compose.yml** — one `api` service, `env_file: .env`, port 8000, named volume
`db-data:/data`, `DATABASE_URL` defaults to the volume SQLite path but is overridable.

**Production (recommended: Railway)** — deploy from GitHub, Dockerfile auto-detected,
add Postgres add-on, set env vars (`DATABASE_URL` from `${{Postgres.DATABASE_URL}}`; the
`+psycopg` prefix is added automatically). Render and VPS+Caddy also documented in README.
`.dockerignore` excludes `tests/`, `scripts/`, `README.md`, `.env`, `data/`, `*.db`.

**CI** (`.github/workflows/ci.yml`): on push/PR to `main` → `uv sync --frozen`,
`ruff check .`, `pytest`; on `main` also `docker build`.

---

## 9. Local dev & commands

```bash
uv sync                                  # install (creates .venv)
cp .env.example .env                     # set ADMIN_TOKEN at minimum
uv run alembic upgrade head              # create DB
uv run uvicorn app.main:app --reload     # http://localhost:8000
uv run pytest                            # tests
uv run ruff check . && uv run ruff format .
uv run python scripts/dev_smtp.py 2525   # local SMTP sink
uv run python scripts/verify_email.py    # SMTP login + test send
```

URLs: `/` site · `/admin.html` viewer · `/api/docs` Swagger · `/api/redoc` · `/api/health`.

---

## 10. Tests

`tests/conftest.py` sets `ADMIN_TOKEN=test-token`, disables SMTP, uses in-memory SQLite
(`StaticPool`) and overrides `get_db`; autouse fixture resets the rate limiter.
Fixtures: `db_engine`, `db_session`, `client`, `admin_headers`, `valid_payload`.

| File | Covers |
|---|---|
| `test_bookings.py` | health, create (success/no-email/blank-email/validation/invalid type/email/short msg), admin auth, list/get/patch, status filter, rate limit, static serving, JSON 404 |
| `test_config.py` | CORS parsing, SQLite default, Postgres detection, email_enabled |
| `test_database_url.py` | `postgres://`→`+psycopg` rewrite, ssl params preserved, sqlite untouched, engine builds |
| `test_email_transport.py` | `_resolve_ipv4` behaviour (literal, DNS failure, empty, real Gmail) |

---

## 11. Gotchas & invariants

- **Booking must never be lost to email failure** — commit happens before send; email
  errors are swallowed and reported in `EmailDeliveryStatus`.
- **`status` is stored as the enum *name*** (`NEW`, `CONTACTED`, …) because
  `Enum(native_enum=False)` defaults to names, while the API accepts/returns the
  *value* (`new`, `contacted`, …). Don't "fix" one side without a migration.
- **Empty `ADMIN_TOKEN` ⇒ 404, not 401** (endpoints hidden by design).
- **Rate limiter is per-process** — multi-worker deploys need Redis.
- **SQLite needs 4 slashes** for absolute paths (`sqlite:////data/...`).
- **`_resolve_ipv4` is load-bearing** on Railway/Render (no IPv6 route).
- **Edit `app/static/index.html`**, not the stale root `index.html`.
- `pyproject.toml` uses an **inline readme** because `README.md` is dockerignored.
- Ruff ignores: `B008` (FastAPI `Depends` defaults), `E501` in email/bookings, `RUF001`
  in constants (en-dashes), `E501`/`RUF001` in generated migrations.

---

## 12. Change log

Recent commits (newest first) — see `git log` for detail:

- `36e9cc0` Normalise Postgres URLs; health reports DB backend
- `a5c8125` Revert Resend HTTPS transport (Railway blocks outbound SMTP)
- `bb3281e` Add Resend HTTPS transport *(reverted)*
- `f242ce2` Force IPv4 for SMTP (fixes `Errno 101` on Railway)
- `05025c8` Fix `PermissionError` on `/app/data` in container
- `559095e` Fix Railway Docker build: drop cache mounts, honour injected `PORT`
- `007440b` Fix Docker build blockers for deployment
- `c87ae0a` Add `scripts/verify_email.py`
- `673b397` Add VSCode configs
- `c15a105` Backend implementation (FastAPI + bookings + email)
- `bbdab70` Website update; earlier commits are the static-site-only era

**Current state:** FastAPI backend + React/Vite site (`ui/` → `app/static/`),
SQLite/Postgres, SMTP email (IPv4-forced), Docker/Railway deploy, CI green.

**Uncommitted work:** nav dropdowns are now generated from `ui/src/data/services/*`
(so Property Purchases / Property Tax Planning appear under Tax & Financial Planning)
and open on click as well as hover; service cards carry anchor ids so every dropdown
link scrolls to its section.
