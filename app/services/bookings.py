"""Database operations for bookings."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.constants import BookingStatus
from app.models.booking import Booking
from app.schemas.booking import BookingCreate


def create_booking(db: Session, payload: BookingCreate, *, ip: str | None, user_agent: str | None) -> Booking:
    booking = Booking(
        name=payload.name,
        phone=payload.phone,
        email=str(payload.email) if payload.email else None,
        country=payload.country,
        city=payload.city,
        preferred_date=payload.preferred_date,
        consult_type=payload.consult_type,
        message=payload.message,
        source=payload.source or "website",
        ip=ip,
        user_agent=(user_agent or "")[:300] or None,
        status=BookingStatus.NEW,
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_booking(db: Session, booking_id: int) -> Booking | None:
    return db.get(Booking, booking_id)


def list_bookings(
    db: Session,
    *,
    status: BookingStatus | None = None,
    limit: int = 50,
    offset: int = 0,
) -> tuple[list[Booking], int]:
    filters = [Booking.status == status] if status else []

    total = db.scalar(select(func.count(Booking.id)).where(*filters)) or 0
    rows = db.scalars(
        select(Booking)
        .where(*filters)
        .order_by(Booking.created_at.desc(), Booking.id.desc())
        .limit(limit)
        .offset(offset)
    ).all()
    return list(rows), total


def update_booking_status(db: Session, booking: Booking, status: BookingStatus) -> Booking:
    booking.status = status
    db.commit()
    db.refresh(booking)
    return booking
