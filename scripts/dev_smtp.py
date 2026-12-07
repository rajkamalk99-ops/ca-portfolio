"""Dev-only SMTP sink: prints received mail to stdout.

Usage:
    uv run python scripts/dev_smtp.py          # listens on 127.0.0.1:2525

Then point .env at it:
    SMTP_HOST=127.0.0.1
    SMTP_PORT=2525
    OWNER_EMAIL=you@example.com
"""

import asyncio
import sys

from aiosmtpd.controller import Controller


class PrintHandler:
    async def handle_DATA(self, server, session, envelope):
        print("\n" + "=" * 70)
        print(f"TO:   {', '.join(envelope.rcpt_tos)}")
        print(f"FROM: {envelope.mail_from}")
        print("=" * 70)
        raw = envelope.content.decode("utf-8", errors="replace")
        # Print headers + a trimmed body so the output stays readable.
        head, _, body = raw.partition("\n\n")
        print(head)
        print("-" * 70)
        print(body[:1500])
        print("=" * 70 + "\n", flush=True)
        return "250 Message accepted for delivery"


def main() -> int:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 2525
    controller = Controller(PrintHandler(), hostname="127.0.0.1", port=port)
    controller.start()
    print(f"Dev SMTP sink listening on 127.0.0.1:{port} — Ctrl+C to stop", flush=True)
    try:
        asyncio.get_event_loop().run_forever()
    except KeyboardInterrupt:
        print("\nStopping.")
    finally:
        controller.stop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
