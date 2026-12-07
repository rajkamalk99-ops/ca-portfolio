"""Tests for email transport selection and Resend payload construction."""

import json

import httpx
import pytest

from app.core.config import Settings, get_settings
from app.models.booking import Booking
from app.services import email as email_service


@pytest.fixture()
def booking() -> Booking:
    b = Booking(
        name="Priya Sharma",
        phone="+91-9123456789",
        email="priya@example.com",
        consult_type="gst-notice",
        message="Need help with a GST notice for FY 2024-25.",
        source="website",
    )
    b.id = 7
    return b


def test_transport_prefers_resend(monkeypatch):
    monkeypatch.setenv("RESEND_API_KEY", "re_test")
    monkeypatch.setenv("SMTP_HOST", "smtp.gmail.com")
    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    get_settings.cache_clear()
    assert Settings().email_transport == "resend"
    get_settings.cache_clear()


def test_transport_falls_back_to_smtp(monkeypatch):
    monkeypatch.setenv("RESEND_API_KEY", "")
    monkeypatch.setenv("SMTP_HOST", "smtp.gmail.com")
    monkeypatch.setenv("OWNER_EMAIL", "owner@example.com")
    get_settings.cache_clear()
    assert Settings().email_transport == "smtp"
    get_settings.cache_clear()


def test_transport_none_without_owner(monkeypatch):
    monkeypatch.setenv("RESEND_API_KEY", "re_test")
    monkeypatch.setenv("OWNER_EMAIL", "")
    get_settings.cache_clear()
    assert Settings().email_transport == "none"
    assert Settings().email_enabled is False
    get_settings.cache_clear()


def test_split_message_extracts_both_bodies(booking):
    msg = email_service._owner_message(booking)
    text_body, html_body = email_service._split_message(msg)

    assert "New consultation request (#7)" in text_body
    assert "Priya Sharma" in text_body
    assert "<html>" in html_body
    assert "New consultation request" in html_body


def test_resend_payload_shape(monkeypatch, booking):
    """The Resend call must carry from/to/subject/text/html/reply_to."""
    monkeypatch.setattr(email_service.settings, "resend_api_key", "re_test", raising=False)
    monkeypatch.setattr(
        email_service.settings, "resend_from", "FinTax <hello@fintaxinsights.in>", raising=False
    )
    monkeypatch.setattr(email_service.settings, "owner_email", "owner@example.com", raising=False)

    captured = {}

    class FakeResponse:
        status_code = 200
        text = ""

    def fake_post(url, headers=None, json=None, timeout=None):
        captured["url"] = url
        captured["headers"] = headers
        captured["payload"] = json
        return FakeResponse()

    monkeypatch.setattr(httpx, "post", fake_post)

    status, error = email_service._send_via_resend(email_service._owner_message(booking))

    assert status == "sent"
    assert error is None
    assert captured["url"] == "https://api.resend.com/emails"
    assert captured["headers"]["Authorization"] == "Bearer re_test"

    payload = captured["payload"]
    assert payload["from"] == "FinTax <hello@fintaxinsights.in>"
    assert payload["to"] == ["owner@example.com"]
    assert "New consultation request #7" in payload["subject"]
    assert "Priya Sharma" in payload["text"]
    assert "<html>" in payload["html"]
    # Owner email replies straight to the client.
    assert payload["reply_to"] == "priya@example.com"


def test_resend_error_is_reported(monkeypatch, booking):
    monkeypatch.setattr(email_service.settings, "resend_api_key", "re_bad", raising=False)
    monkeypatch.setattr(email_service.settings, "owner_email", "owner@example.com", raising=False)

    class FakeResponse:
        status_code = 422
        text = '{"message":"Invalid from address"}'

    monkeypatch.setattr(httpx, "post", lambda *a, **k: FakeResponse())

    status, error = email_service._send_via_resend(email_service._owner_message(booking))

    assert status == "failed"
    assert "422" in error


def test_resend_network_error_is_reported(monkeypatch, booking):
    monkeypatch.setattr(email_service.settings, "resend_api_key", "re_test", raising=False)
    monkeypatch.setattr(email_service.settings, "owner_email", "owner@example.com", raising=False)

    def boom(*_args, **_kwargs):
        raise httpx.ConnectTimeout("timed out")

    monkeypatch.setattr(httpx, "post", boom)

    status, error = email_service._send_via_resend(email_service._owner_message(booking))

    assert status == "failed"
    assert "timed out" in error


def test_send_booking_emails_never_raises(monkeypatch, booking):
    """A booking must survive any email failure."""
    monkeypatch.setattr(email_service.settings, "resend_api_key", "re_test", raising=False)
    monkeypatch.setattr(email_service.settings, "owner_email", "owner@example.com", raising=False)

    def boom(*_args, **_kwargs):
        raise RuntimeError("provider exploded")

    monkeypatch.setattr(httpx, "post", boom)

    result = email_service.send_booking_emails(booking)

    assert result.enabled is True
    assert result.owner == "failed"
    assert result.customer == "failed"


def test_payload_is_json_serialisable(monkeypatch, booking):
    """Resend requires JSON; ensure nothing exotic leaks into the payload."""
    msg = email_service._owner_message(booking)
    text_body, html_body = email_service._split_message(msg)
    json.dumps({"text": text_body, "html": html_body})
