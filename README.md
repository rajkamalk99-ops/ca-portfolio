# FinTax Insights by CA Vivek

Website + consultation booking API for a Chartered Accountant practice.

- **Backend:** FastAPI + SQLAlchemy 2.0 + Alembic
- **Database:** SQLite locally, PostgreSQL in production
- **Package manager:** [uv](https://docs.astral.sh/uv/)
- **Frontend:** static HTML/CSS/JS served by the same FastAPI app
- **Email:** SMTP notifications to the owner and the client

---

## Quick start

```bash
# 1. Install dependencies (creates .venv automatically)
uv sync

# 2. Create your config
cp .env.example .env
#    then set ADMIN_TOKEN at minimum

# 3. Create the database
uv run alembic upgrade head

# 4. Run the dev server
uv run uvicorn app.main:app --reload --port 8000
```

Open <http://localhost:8000> for the site, <http://localhost:8000/admin.html>
for the bookings viewer, and <http://localhost:8000/api/docs> for interactive
API documentation.

### Common commands

| Task | Command |
| --- | --- |
| Install / sync deps | `uv sync` |
| Run dev server | `uv run uvicorn app.main:app --reload` |
| Run tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` |
| Apply migrations | `uv run alembic upgrade head` |
| New migration | `uv run alembic revision --autogenerate -m "message"` |
| Add a dependency | `uv add <package>` |
| Add a dev dependency | `uv add --dev <package>` |

---

## Project structure

```
.
├── app/
│   ├── main.py               # FastAPI app factory, static serving, lifespan
│   ├── api/routes/
│   │   ├── bookings.py       # public submit + admin CRUD
│   │   └── health.py         # /api/health
│   ├── core/
│   │   ├── config.py         # pydantic-settings, reads .env
│   │   ├── constants.py      # consult types, statuses, brand copy
│   │   └── security.py       # admin token auth + rate limiter
│   ├── db/session.py         # engine, session factory, get_db dependency
│   ├── models/booking.py     # SQLAlchemy ORM model
│   ├── schemas/booking.py    # Pydantic request/response models
│   ├── services/
│   │   ├── bookings.py       # DB operations
│   │   └── email.py          # SMTP notifications
│   └── static/               # index.html, admin.html
├── alembic/                  # migrations
├── tests/                    # pytest suite
├── scripts/dev_smtp.py       # local SMTP sink for testing emails
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── uv.lock
```

---

## API

Base URL: `http://localhost:8000`

| Method | Path | Auth | Description |
| --- | --- | --- | --- |
| `POST` | `/api/bookings` | public | Submit a consultation request |
| `GET` | `/api/bookings` | admin | List bookings (`?status=&limit=&offset=`) |
| `GET` | `/api/bookings/{id}` | admin | Fetch one booking |
| `PATCH` | `/api/bookings/{id}` | admin | Update status |
| `GET` | `/api/health` | public | Health check |
| `GET` | `/api/docs` | public | Swagger UI |
| `GET` | `/api/redoc` | public | ReDoc |

Admin routes require the header `x-admin-token: <ADMIN_TOKEN>`.

### Example

```bash
curl -X POST http://localhost:8000/api/bookings \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Priya Sharma",
    "phone": "+91-9123456789",
    "email": "priya@example.com",
    "preferred_date": "2026-12-18",
    "consult_type": "gst-notice",
    "message": "Need help with a GST notice for FY 2024-25."
  }'
```

Valid `consult_type` values: `it-notice`, `gst-notice`, `compliance`,
`planning`, `nri`, `business`.

Valid `status` values: `new`, `contacted`, `scheduled`, `completed`, `cancelled`.

---

## Configuration

All settings come from environment variables or `.env` (see `.env.example`).

| Variable | Default | Purpose |
| --- | --- | --- |
| `ENVIRONMENT` | `development` | `development` / `staging` / `production` |
| `DEBUG` | `false` | Verbose logging |
| `PUBLIC_URL` | `http://localhost:8000` | Used in email links |
| `DATABASE_URL` | `sqlite:///./data/bookings.db` | SQLAlchemy URL |
| `ADMIN_TOKEN` | *(empty)* | Admin API access. Empty = disabled |
| `CORS_ORIGINS` | `http://localhost:8000` | Comma-separated allowed origins |
| `RATE_LIMIT_MAX` | `5` | Submissions per IP per window |
| `RATE_LIMIT_WINDOW_SECONDS` | `600` | Rate-limit window |
| `SMTP_HOST` | *(empty)* | SMTP server |
| `SMTP_PORT` | `587` | 587 (STARTTLS) or 465 (TLS) |
| `SMTP_SECURE` | `false` | `true` for port 465 |
| `SMTP_USER` | | SMTP login |
| `SMTP_PASSWORD` | | SMTP password / app password |
| `MAIL_FROM` | | From address |
| `OWNER_EMAIL` | | Where booking alerts go |
| `REPLY_TO` | `hello@fintaxinsights.in` | Reply-To for client emails |

Generate a strong admin token:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

---

## Email notifications

Each successful booking sends two messages:

1. **To you (`OWNER_EMAIL`)** — full details, `Reply-To` set to the client so
   hitting Reply goes straight to them.
2. **To the client** — acknowledgement with reference number, consultation type
   and preferred date. Skipped if no email was supplied.

Email is optional. Without `SMTP_HOST` and `OWNER_EMAIL`, bookings still save
normally and notifications are skipped.

The row is committed **before** sending, and email failures never raise — so a
broken SMTP server can never lose a booking.

### Testing emails locally

```bash
# Terminal 1 — local SMTP sink that prints mail to stdout
uv run python scripts/dev_smtp.py 2525

# Terminal 2 — point the app at it
SMTP_HOST=127.0.0.1 SMTP_PORT=2525 OWNER_EMAIL=you@example.com \
  uv run uvicorn app.main:app --port 8000
```

### Gmail setup

1. Enable 2-Step Verification on the Google account.
2. Google Account → Security → **App passwords** → create one.
3. In `.env`:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your.address@gmail.com
SMTP_PASSWORD=abcdefghijklmnop
MAIL_FROM="FinTax Insights by CA Vivek" <your.address@gmail.com>
OWNER_EMAIL=your.address@gmail.com
```

A normal Gmail password will **not** work — it must be an App password.

On startup the server logs whether SMTP verified successfully.

---

## Docker

```bash
docker compose up --build
```

The container runs `alembic upgrade head` then starts uvicorn, and persists the
database in a named volume. For Postgres, set `DATABASE_URL` in `.env` and add a
`db` service to `docker-compose.yml`.

---

# Deployment guide

This walks through everything from buying a domain to running the app in
production. Total cost at the low end: **₹0–800/year for the domain** and
**₹0–500/month for hosting** if you use the free tiers below.

## 1. Buy a domain name

**Recommended registrars** (all support `.in` domains, which suit an Indian CA
practice):

| Registrar | Notes | Typical `.in` price |
| --- | --- | --- |
| **Cloudflare Registrar** | At-cost pricing, no upsells, free WHOIS privacy. Domains must be registered elsewhere first, then transferred. | ~₹700/yr |
| **Namecheap** | Easy, good support, free WHOIS privacy | ~₹800/yr |
| **GoDaddy India** | Local support and INR billing, but aggressive upsells | ~₹500 first year, higher renewal |
| **BigRock / Hostinger India** | Indian companies, INR billing, GST invoices | ~₹500–900/yr |

**Steps:**

1. Pick a name — for a CA practice, prefer `.in` or `.com`.
   Suggestions: `cavivek.in`, `fintaxinsights.in`, `fintaxinsights.com`.
2. Search availability on the registrar, add to cart.
3. **Decline every upsell** — no website builder, no "premium DNS", no SSL
   certificate (you get free SSL from your host). You only need the domain.
4. Register for 1 year initially, with **WHOIS privacy enabled** (free at
   Cloudflare/Namecheap). This keeps your home address out of public records.
5. Verify your email — ICANN requires it within 15 days or the domain suspends.

**Cost note:** `.in` domains need no extra paperwork for Indian residents.
Renewal is usually higher than the first-year promo price — check the renewal
rate before buying.

## 2. Choose hosting

The app is a small FastAPI container with a Postgres (or SQLite) database.
Realistic options:

| Option | Cost | Effort | Good for |
| --- | --- | --- | --- |
| **Railway** | ~$5/mo, $5 free credit | ⭐ Easiest | Recommended starting point |
| **Render** | Free tier sleeps after 15 min | ⭐ Easiest | Free demo, not production |
| **Fly.io** | ~$3–5/mo | ⭐⭐ | Global, needs CLI comfort |
| **DigitalOcean Droplet** | $6/mo | ⭐⭐⭐ | Full control, you manage the OS |
| **Hetzner** | ~€4/mo | ⭐⭐⭐ | Cheapest VPS, EU/US regions |
| **AWS / GCP** | Variable, easy to overspend | ⭐⭐⭐⭐ | Overkill here |

**Recommendation:** start on **Railway** or **Render**. Both deploy straight from
GitHub, give you free HTTPS and a managed Postgres, and require almost no
server administration. Move to a VPS later if costs grow.

> ⚠️ India-specific: if you need data residency in India (client data staying
> in-country), look at AWS Mumbai (`ap-south-1`), DigitalOcean Bangalore
> (`blr1`), or an Indian host. For a CA practice handling client PII, this is
> worth considering — check ICAI guidance on data storage too.

## 3. Set up the production database

**Option A — managed Postgres (recommended)**

1. In Railway/Render, add a **Postgres** add-on. It provisions the database and
   gives you a connection string.
2. Copy the URL and add the driver prefix. Providers often give
   `postgresql://…` — change it to `postgresql+psycopg://…`:

```env
DATABASE_URL=postgresql+psycopg://user:password@host:5432/dbname?sslmode=require
```

3. Run migrations against it:

```bash
DATABASE_URL="postgresql+psycopg://..." uv run alembic upgrade head
```

**Option B — SQLite on a persistent disk**

Fine for low traffic (a few bookings a day). Requirements:

- The disk must be **persistent** (Railway volumes, Render disks, or a VPS).
  Ephemeral filesystems wipe the DB on every deploy.
- Set `DATABASE_URL=sqlite:////data/bookings.db` (note **four** slashes for an
  absolute path).
- **Back it up.** There is no managed backup for a SQLite file:

```bash
# nightly cron on the host
sqlite3 /data/bookings.db ".backup '/backups/bookings-$(date +%F).db'"
```

**Free Postgres options:** Neon (0.5 GB), Supabase (500 MB), Railway trial.
A CA practice will not approach those limits for years — a booking row is a few
hundred bytes.

## 4. Deploy the app

### Railway (recommended)

1. Push your code to GitHub (see section 6).
2. Go to [railway.app](https://railway.app) → **New Project** → **Deploy from
   GitHub repo**. Authorise GitHub and pick the repo.
3. Railway detects the `Dockerfile` automatically and builds it.
4. Add a **Postgres** database from the same project canvas.
5. In your service → **Variables**, add everything from your `.env`:

```
ENVIRONMENT=production
PUBLIC_URL=https://cavivek.in
DATABASE_URL=${{Postgres.DATABASE_URL}}     # Railway injects this
ADMIN_TOKEN=<generated token>
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=you@gmail.com
SMTP_PASSWORD=<app password>
MAIL_FROM="FinTax Insights by CA Vivek" <you@gmail.com>
OWNER_EMAIL=you@gmail.com
CORS_ORIGINS=https://cavivek.in
```

> Railway's `${{Postgres.DATABASE_URL}}` starts with `postgresql://`. Append the
> driver prefix manually: `postgresql+psycopg://…`.

6. Deploy. The Dockerfile runs `alembic upgrade head` on boot, so the schema is
   created automatically.
7. In **Settings → Networking**, click **Generate Domain** to get a
   `*.up.railway.app` URL, then add your custom domain (next step).

### Render

1. **New → Web Service** → connect the GitHub repo.
2. Environment: **Docker**. Render finds the Dockerfile.
3. Add a **Postgres** instance, copy its **Internal Database URL** into
   `DATABASE_URL` (with the `+psycopg` prefix).
4. Add the same environment variables as above.
5. Render gives you `https://<name>.onrender.com` and free managed HTTPS.

### VPS (DigitalOcean / Hetzner) with Docker

```bash
# On the server (Ubuntu 24.04)
sudo apt update && sudo apt install -y docker.io docker-compose-v2 git
git clone https://github.com/<you>/ca-portfolio.git
cd ca-portfolio
cp .env.example .env && nano .env        # fill in real values
sudo docker compose up -d --build
```

Then put **Caddy** in front for automatic HTTPS:

```bash
sudo apt install -y caddy
```

`/etc/caddy/Caddyfile`:

```
cavivek.in {
    reverse_proxy localhost:8000
}
```

```bash
sudo systemctl reload caddy
```

Caddy fetches and renews a Let's Encrypt certificate automatically — no manual
certbot needed.

## 5. Point the domain at your host

At your registrar's DNS settings:

| Type | Name | Value | TTL |
| --- | --- | --- | --- |
| `A` | `@` | your server's IPv4 | 300 |
| `CNAME` | `www` | `cavivek.in` | 300 |

For Railway/Render/Fly, use the target they show you instead — usually a
`CNAME` to something like `your-app.up.railway.app`. Railway/Render also give
you a `TXT`/`CNAME` record to verify ownership; add it exactly as shown.

**Then:**

1. Wait for DNS to propagate (5 minutes to 48 hours; usually under an hour).
   Check with `dig cavivek.in +short`.
2. In your host's dashboard, add the custom domain and wait for the SSL
   certificate to be issued (automatic on Railway/Render/Caddy).
3. Verify HTTPS works: `curl -I https://cavivek.in`.
4. Set `PUBLIC_URL=https://cavivek.in` in your environment variables and redeploy.

> **www vs apex:** pick one canonical hostname and redirect the other. Most
> hosts handle this automatically; on a VPS add a second Caddy block:
> ```
> www.cavivek.in {
>     redir https://cavivek.in{uri} permanent
> }
> ```

## 6. Version control with GitHub

You already use Git. Recommended workflow:

```bash
git add .
git commit -m "Migrate backend to FastAPI"
git push origin main
```

**Branch protection** (Settings → Branches → Add rule for `main`):

- Require a pull request before merging
- Require status checks to pass — select the **CI / test** check
- Require branches to be up to date

The included `.github/workflows/ci.yml` runs lint + tests on every push and PR,
and builds the Docker image on `main`.

**Never commit secrets.** `.env` is gitignored; `.env.example` is the template.
If you ever commit a token by accident, rotate it immediately — it stays in Git
history forever.

**Before your first push**, confirm nothing sensitive is staged:

```bash
git status
git diff --cached | grep -iE 'password|token|secret' || echo "clean"
```

## 7. Post-deployment checklist

- [ ] `https://yourdomain.in` loads the site
- [ ] `https://yourdomain.in/api/health` returns `{"ok": true}`
- [ ] Submitting the form creates a booking and you receive the email
- [ ] The client receives their acknowledgement email
- [ ] `https://yourdomain.in/admin.html` lists bookings with your admin token
- [ ] Admin endpoints return 401 without the token
- [ ] `ADMIN_TOKEN` is long and random (32+ chars), not `devtoken`
- [ ] `ENVIRONMENT=production` and `DEBUG=false`
- [ ] Database backups are scheduled and **tested** (restore one)
- [ ] `http://` redirects to `https://`
- [ ] Custom 404 / error pages behave

## 8. Operations

**Logs**

- Railway/Render: built-in log viewer
- VPS: `sudo docker compose logs -f api`

**Backups** — for Postgres, use the provider's automated backups (Neon keeps
point-in-time restore for 7 days on free tier). For SQLite, run the `.backup`
command above on a cron.

**Monitoring** — [UptimeRobot](https://uptimerobot.com) (free) can ping
`/api/health` every 5 minutes and email you when the site goes down.

**Updating the app**

```bash
git push origin main        # Railway/Render auto-deploy
# or on a VPS:
git pull && sudo docker compose up -d --build
```

**Schema changes**

```bash
uv run alembic revision --autogenerate -m "add column x"
uv run alembic upgrade head        # locally
git add alembic/ && git commit -m "migration: add column x" && git push
```

The Docker container applies pending migrations on every boot, so deploying is
enough — but review the generated migration before pushing it.

## 9. Legal / compliance notes (India)

- **Privacy policy** — you collect names, phone numbers and emails. India's
  DPDP Act 2023 requires a privacy notice stating what you collect, why, how
  long you keep it, and how to request deletion. Add a `/privacy` page.
- **Data retention** — don't keep client data forever. Decide a retention
  period (e.g. 3 years) and implement deletion.
- **ICAI advertising rules** — CA firms have restrictions on solicitation,
  testimonials and comparative claims. The site's existing disclaimer is a good
  start; check current ICAI guidelines before adding client testimonials or
  ratings.
- **Email consent** — the acknowledgement email is transactional (a reply to
  their own request), which is fine. Don't add marketing emails without opt-in.

---

## Troubleshooting

| Problem | Cause | Fix |
| --- | --- | --- |
| `ModuleNotFoundError: app` | Running from wrong directory | Run from the repo root |
| `alembic: command not found` | Not using `uv run` | `uv run alembic upgrade head` |
| Form returns 422 | Payload field mismatch | Check `preferred_date` / `consult_type` are snake_case |
| Emails not arriving | SMTP misconfigured | Check startup log; Gmail needs an App Password |
| Emails land in spam | No SPF/DKIM | Use a real provider (Brevo/Postmark) and add DNS records |
| `429 Too Many Requests` | Rate limit hit | Wait, or raise `RATE_LIMIT_MAX` |
| 401 on admin page | Wrong/blank token | Must match `ADMIN_TOKEN` exactly |
| Bookings vanish after deploy | SQLite on ephemeral disk | Use a persistent volume or Postgres |
