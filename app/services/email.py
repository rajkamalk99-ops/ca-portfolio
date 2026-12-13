"""SMTP / Resend email notifications for new bookings."""

from __future__ import annotations

import base64
import logging
import smtplib
import socket
from datetime import UTC, date, datetime, timedelta
from email.message import EmailMessage
from email.utils import formataddr, formatdate, make_msgid
from pathlib import Path

import httpx

from app.core.config import settings
from app.core.constants import (
    BRAND_EMAIL,
    BRAND_HOURS,
    BRAND_NAME,
    BRAND_PHONE,
    BRAND_SOCIALS,
    booking_reference,
    consult_label,
)
from app.models.booking import Booking
from app.schemas.booking import EmailDeliveryStatus

logger = logging.getLogger(__name__)

# Images are embedded as CID parts so they render without loading remote
# resources (many clients block those by default). They live outside
# app/static because Vite empties that directory on every build.
EMAIL_ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets" / "email"
LOGO_CID = "brand-logo@fintaxinsights.in"


def _social_cid(name: str) -> str:
    return f"social-{name.lower()}@fintaxinsights.in"


def _inline_images() -> list[tuple[str, str, bytes]]:
    """(content-id, filename, bytes) for the logo and social icons."""
    assets = [(LOGO_CID, "logo.png")]
    assets += [(_social_cid(social["name"]), social["icon"]) for social in BRAND_SOCIALS]

    images: list[tuple[str, str, bytes]] = []
    for cid, filename in assets:
        path = EMAIL_ASSETS_DIR / filename
        try:
            images.append((cid, filename, path.read_bytes()))
        except OSError:
            logger.warning("Email asset missing, skipping: %s", path)
    return images


def _attach_inline_images(msg: EmailMessage) -> None:
    for cid, filename, data in _inline_images():
        msg.add_related(
            data,
            maintype="image",
            subtype="png",
            cid=f"<{cid}>",
            filename=filename,
            disposition="inline",
        )


def _with_inline_images(msg: EmailMessage, *, text: str, html: str) -> EmailMessage:
    """Attach a text/HTML alternative plus the inline brand images.

    ``add_related`` cannot convert an existing multipart/alternative, so the
    body is built separately and attached to a multipart/related container.
    """
    body = EmailMessage()
    body.set_content(text)
    body.add_alternative(html, subtype="html")

    msg.make_related()
    msg.attach(body)
    _attach_inline_images(msg)
    return msg


# --------------------------------------------------------------------------
# formatting helpers
# --------------------------------------------------------------------------

def _escape(value: object) -> str:
    """Minimal HTML escaping for values interpolated into the email body."""
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#39;")
    )


def _location(booking: Booking) -> str:
    """Address and country as one line, skipping whichever is missing."""
    parts = [part for part in (booking.city, booking.country) if part]
    return ", ".join(parts) if parts else "—"


def _format_date(value: date | None) -> str:
    if value is None:
        return "— (no preference given)"
    return value.strftime("%a, %d %b %Y")


def _row(label: str, value: str | None, *, multiline: bool = False) -> str:
    if not value:
        return ""
    content = f'<div style="white-space:pre-wrap;">{_escape(value)}</div>' if multiline else _escape(value)
    return (
        '<tr>'
        f'<td style="padding:9px 0;border-bottom:1px solid #eef2f8;width:150px;'
        f'vertical-align:top;font-size:12px;font-weight:700;letter-spacing:.04em;'
        f'text-transform:uppercase;color:#5b6b7c;">{_escape(label)}</td>'
        f'<td style="padding:9px 0;border-bottom:1px solid #eef2f8;vertical-align:top;">{content}</td>'
        '</tr>'
    )


def _social_links() -> str:
    """Footer row of social icons, matching the site's bottom bar."""
    links = []
    for social in BRAND_SOCIALS:
        links.append(
            f'<a href="{_escape(social["href"])}" target="_blank" rel="noopener noreferrer" '
            f'style="display:inline-block;margin:0 5px;text-decoration:none;">'
            f'<img src="cid:{_social_cid(social["name"])}" width="28" height="28" '
            f'alt="{_escape(social["name"])}" '
            f'style="display:block;width:28px;height:28px;border:0;border-radius:50%;"/></a>'
        )
    return "".join(links)


def _shell(*, heading: str, intro: str, rows: str, footer_note: str = "") -> str:
    footer = (
        f'<p style="margin:20px 0 0;font-size:12.5px;line-height:1.6;color:#5b6b7c;">{footer_note}</p>'
        if footer_note
        else ""
    )
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/></head>
<body style="margin:0;padding:0;background:#f5f8fc;font-family:'Segoe UI',system-ui,-apple-system,Roboto,Arial,sans-serif;color:#1f2a37;">
  <div style="max-width:600px;margin:0 auto;padding:24px 16px;">
    <div style="background:#0b2447;border-radius:14px 14px 0 0;padding:22px 26px;">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
        <td style="padding:0 12px 0 0;vertical-align:middle;">
          <img src="cid:{LOGO_CID}" width="44" height="44" alt="{_escape(BRAND_NAME)}"
               style="display:block;width:44px;height:44px;border:0;border-radius:50%;"/>
        </td>
        <td style="vertical-align:middle;">
          <div style="font-family:Georgia,serif;font-size:19px;font-weight:700;color:#fff;">FinTax Insights</div>
          <div style="font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#e6c968;margin-top:2px;">by CA Vivek</div>
        </td>
      </tr></table>
    </div>
    <div style="background:#fff;border:1px solid #e3e9f2;border-top:none;border-radius:0 0 14px 14px;padding:26px;">
      <h1 style="margin:0 0 8px;font-family:Georgia,serif;font-size:21px;color:#0b2447;">{heading}</h1>
      <p style="margin:0 0 20px;font-size:14px;line-height:1.6;color:#5b6b7c;">{intro}</p>
      <table role="presentation" style="width:100%;border-collapse:collapse;font-size:14px;">
        {rows}
      </table>
      {footer}
    </div>
    <div style="padding:16px 4px;text-align:center;font-size:11.5px;line-height:1.6;color:#8b98a6;">
      {_social_links()}
      <div style="margin-top:10px;">
        {_escape(BRAND_NAME)} · {_escape(BRAND_PHONE)} · {_escape(BRAND_EMAIL)}<br/>
        {_escape(BRAND_HOURS)}
      </div>
    </div>
  </div>
</body></html>"""


# --------------------------------------------------------------------------
# message builders
# --------------------------------------------------------------------------

def _owner_message(booking: Booking) -> EmailMessage:
    label = consult_label(booking.consult_type)
    reference = booking_reference(booking.id)
    msg = EmailMessage()
    msg["Subject"] = f"New consultation request #{reference} — {label}"
    msg["To"] = settings.owner_email
    if booking.email:
        msg["Reply-To"] = booking.email
    _apply_from(msg)

    text = "\n".join(
        [
            f"New consultation request (#{reference})",
            "",
            f"Name:           {booking.name}",
            f"Phone:          {booking.phone}",
            f"Email:          {booking.email or '—'}",
            f"Address:        {_location(booking)}",
            f"Type:           {label}",
            f"Preferred date: {booking.preferred_date or '—'}",
            f"Received:       {booking.created_at}",
            "",
            "Message:",
            booking.message,
            "",
            f"Manage: {settings.public_url}/admin.html",
        ]
    )

    note = (
        "Reply to this email to respond directly to the client."
        if booking.email
        else "No email address was provided — call or WhatsApp instead."
    )
    html = _shell(
        heading="New consultation request",
        intro=f"Request <strong>#{reference}</strong> was submitted through the website.",
        rows="".join(
            [
                _row("Name", booking.name),
                _row("Phone", booking.phone),
                _row("Email", booking.email or "—"),
                _row("Address", _location(booking)),
                _row("Type", label),
                _row("Preferred date", _format_date(booking.preferred_date)),
                _row("Received", str(booking.created_at)),
                _row("Message", booking.message, multiline=True),
            ]
        ),
        footer_note=note,
    )
    return _with_inline_images(msg, text=text, html=html)


def _customer_message(booking: Booking) -> EmailMessage:
    label = consult_label(booking.consult_type)
    reference = booking_reference(booking.id)
    msg = EmailMessage()
    msg["Subject"] = f"We've received your consultation request (#{reference})"
    msg["To"] = booking.email or ""
    msg["Reply-To"] = settings.reply_to or BRAND_EMAIL
    _apply_from(msg)

    text = "\n".join(
        [
            f"Dear {booking.name},",
            "",
            "Thank you for reaching out. We have received your consultation request "
            "and CA Vivek or his Team will contact you shortly to proceed further.",
            "",
            f"Reference:      #{reference}",
            f"Consultation:   {label}",
            f"Preferred date: {booking.preferred_date or 'Not specified'}",
            "",
            "Your message:",
            booking.message,
            "",
            f"If you need to reach us sooner, call {BRAND_PHONE} or reply to this email.",
            "",
            BRAND_NAME,
            BRAND_HOURS,
        ]
    )

    html = _shell(
        heading="We've received your request",
        intro=(
            f"Dear {_escape(booking.name)}, thank you for reaching out. We have received "
            "your consultation request and CA Vivek or his Team will contact you shortly "
            "to proceed further."
        ),
        rows="".join(
            [
                _row("Reference", f"#{reference}"),
                _row("Consultation", label),
                _row("Preferred date", _format_date(booking.preferred_date)),
                _row("Your message", booking.message, multiline=True),
            ]
        ),
        footer_note=(
            f'Need to reach us sooner? Call <a href="tel:{_escape(BRAND_PHONE)}" '
            f'style="color:#133a6d;">{_escape(BRAND_PHONE)}</a> or simply reply to this email.'
        ),
    )
    _with_inline_images(msg, text=text, html=html)

    # Attach calendar invite (.ics) when a preferred date is given
    ical = _build_ical(booking)
    if ical:
        msg.add_attachment(
            ical.encode("utf-8"),
            filename="consultation.ics",
            maintype="text",
            subtype="calendar",
        )

    return msg


# --------------------------------------------------------------------------
# calendar invite (.ics)
# --------------------------------------------------------------------------

def _build_ical(booking: Booking) -> str | None:
    """Build an iCalendar (.ics) string for the consultation.

    Returns ``None`` when there is no preferred date to attach the invite to.
    """
    if not booking.preferred_date:
        return None

    label = consult_label(booking.consult_type)
    uid = make_msgid(domain="fintaxinsights.in").strip("<>")

    # Default slot: 10:00-11:00 IST (UTC+5:30)
    dtstart = datetime.combine(booking.preferred_date, datetime.min.time()) + timedelta(hours=10)
    dtend = dtstart + timedelta(hours=1)

    def _format_dt(dt: datetime) -> str:
        return dt.strftime("%Y%m%dT%H%M%S")

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//FinTaxInsights//Consultation//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:REQUEST",
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{_format_dt(datetime.now(UTC))}Z",
        f"DTSTART;TZID=Asia/Kolkata:{_format_dt(dtstart)}",
        f"DTEND;TZID=Asia/Kolkata:{_format_dt(dtend)}",
        f"SUMMARY:Consultation - {label}",
        f"DESCRIPTION:Consultation with {booking.name}\\n\\n{booking.message or ''}",
        f"ORGANIZER;CN={BRAND_NAME}:mailto:{settings.mail_from or BRAND_EMAIL}",
        f"ATTENDEE;CUTYPE=INDIVIDUAL;ROLE=REQ-PARTICIPANT;PARTSTAT=NEEDS-ACTION;RSVP=TRUE;CN={booking.name}:mailto:{booking.email or ''}",
        "SEQUENCE:0",
        "STATUS:CONFIRMED",
        "BEGIN:VALARM",
        "TRIGGER:-P1DT9H",
        "ACTION:DISPLAY",
        f"DESCRIPTION:Reminder - {label} with {BRAND_NAME}",
        "END:VALARM",
        "END:VEVENT",
        "END:VCALENDAR",
    ]
    return "\r\n".join(lines) + "\r\n"


def _apply_from(msg: EmailMessage) -> None:
    from_header = settings.mail_from or settings.smtp_user or BRAND_EMAIL
    # Allow either a bare address or "Name <address>".
    if "<" in from_header:
        msg["From"] = from_header
    else:
        msg["From"] = formataddr((BRAND_NAME, from_header))
    msg["Date"] = formatdate(localtime=False)
    msg["Message-ID"] = make_msgid(domain="fintaxinsights.in")


# --------------------------------------------------------------------------
# transport
# --------------------------------------------------------------------------

def _resolve_ipv4(host: str) -> str:
    """Resolve a hostname to its IPv4 address.

    Many container platforms (Railway, Render, Fly) have no IPv6 route. Python
    tries the first address returned by getaddrinfo, which is often IPv6, and
    the connection dies with `OSError: [Errno 101] Network is unreachable`.
    Resolving to IPv4 explicitly avoids that failure mode.
    """
    try:
        infos = socket.getaddrinfo(host, None, socket.AF_INET, socket.SOCK_STREAM)
    except socket.gaierror:
        return host  # let smtplib raise the real error
    if not infos:
        return host
    return infos[0][4][0]


def _open_connection(timeout: int) -> smtplib.SMTP:
    """Open an SMTP connection over IPv4, using TLS where appropriate."""
    host = _resolve_ipv4(settings.smtp_host)

    if settings.smtp_secure or settings.smtp_port == 465:
        return smtplib.SMTP_SSL(host, settings.smtp_port, timeout=timeout)

    server = smtplib.SMTP(host, settings.smtp_port, timeout=timeout)
    server.ehlo()
    if server.has_extn("starttls"):
        server.starttls()
        server.ehlo()
    return server


def _send_via_smtp(message: EmailMessage) -> tuple[str, str | None]:
    try:
        with _open_connection(timeout=20) as server:
            if settings.smtp_user:
                server.login(settings.smtp_user, settings.smtp_password)
            server.send_message(message)
        return "sent", None
    except Exception as exc:
        logger.error("SMTP delivery failed to %s: %s", message["To"], exc)
        return "failed", str(exc)


def _split_message(message: EmailMessage) -> tuple[str, str, list[dict]]:
    """Extract text/html bodies and attachments from a multipart message.

    Inline images (the logo and social icons) are returned as attachments
    carrying a ``content_id``, which is how Resend renders CID references.
    """
    text_body = ""
    html_body = ""
    attachments: list[dict] = []
    for part in message.walk():
        if part.get_content_maintype() == "multipart":
            continue
        if part.get_content_maintype() == "image":
            content_id = (part.get("Content-ID") or "").strip("<>")
            if not content_id:
                continue
            attachments.append(
                {
                    "filename": part.get_filename() or "image.png",
                    "content": base64.b64encode(part.get_payload(decode=True)).decode(),
                    "content_id": content_id,
                }
            )
        elif part.get_content_disposition() == "attachment":
            attachments.append(
                {
                    "filename": part.get_filename() or "attachment",
                    "content": base64.b64encode(part.get_payload(decode=True)).decode(),
                }
            )
        elif part.get_content_subtype() == "html":
            html_body = part.get_content()
        elif part.get_content_maintype() == "text":
            text_body = part.get_content()
    return text_body, html_body, attachments


def _send_via_resend(message: EmailMessage) -> tuple[str, str | None]:
    """Deliver through Resend's HTTPS API (port 443 — never blocked)."""
    recipient = (message["To"] or "").strip()
    if not recipient:
        logger.warning("Skipping email with no recipient (subject=%r)", message["Subject"])
        return "failed", "no recipient"

    text_body, html_body, attachments = _split_message(message)

    payload = {
        "from": settings.resend_from or settings.mail_from or settings.smtp_user,
        "to": [recipient],
        "subject": message["Subject"],
        "text": text_body,
    }
    if html_body:
        payload["html"] = html_body
    if message["Reply-To"]:
        payload["reply_to"] = message["Reply-To"]
    if attachments:
        payload["attachments"] = attachments

    try:
        response = httpx.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {settings.resend_api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=20,
        )
    except Exception as exc:
        logger.error("Resend request failed for %s: %s", recipient, exc)
        return "failed", str(exc)

    if response.status_code >= 400:
        detail = response.text[:300]
        logger.error("Resend rejected %s (%s): %s", recipient, response.status_code, detail)
        return "failed", f"HTTP {response.status_code}: {detail}"

    return "sent", None


def _send(message: EmailMessage) -> tuple[str, str | None]:
    """Send one message using the configured transport."""
    if settings.email_transport == "resend":
        return _send_via_resend(message)
    return _send_via_smtp(message)


def verify_email_transport() -> tuple[bool, str | None]:
    """Check the configured email transport at startup. Returns (ok, error_message)."""
    if not settings.email_enabled:
        return False, "Email not configured"

    if settings.email_transport == "resend":
        try:
            response = httpx.get(
                "https://api.resend.com/domains",
                headers={"Authorization": f"Bearer {settings.resend_api_key}"},
                timeout=10,
            )
        except httpx.HTTPError as exc:
            return False, f"Resend unreachable: {exc}"
        if response.status_code in (401, 403):
            return False, "Resend API key rejected"
        return True, None

    try:
        with _open_connection(timeout=10) as server:
            if settings.smtp_user:
                server.login(settings.smtp_user, settings.smtp_password)
        return True, None
    except Exception as exc:
        return False, str(exc)


def send_booking_emails(booking: Booking) -> EmailDeliveryStatus:
    """Send owner alert + customer acknowledgement.

    Never raises: a booking must never be lost because SMTP is unavailable.
    """
    if not settings.email_enabled:
        logger.info("Email disabled — skipped notifications for booking #%s", booking.id)
        return EmailDeliveryStatus(enabled=False, owner="skipped", customer="skipped")

    owner_status, _ = _send(_owner_message(booking))
    if owner_status == "sent":
        logger.info("Owner notification sent for booking #%s", booking.id)

    customer_status = "skipped"
    if booking.email:
        customer_status, _ = _send(_customer_message(booking))
        if customer_status == "sent":
            logger.info("Customer notification sent for booking #%s", booking.id)

    return EmailDeliveryStatus(
        enabled=True,
        owner=owner_status,  # type: ignore[arg-type]
        customer=customer_status,  # type: ignore[arg-type]
    )
