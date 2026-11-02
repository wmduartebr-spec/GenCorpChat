"""Host WSGI fino para a fronteira governada do GenCorpChat.

O host não autentica, não resolve tenant e não chama GenAKLmm ou GenLLMGwy
diretamente. Ele recebe um endpoint já composto pelo hospedeiro e encaminha
apenas o payload JSON e metadados de transporte. A composição do endpoint
continua responsável por injetar o resolver do GenCore.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from datetime import datetime, timezone
from typing import Any, Callable, Protocol

from .frontend import CHAT_HTML


class _Endpoint(Protocol):
    def handle(
        self,
        payload: Mapping[str, Any],
        *,
        request_context: Mapping[str, Any],
        request_id: str,
        now: datetime,
    ) -> object: ...


_REQUEST_ID_CHARS = frozenset(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_.:-"
)
_MAX_BODY_BYTES = 1024 * 1024
_ALLOWED_STATUSES = {200, 403, 422, 503}
_STATUS_PHRASES = {
    200: "OK",
    403: "Forbidden",
    422: "Unprocessable Entity",
    503: "Service Unavailable",
}
_SUCCESS_FIELDS = frozenset(
    {
        "state",
        "answer",
        "citations",
        "coverage",
        "truncation",
        "policy_version",
        "llm_receipt",
        "audit_receipt",
    }
)
_ERROR_CODES = frozenset(
    {
        "MIND_CHAT_DENIED",
        "MIND_CHAT_REQUEST_INVALID",
        "MIND_CHAT_UNAVAILABLE",
        "MIND_CHAT_FAILED",
        "GENCORPCHAT_FAILED",
    }
)


class GenCorpChatWSGI:
    """Adapta ``/api/mind-chat`` a um endpoint governado já montado."""

    def __init__(self, endpoint: _Endpoint, *, clock: Callable[[], datetime] | None = None) -> None:
        if not callable(getattr(endpoint, "handle", None)):
            raise TypeError("endpoint do GenCorpChat inválido")
        self._endpoint = endpoint
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def __call__(self, environ: Mapping[str, Any], start_response: Callable[..., Any]) -> list[bytes]:
        if not isinstance(environ, Mapping):
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        if environ.get("REQUEST_METHOD") == "GET" and environ.get("PATH_INFO") == "/app/chat":
            return self._respond_html(start_response, CHAT_HTML)
        if environ.get("REQUEST_METHOD") != "POST" or environ.get("PATH_INFO") != "/api/mind-chat":
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        if _content_type(environ.get("CONTENT_TYPE")) != "application/json":
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        request_id = environ.get("HTTP_X_REQUEST_ID")
        if not _valid_request_id(request_id):
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        body = _read_body(environ)
        if body is None:
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        try:
            payload = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})
        if not isinstance(payload, Mapping):
            return self._respond(start_response, 422, {"error": "MIND_CHAT_REQUEST_INVALID"})

        request_context = _transport_context(environ)
        try:
            result = self._endpoint.handle(
                payload,
                request_context=request_context,
                request_id=request_id,
                now=self._clock(),
            )
            status, response_body = _validated_result(result)
            return self._respond(start_response, status, response_body)
        except Exception:
            return self._respond(start_response, 503, {"error": "GENCORPCHAT_FAILED"})

    @staticmethod
    def _respond(start_response: Callable[..., Any], status: int, body: Mapping[str, Any]) -> list[bytes]:
        encoded = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        phrase = _STATUS_PHRASES[status]
        start_response(
            f"{status} {phrase}",
            [("Content-Type", "application/json"), ("Content-Length", str(len(encoded)))],
        )
        return [encoded]

    @staticmethod
    def _respond_html(start_response: Callable[..., Any], html: str) -> list[bytes]:
        encoded = html.encode("utf-8")
        start_response(
            "200 OK",
            [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(encoded)))],
        )
        return [encoded]


def _content_type(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    return value.split(";", 1)[0].strip().lower()


def _valid_request_id(value: object) -> bool:
    return (
        isinstance(value, str)
        and 1 <= len(value) <= 128
        and all(char in _REQUEST_ID_CHARS for char in value)
    )


def _read_body(environ: Mapping[str, Any]) -> bytes | None:
    raw_length = environ.get("CONTENT_LENGTH")
    if not isinstance(raw_length, str) or not raw_length.isdigit():
        return None
    length = int(raw_length)
    if length > _MAX_BODY_BYTES:
        return None
    stream = environ.get("wsgi.input")
    if not callable(getattr(stream, "read", None)):
        return None
    body = stream.read(length)
    if not isinstance(body, bytes) or len(body) != length or len(body) > _MAX_BODY_BYTES:
        return None
    return body


def _transport_context(environ: Mapping[str, Any]) -> dict[str, Any]:
    context: dict[str, Any] = {}
    for key, value in environ.items():
        if not isinstance(key, str) or not key.startswith("HTTP_"):
            continue
        context[key] = value
        normalized = key[5:].lower()
        if normalized and normalized not in context:
            context[normalized] = value
    return context


def _validated_result(value: object) -> tuple[int, dict[str, Any]]:
    if isinstance(value, Mapping):
        if set(value) != {"status", "body"}:
            raise ValueError("resposta do endpoint contém campos não permitidos")
        status = value["status"]
        body = value["body"]
    else:
        status = getattr(value, "status", None)
        body = getattr(value, "body", None)
    if isinstance(status, bool) or not isinstance(status, int) or status not in _ALLOWED_STATUSES:
        raise ValueError("status do endpoint inválido")
    if not isinstance(body, Mapping) or not all(isinstance(key, str) for key in body):
        raise ValueError("body do endpoint inválido")
    normalized = dict(body)
    if status == 200 and set(normalized) != _SUCCESS_FIELDS:
        raise ValueError("body de sucesso do endpoint inválido")
    if status != 200 and (
        set(normalized) != {"error"}
        or not isinstance(normalized["error"], str)
        or normalized["error"] not in _ERROR_CODES
    ):
        raise ValueError("body de erro do endpoint inválido")
    json.dumps(normalized, ensure_ascii=False, separators=(",", ":"))
    return status, normalized
