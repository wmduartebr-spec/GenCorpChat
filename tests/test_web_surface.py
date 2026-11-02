import io
import json

from gencorpchat.http import GenCorpChatWSGI


class Endpoint:
    def __init__(self):
        self.calls = []

    def handle(self, payload, *, request_context, request_id, now):
        self.calls.append(payload)
        return {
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


def _call(app, method, path, body=b"", headers=None):
    headers = headers or {}
    environ = {
        "REQUEST_METHOD": method,
        "PATH_INFO": path,
        "CONTENT_LENGTH": str(len(body)),
        "wsgi.input": io.BytesIO(body),
    }
    environ.update(headers)
    captured = {}

    def start_response(status, response_headers):
        captured["status"] = status
        captured["headers"] = dict(response_headers)

    captured["body"] = b"".join(app(environ, start_response))
    return captured


def test_chat_shell_is_local_accessible_and_does_not_call_endpoint():
    endpoint = Endpoint()
    response = _call(GenCorpChatWSGI(endpoint), "GET", "/app/chat")
    html = response["body"].decode()

    assert response["status"] == "200 OK"
    assert response["headers"]["Content-Type"] == "text/html; charset=utf-8"
    assert '<form id="chat-form">' in html
    assert 'aria-live="polite"' in html
    assert 'id="citations"' in html
    assert "https://" not in html
    assert "Authorization" not in html
    assert "tenant_id" not in html
    assert endpoint.calls == []


def test_chat_shell_posts_only_to_governed_route_and_renders_safe_states():
    endpoint = Endpoint()
    response = _call(GenCorpChatWSGI(endpoint), "GET", "/app/chat")
    html = response["body"].decode()

    assert "fetch('/api/mind-chat'" in html
    assert "status.textContent" in html
    assert "item.textContent" in html
    for state in ("ok", "empty", "unavailable", "degraded"):
        assert state in html
