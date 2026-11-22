import io
import json
from datetime import datetime, timezone

import pytest

from gencorpchat.http import GenCorpChatWSGI


class Endpoint:
    def __init__(self, result=None, error=None):
        self.calls = []
        self.result = result or {
            "status": 200,
            "body": {
                "state": "ok",
                "answer": "resposta",
                "citations": [],
                "coverage": {"state": "complete", "sources_out": []},
                "truncation": {"truncated": False, "omitted": 0},
                "policy_version": 1,
                "llm_receipt": None,
                "audit_receipt": {"receipt_id": "r-1"},
            },
        }
        self.error = error

    def handle(self, payload, *, request_context, request_id, now):
        self.calls.append((payload, request_context, request_id, now))
        if self.error:
            raise self.error
        return self.result


def _call(app, *, method="POST", path="/api/mind-chat", body=None, headers=None):
    body_bytes = json.dumps(body if body is not None else {"message": "oi"}).encode()
    headers = headers or {"HTTP_X_REQUEST_ID": "req-1", "CONTENT_TYPE": "application/json"}
    environ = {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
        "CONTENT_LENGTH": str(len(body_bytes)),
        "wsgi.input": io.BytesIO(body_bytes),
    }
    environ.update(headers)
    captured = {}

    def start_response(status, response_headers):
        captured["status"] = status
        captured["headers"] = dict(response_headers)

    chunks = app(environ, start_response)
    captured["body"] = json.loads(b"".join(chunks))
    return captured


def test_valid_request_reaches_injected_endpoint_with_transport_context():
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)

    response = _call(
        app,
        body={"message": "pergunta", "tenant_id": "attacker-value"},
        headers={
            "HTTP_X_REQUEST_ID": "req-9",
            "HTTP_X_MIND_TENANT": "tenant-header",
            "CONTENT_TYPE": "application/json",
        },
    )

    assert response["status"] == "200 OK"
    assert endpoint.calls[0][0]["message"] == "pergunta"
    assert endpoint.calls[0][1]["HTTP_X_MIND_TENANT"] == "tenant-header"
    assert endpoint.calls[0][2] == "req-9"


def test_transport_headers_are_available_in_normalized_auth_context():
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)

    _call(
        app,
        headers={
            "HTTP_X_REQUEST_ID": "req-10",
            "HTTP_TENANT_HINT": "tenant-a",
            "HTTP_AUTHORIZATION": "Bearer opaque",
            "CONTENT_TYPE": "application/json",
        },
    )

    context = endpoint.calls[0][1]
    assert context["tenant_hint"] == "tenant-a"
    assert context["authorization"] == "Bearer opaque"
    assert context["HTTP_TENANT_HINT"] == "tenant-a"


@pytest.mark.parametrize("method,path", [("GET", "/api/mind-chat"), ("POST", "/other")])
def test_wrong_method_or_path_fails_before_endpoint(method, path):
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)

    response = _call(app, method=method, path=path)

    assert response["status"] == "422 Unprocessable Entity"
    assert response["body"] == {"error": "MIND_CHAT_REQUEST_INVALID"}
    assert endpoint.calls == []


def test_invalid_json_and_oversized_body_fail_before_endpoint():
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)

    invalid = b'{"message":'
    response = _call(app, body={"message": "x"}, headers={"HTTP_X_REQUEST_ID": "r", "CONTENT_TYPE": "text/plain"})
    assert response["status"] == "422 Unprocessable Entity"
    assert response["body"] == {"error": "MIND_CHAT_REQUEST_INVALID"}
    assert endpoint.calls == []

    environ = {
        "REQUEST_METHOD": "POST",
        "PATH_INFO": "/api/mind-chat",
        "CONTENT_LENGTH": str(1024 * 1024 + 1),
        "HTTP_X_REQUEST_ID": "r",
        "CONTENT_TYPE": "application/json",
        "wsgi.input": io.BytesIO(invalid),
    }
    captured = {}
    result = app(environ, lambda status, headers: captured.update(status=status, headers=headers))
    assert b"MIND_CHAT_REQUEST_INVALID" in b"".join(result)
    assert captured["status"] == "422 Unprocessable Entity"
    assert endpoint.calls == []

    environ = {
        "REQUEST_METHOD": "POST",
        "PATH_INFO": "/api/mind-chat",
        "CONTENT_LENGTH": str(len(invalid)),
        "HTTP_X_REQUEST_ID": "r",
        "CONTENT_TYPE": "application/json",
        "wsgi.input": io.BytesIO(invalid),
    }
    captured = {}
    result = app(environ, lambda status, headers: captured.update(status=status, headers=headers))
    assert b"MIND_CHAT_REQUEST_INVALID" in b"".join(result)
    assert captured["status"] == "422 Unprocessable Entity"
    assert endpoint.calls == []


def test_endpoint_exception_is_sanitized():
    endpoint_app = GenCorpChatWSGI(
        Endpoint(error=RuntimeError("SECRET_TOKEN")),
    )
    response = _call(endpoint_app)
    assert response["status"] == "503 Service Unavailable"
    assert response["body"] == {"error": "GENCORPCHAT_FAILED"}
    assert "SECRET_TOKEN" not in json.dumps(response)


def test_malformed_endpoint_response_fails_closed():
    endpoint = Endpoint(result={"status": 201, "body": {"secret": "raw"}})
    app = GenCorpChatWSGI(endpoint)

    response = _call(app)

    assert response["status"] == "503 Service Unavailable"
    assert response["body"] == {"error": "GENCORPCHAT_FAILED"}


def test_missing_request_id_fails_before_endpoint():
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)
    response = _call(app, headers={"CONTENT_TYPE": "application/json"})
    assert response["status"] == "422 Unprocessable Entity"
    assert response["body"] == {"error": "MIND_CHAT_REQUEST_INVALID"}
    assert endpoint.calls == []


def test_content_type_with_diverging_parameter_fails_before_endpoint():
    endpoint = Endpoint()
    app = GenCorpChatWSGI(endpoint)

    response = _call(
        app,
        headers={"HTTP_X_REQUEST_ID": "req-1", "CONTENT_TYPE": "application/json; charset=utf-16"},
    )

    assert response["status"] == "422 Unprocessable Entity"
    assert response["body"] == {"error": "MIND_CHAT_REQUEST_INVALID"}
    assert endpoint.calls == []
