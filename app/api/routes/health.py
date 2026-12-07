"""Health and meta endpoints."""

from fastapi import APIRouter

from app.core.config import settings
from app.core.constants import CONSULT_TYPES
from app.schemas.booking import HealthResponse

router = APIRouter(tags=["meta"])


@router.get("/api/health", response_model=HealthResponse, summary="Health check")
def health() -> HealthResponse:
    return HealthResponse(
        ok=True,
        environment=settings.environment,
        email_enabled=settings.email_enabled,
        database_backend=settings.database_backend,
        consult_types=list(CONSULT_TYPES),
    )
