"""Tests for the branded HTML email shell (logo + social icons)."""

from datetime import date

import pytest

from app.core.constants import BRAND_SOCIALS
from app.models.booking import Booking
from app.services.email import (
    LOGO_CID,
    _customer_message,
    _owner_message,
    _social_cid,
    _split_message,
)


@pytest.fixture()
def booking() -> Booking:
    return Booking(
        id=42,
        name="Priya Sharma",
        phone="+91-9123456789",
        email="priya@example.com",
        country="India",
        city="Hyderabad",
        preferred_date=date(2026, 12, 18),
        consult_type="gst-notice",
        message="Need help with a GST notice.",
        created_at="2026-12-13 10:00:00",
    )


@pytest.mark.parametrize("builder", [_owner_message, _customer_message])
def test_html_references_logo_and_every_social_icon(builder, booking: Booking):
    _, html, _ = _split_message(builder(booking))

    assert f"cid:{LOGO_CID}" in html
    for social in BRAND_SOCIALS:
        assert f"cid:{_social_cid(social['name'])}" in html
        assert social["href"] in html


@pytest.mark.parametrize("builder", [_owner_message, _customer_message])
def test_inline_images_are_attached_with_content_ids(builder, booking: Booking):
    _, _, attachments = _split_message(builder(booking))

    content_ids = {item.get("content_id") for item in attachments}
    assert LOGO_CID in content_ids
    assert {_social_cid(social["name"]) for social in BRAND_SOCIALS} <= content_ids


@pytest.mark.parametrize("builder", [_owner_message, _customer_message])
def test_reference_number_starts_at_1000(builder, booking: Booking):
    message = builder(booking)

    assert "#1641" in message["Subject"]
    text, html, _ = _split_message(message)
    assert "#1041" in text
    assert "#1041" in html


def test_calendar_invite_is_still_a_plain_attachment(booking: Booking):
    _, _, attachments = _split_message(_customer_message(booking))

    ics = [item for item in attachments if item["filename"] == "consultation.ics"]
    assert len(ics) == 1
    assert "content_id" not in ics[0]
