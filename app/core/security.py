"""Admin authentication and request rate limiting."""

from __future__ import annotations

import hmac
import time
from collections import defaultdict, deque
from threading import Lock

from fastapi import Header, HTTPException, Request, status

from app.core.config import settings


async def require_admin(x_admin_token: str | None = Header(default=None)) -> None:
    """Dependency guarding admin routes via the `x-admin-token` header."""
    if not settings.admin_token:
        # Feature disabled entirely — hide the endpoints.
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found.")

    if not x_admin_token or not hmac.compare_digest(x_admin_token, settings.admin_token):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorized.",
            headers={"WWW-Authenticate": "x-admin-token"},
        )


class RateLimiter:
    """Simple in-process sliding-window limiter.

    Good enough for a single-instance deployment. With multiple workers or
    replicas, move this to Redis (see the deployment guide in README).
    """

    def __init__(self, max_requests: int, window_seconds: int) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def check(self, key: str) -> None:
        now = time.monotonic()
        cutoff = now - self.window_seconds

        with self._lock:
            bucket = self._hits[key]
            while bucket and bucket[0] < cutoff:
                bucket.popleft()

            if len(bucket) >= self.max_requests:
                retry_after = int(bucket[0] + self.window_seconds - now) + 1
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Too many requests. Please try again later.",
                    headers={"Retry-After": str(retry_after)},
                )

            bucket.append(now)

    def reset(self) -> None:
        with self._lock:
            self._hits.clear()


def client_ip(request: Request) -> str:
    """Best-effort client IP, honouring common proxy headers."""
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


rate_limiter = RateLimiter(settings.rate_limit_max, settings.rate_limit_window_seconds)
