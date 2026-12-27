import json
from typing import Any

from .generated.models.integration_conflict_code import IntegrationConflictCode


class OblidogError(Exception):
    """Base exception raised by the high-level Oblidog client."""


class OblidogConnectionError(OblidogError):
    """The Oblidog API is temporarily unreachable.

    Raised when an HTTP transport failure cannot be recovered, or when a
    retryable HTTP 502, 503, or 504 response persists after all configured
    attempts. The original `httpx.TransportError` is preserved as the exception
    cause when the failure originates in the HTTP transport.
    """


class OblidogApiError(OblidogError):
    """The Oblidog API returned an unexpected response.

    ``code`` and ``params`` expose the structured error metadata when present.
    ``status_code`` and ``content`` retain the original HTTP response.
    """

    def __init__(self, status_code: int, content: bytes = b"") -> None:
        self.status_code = status_code
        self.content = content
        self.code: str | None = None
        self.params: dict[str, Any] = {}
        if content:
            try:
                payload = json.loads(content)
            except (UnicodeDecodeError, json.JSONDecodeError):
                payload = None
            if isinstance(payload, dict):
                if isinstance(code := payload.get("code"), str):
                    self.code = code
                if isinstance(params := payload.get("params"), dict):
                    self.params = params
        detail = content.decode(errors="replace") if content else ""
        message = f"Oblidog API returned HTTP {status_code}"
        if detail:
            message = f"{message}: {detail}"
        super().__init__(message)


class OblidogValidationError(OblidogError):
    """The API rejected request parameters or payload with HTTP 422.

    ``status_code`` and ``content`` preserve the original HTTP error response.
    """

    def __init__(
        self, message: str, *, status_code: int = 422, content: bytes = b""
    ) -> None:
        self.status_code = status_code
        self.content = content
        super().__init__(message)


class OblidogConflictError(OblidogApiError):
    """A registry operation conflicted with the current state or revision.

    ``code`` retains the typed integration conflict reason. ``content`` keeps
    the complete response body, including top-level error metadata and params.
    """

    def __init__(
        self, code: IntegrationConflictCode, *, content: bytes | None = None
    ) -> None:
        if content is None:
            content = json.dumps({"detail": {"code": code.value}}).encode()
        super().__init__(409, content)
        self.code = code
