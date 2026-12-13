"""Booking endpoints: public submission + admin management."""

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy.orm import Session

from app.core.constants import BookingStatus, booking_reference
from app.core.security import client_ip, rate_limiter, require_admin
from app.db.session import get_db
from app.models.booking import Booking
from app.schemas.booking import (
    BookingCreate,
    BookingCreated,
    BookingList,
    BookingRead,
    BookingStatusUpdate,
)
from app.services import bookings as booking_service
from app.services.email import send_booking_emails

router = APIRouter(prefix="/api/bookings", tags=["bookings"])


@router.post(
    "",
    response_model=BookingCreated,
    status_code=status.HTTP_201_CREATED,
    summary="Submit a consultation request",
)
def create_booking(
    payload: BookingCreate,
    request: Request,
    db: Session = Depends(get_db),
) -> BookingCreated:
    rate_limiter.check(client_ip(request))

    booking = booking_service.create_booking(
        db,
        payload,
        ip=client_ip(request),
        user_agent=request.headers.get("user-agent"),
    )

    # Row is committed above. Email never raises, so a broken SMTP server
    # cannot lose the booking or fail this request.
    delivery = send_booking_emails(booking)

    return BookingCreated(
        id=booking.id,
        reference=booking_reference(booking.id),
        email=delivery,
    )


@router.get(
    "",
    response_model=BookingList,
    dependencies=[Depends(require_admin)],
    summary="List bookings (admin)",
)
def list_bookings(
    db: Session = Depends(get_db),
    booking_status: BookingStatus | None = Query(default=None, alias="status"),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
) -> BookingList:
    rows, total = booking_service.list_bookings(
        db, status=booking_status, limit=limit, offset=offset
    )
    return BookingList(total=total, limit=limit, offset=offset, bookings=rows)


@router.get(
    "/{booking_id}",
    response_model=BookingRead,
    dependencies=[Depends(require_admin)],
    summary="Fetch one booking (admin)",
)
def get_booking(booking_id: int, db: Session = Depends(get_db)) -> Booking:
    booking = booking_service.get_booking(db, booking_id)
    if booking is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found.")
    return booking


@router.patch(
    "/{booking_id}",
    response_model=BookingRead,
    dependencies=[Depends(require_admin)],
    summary="Update booking status (admin)",
)
def update_booking(
    booking_id: int,
    payload: BookingStatusUpdate,
    db: Session = Depends(get_db),
) -> Booking:
    booking = booking_service.get_booking(db, booking_id)
    if booking is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Booking not found.")
    return booking_service.update_booking_status(db, booking, payload.status)
