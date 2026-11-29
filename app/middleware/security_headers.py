"""Encabezados defensivos para respuestas HTTP de la API."""

from __future__ import annotations

import secrets

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Aplica controles seguros que no dependen del contenido de cada endpoint."""

    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        if request.url.path in {"/docs", "/redoc"} and response.status_code == 200:
            # FastAPI incorpora un arranque inline. Solo ese documento recibe nonce;
            # las respuestas de negocio mantienen la política restrictiva general.
            nonce = secrets.token_urlsafe(24)
            body = b"".join([chunk if isinstance(chunk, bytes) else chunk.encode() async for chunk in response.body_iterator])
            body = body.replace(b"<script", f'<script nonce="{nonce}"'.encode())
            headers = dict(response.headers)
            headers.pop("content-length", None)
            headers["content-security-policy"] = (
                f"default-src 'self'; script-src 'nonce-{nonce}'; "
                "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "img-src 'self' data: https://fastapi.tiangolo.com; "
                "connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
            )
            response = Response(body, status_code=response.status_code, headers=headers, background=response.background)
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "DENY")
        response.headers.setdefault("Referrer-Policy", "no-referrer")
        response.headers.setdefault(
            "Permissions-Policy",
            "camera=(), microphone=(), payment=(), usb=()",
        )
        response.headers.setdefault("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'")
        response.headers.setdefault("Cache-Control", "no-store")
        if request.url.scheme == "https" or request.headers.get("x-forwarded-proto", "").split(",")[0].strip().lower() == "https":
            response.headers.setdefault("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
        return response
