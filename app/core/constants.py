"""Shared domain constants."""

from enum import StrEnum

CONSULT_TYPES: dict[str, str] = {
    "it-notice": "Income Tax Notice Consultation",
    "gst-notice": "GST Notice Consultation",
    "compliance": "Tax Compliance Consultation",
    "planning": "Tax & Financial Planning Consultation",
    "nri": "NRI Tax Consultation",
    "business": "Business & Corporate Consultation",
}

BRAND_NAME = "FinTax Insights by CA Vivek"
BRAND_EMAIL = "supportteam@fintaxinsightsbycavivek.com"
BRAND_PHONE = "+91-XXXXXXXXXX"
BRAND_HOURS = "Mon–Sat, 10:00 AM – 7:00 PM IST"


class BookingStatus(StrEnum):
    NEW = "new"
    CONTACTED = "contacted"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


def consult_label(consult_type: str) -> str:
    """Human-readable label for a consultation type id."""
    return CONSULT_TYPES.get(consult_type, consult_type)
