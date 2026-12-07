"""Tests for SMTP address resolution.

Container platforms without an IPv6 route fail with
`OSError: [Errno 101] Network is unreachable` when Python picks the AAAA
record first. `_resolve_ipv4` must always hand smtplib an IPv4 literal.
"""

import socket

from app.services.email import _resolve_ipv4


def test_resolve_ipv4_returns_ipv4_literal(monkeypatch):
    """The resolver must request AF_INET, never AF_UNSPEC."""
    captured = {}

    def fake_getaddrinfo(host, port, family, socktype):
        captured["host"] = host
        captured["family"] = family
        return [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("192.0.2.10", 0))]

    monkeypatch.setattr(socket, "getaddrinfo", fake_getaddrinfo)

    assert _resolve_ipv4("smtp.example.com") == "192.0.2.10"
    assert captured["family"] == socket.AF_INET
    assert captured["host"] == "smtp.example.com"


def test_resolve_ipv4_falls_back_to_hostname_on_dns_failure(monkeypatch):
    """On DNS failure return the hostname so smtplib raises the real error."""

    def failing_getaddrinfo(*_args, **_kwargs):
        raise socket.gaierror("name resolution failed")

    monkeypatch.setattr(socket, "getaddrinfo", failing_getaddrinfo)

    assert _resolve_ipv4("nonexistent.invalid") == "nonexistent.invalid"


def test_resolve_ipv4_handles_empty_result(monkeypatch):
    monkeypatch.setattr(socket, "getaddrinfo", lambda *a, **k: [])
    assert _resolve_ipv4("smtp.example.com") == "smtp.example.com"


def test_resolve_ipv4_real_gmail(monkeypatch):
    """Real DNS: smtp.gmail.com must yield a usable IPv4 address."""
    result = _resolve_ipv4("smtp.gmail.com")
    parts = result.split(".")
    assert len(parts) == 4, f"expected IPv4 literal, got {result!r}"
    assert all(p.isdigit() and 0 <= int(p) <= 255 for p in parts)
    assert ":" not in result, "must not be an IPv6 address"
