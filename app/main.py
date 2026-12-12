"""FastAPI application factory."""

import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import bookings, health
from app.core.config import settings
from app.services.email import verify_email_transport

STATIC_DIR = Path(__file__).resolve().parent / "static"
# Compiled React bundle (see ui/vite.config.js). Absent until `npm run build`.
ASSETS_DIR = STATIC_DIR / "assets"

logging.basicConfig(
    level=logging.DEBUG if settings.debug else logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    logger.info("Starting %s (environment=%s)", settings.app_name, settings.environment)

    if settings.email_enabled:
        transport = settings.email_transport
        ok, reason = verify_email_transport()
        if ok:
            logger.info(
                "%s connection verified — booking notifications are active.", transport.upper()
            )
        else:
            logger.warning(
                "%s configured but verification failed: %s", transport.upper(), reason
            )
    else:
        logger.info(
            "Email notifications disabled (set OWNER_EMAIL plus SMTP or RESEND_API_KEY)."
        )

    if not settings.admin_token:
        logger.info("Admin endpoints disabled (set ADMIN_TOKEN to enable).")

    yield
    logger.info("Shutting down.")


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.app_name,
        version="1.0.0",
        description="Consultation booking API for FinTax Insights by CA Vivek.",
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
        lifespan=lifespan,
    )

    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_origins,
            allow_credentials=False,
            allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
            allow_headers=["Content-Type", "x-admin-token"],
        )

    app.include_router(health.router)
    app.include_router(bookings.router)

    # --- static site -----------------------------------------------------
    # Hashed JS/CSS emitted by Vite. check_dir=False keeps the app bootable
    # before the UI has been built.
    app.mount("/assets", StaticFiles(directory=ASSETS_DIR, check_dir=False), name="assets")

    @app.get("/", include_in_schema=False)
    def index() -> FileResponse:
        return FileResponse(STATIC_DIR / "index.html")

    @app.get("/admin.html", include_in_schema=False)
    def admin() -> FileResponse:
        return FileResponse(STATIC_DIR / "admin.html")

    @app.exception_handler(404)
    async def not_found(request: Request, _exc):
        path = request.url.path
        if path.startswith("/api/"):
            return JSONResponse({"detail": "Not found."}, status_code=404)
        # Never mask a missing bundle file with the SPA shell.
        if path.startswith("/assets/"):
            return JSONResponse({"detail": "Not found."}, status_code=404)
        # Client-side routed SPA: serve the shell for any unknown page.
        return FileResponse(STATIC_DIR / "index.html")

    return app


app = create_app()
