"""Verify SMTP configuration and send a real test email.

Usage:
    uv run python scripts/verify_email.py            # login check + send test
    uv run python scripts/verify_email.py --check    # login check only

Reads SMTP settings from .env — the same values the app uses.
"""

from __future__ import annotations

import argparse
import smtplib
import sys
from email.message import EmailMessage

from app.core.config import settings
from app.services.email import _apply_from


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify SMTP and send a test email.")
    parser.add_argument(
        "--check", action="store_true", help="Only verify login; don't send an email."
    )
    parser.add_argument(
        "--to", default=None, help="Override recipient (defaults to OWNER_EMAIL)."
    )
    args = parser.parse_args()

    # ---- show resolved config (password masked) ----
    print("SMTP configuration")
    print("-" * 55)
    print(f"  host        : {settings.smtp_host or '(empty)'}")
    print(f"  port        : {settings.smtp_port}")
    print(f"  secure      : {settings.smtp_secure}")
    print(f"  user        : {settings.smtp_user or '(empty)'}")
    pw = settings.smtp_password
    print(f"  password    : {'*' * len(pw) if pw else '(EMPTY — this is the problem)'}")
    print(f"  mail_from   : {settings.mail_from or '(empty)'}")
    print(f"  owner_email : {settings.owner_email or '(empty)'}")
    print(f"  enabled     : {settings.email_enabled}")
    print()

    if not settings.email_enabled:
        print("FAIL: SMTP_HOST and OWNER_EMAIL must both be set.")
        return 1

    if not settings.smtp_password:
        print("FAIL: SMTP_PASSWORD is empty.")
        print("      Gmail requires a 16-character App Password, not your normal password.")
        print("      Google Account -> Security -> 2-Step Verification -> App passwords")
        return 1

    # ---- connect + login ----
    print("Connecting...")
    try:
        if settings.smtp_secure or settings.smtp_port == 465:
            server: smtplib.SMTP = smtplib.SMTP_SSL(
                settings.smtp_host, settings.smtp_port, timeout=20
            )
        else:
            server = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=20)
            server.ehlo()
            if server.has_extn("starttls"):
                server.starttls()
                server.ehlo()

        with server:
            print(f"  connected to {settings.smtp_host}:{settings.smtp_port}")
            server.login(settings.smtp_user, settings.smtp_password)
            print(f"  logged in as {settings.smtp_user}")
            print("PASS: SMTP login succeeded.")

            if args.check:
                return 0

            recipient = args.to or settings.owner_email
            msg = EmailMessage()
            msg["Subject"] = "SMTP test — FinTax Insights booking notifications"
            msg["To"] = recipient
            _apply_from(msg)
            msg.set_content(
                "This is a test email from your FinTax Insights site.\n\n"
                "If you received this, booking notifications are working.\n"
                "Submit the consultation form to see a real notification.\n"
            )

            server.send_message(msg)
            print(f"PASS: test email sent to {recipient}")
            print("\nCheck that inbox (and the spam folder) now.")
            return 0

    except smtplib.SMTPAuthenticationError as exc:
        print(f"FAIL: authentication rejected — {exc}")
        print("      The App Password is wrong or expired. Generate a new one.")
        return 1
    except Exception as exc:
        print(f"FAIL: {type(exc).__name__}: {exc}")
        print("      If 'Connection unexpectedly closed', the password is likely empty or wrong.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
