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


class BookingStatus(StrEnum):
    NEW = "new"
    CONTACTED = "contacted"
    SCHEDULED = "scheduled"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


def consult_label(consult_type: str) -> str:
    """Human-readable label for a consultation type id."""
    return CONSULT_TYPES.get(consult_type, consult_type)
