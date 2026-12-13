"""Pydantic schemas: request/response contracts for the API."""

from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field, field_validator

from app.core.constants import CONSULT_TYPES, BookingStatus, booking_reference

ConsultTypeId = Literal[
    "it-notice",
    "gst-notice",
    "itr-filing",
    "gst-tds-returns",
    "planning",
    "nri",
    "business",
    "property",
    "investment",
    "others",
]

# Digits, spaces, +, -, parentheses, dots; 7–20 characters.
PhoneStr = Annotated[
    str,
    Field(min_length=7, max_length=20, pattern=r"^[+()\d\s.\-]+$"),
]


class BookingCreate(BaseModel):
    """Payload accepted from the public consultation form."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

    name: Annotated[str, Field(min_length=2, max_length=120)]
    phone: PhoneStr
    email: EmailStr | None = None
    country: Annotated[str, Field(min_length=2, max_length=80)] | None = None
    city: Annotated[str, Field(min_length=1, max_length=80)] | None = None
    preferred_date: date | None = None
    consult_type: ConsultTypeId
    message: Annotated[str, Field(min_length=10, max_length=4000)]
    source: Annotated[str, Field(max_length=60)] | None = None

    @field_validator("email", mode="before")
    @classmethod
    def _blank_email_is_none(cls, value: object) -> object:
        """Treat empty strings from the HTML form as 'no email'."""
        if isinstance(value, str) and not value.strip():
            return None
        return value

    @field_validator("preferred_date", mode="before")
    @classmethod
    def _blank_date_is_none(cls, value: object) -> object:
        if isinstance(value, str) and not value.strip():
            return None
        return value

    @field_validator("source", "country", "city", mode="before")
    @classmethod
    def _blank_is_none(cls, value: object) -> object:
        if isinstance(value, str) and not value.strip():
            return None
        return value


class BookingRead(BaseModel):
    """Full booking representation for admin endpoints."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    phone: str
    email: str | None
    country: str | None
    city: str | None
    preferred_date: date | None
    consult_type: str
    message: str
    status: BookingStatus
    source: str | None
    created_at: datetime
    updated_at: datetime

    @computed_field  # type: ignore[prop-decorator]
    @property
    def reference(self) -> int:
        """Client-facing reference number (starts at 1000)."""
        return booking_reference(self.id)


class EmailDeliveryStatus(BaseModel):
    enabled: bool
    owner: Literal["sent", "failed", "skipped"] = "skipped"
    customer: Literal["sent", "failed", "skipped"] = "skipped"


class BookingCreated(BaseModel):
    """Response returned to the public form after a successful submission."""

    ok: bool = True
    id: int
    reference: int
    message: str = "Your consultation request has been received."
    email: EmailDeliveryStatus


class BookingList(BaseModel):
    total: int
    limit: int
    offset: int
    bookings: list[BookingRead]


class BookingStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: BookingStatus


class HealthResponse(BaseModel):
    ok: bool = True
    environment: str
    email_enabled: bool
    database_backend: str = "unknown"
    consult_types: list[str] = Field(default_factory=lambda: list(CONSULT_TYPES))
