"""Shared domain constants."""

from enum import StrEnum

CONSULT_TYPES: dict[str, str] = {
    "it-notice": "Income Tax Notices",
    "gst-notice": "GST Notices",
    "itr-filing": "ITR Filings",
    "gst-tds-returns": "GST & TDS Return Filings",
    "planning": "Tax & Financial Planning Consultation",
    "nri": "NRI Tax Consultation",
    "business": "Business & Corporate Consultation",
    "property": "Property Tax & Purchase Consultation",
    "investment": "General Investment Advisory",
    "others": "Others",
}

BRAND_NAME = "FinTax Insights by CA Vivek"
BRAND_EMAIL = "supportteam@fintaxinsightsbycavivek.com"
BRAND_PHONE = "+91-7799481603"
BRAND_HOURS = "Available 24×7 across all time zones"

# Mirrors ui/src/data/socials.js — keep the two lists in sync.
# `icon` is a file under app/static/assets/email/.
BRAND_SOCIALS: list[dict[str, str]] = [
    {
        "name": "LinkedIn",
        "href": "https://www.linkedin.com/in/ca-vivek-reddy-k/",
        "icon": "linkedin.png",
    },
    {
        "name": "Instagram",
        "href": "https://www.instagram.com/fintaxinsightsbyca.vivek/",
        "icon": "instagram.png",
    },
    {
        "name": "Facebook",
        "href": "https://www.facebook.com/share/1AJiwchhKA/?mibextid=wwXIfr",
        "icon": "facebook.png",
    },
    {
        "name": "WhatsApp",
        "href": "https://whatsapp.com/channel/0029VbDPNFJKwqSSnEubM71k",
        "icon": "whatsapp.png",
    },
]


class BookingStatus(StrEnum):
    NEW = "new"
    CONTACTED = "contacted"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


# Client-facing reference numbers start here, so the first booking is #1600
# even though its database id is 1.
REFERENCE_START = 1600


def booking_reference(booking_id: int) -> int:
    """Client-facing reference for a booking id (id 1 → 1600)."""
    return REFERENCE_START + booking_id - 1


def consult_label(consult_type: str) -> str:
    """Human-readable label for a consultation type id."""
    return CONSULT_TYPES.get(consult_type, consult_type)
