from datetime import datetime, timezone

import pytest

from gencorpchat.jit_package import InvalidTaskContext, JITPackageBuilder

_FIXED_GROUPS = ("precedentes", "contrato", "decisao_passada", "risco", "proximos_passos")


class StubEndpoint:
    """Endpoint de GCC-P01 injetado — mesma interface de ``_Endpoint`` do http.py."""

    def __init__(self, responder):
        self.calls = []
        self._responder = responder

    def handle(self, payload, *, request_context, request_id, now):
        self.calls.append(
            {"payload": dict(payload), "request_context": dict(request_context), "request_id": request_id}
        )
        return self._responder(payload, request_context, request_id)


def _ok_result(answer="resposta", citations=None, state="ok"):
    return {
        "status": 200,
        "body": {
            "state": state,
            "answer": answer,
            "citations": citations if citations is not None else ["doc-1 p.1"],
            "coverage": {"state": "complete", "sources_out": []},
            "truncation": {"truncated": False, "omitted": 0},
            "policy_version": 1,
            "llm_receipt": None,
            "audit_receipt": {"receipt_id": "r-1"},
        },
    }


def _denied_result():
    return {"status": 403, "body": {"error": "MIND_CHAT_DENIED"}}


def _unavailable_result():
    return {"status": 503, "body": {"error": "GENCORPCHAT_FAILED"}}


def _valid_context(**overrides):
    base = {"tipo": "proposta", "descricao": "renovação do contrato Acme", "entidades": []}
    base.update(overrides)
    return base


def _now():
    return datetime(2026, 11, 27, tzinfo=timezone.utc)


def test_valid_task_context_generates_at_least_one_governed_search():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    assert len(endpoint.calls) >= 1
    assert all(group in package["groups"] for group in _FIXED_GROUPS)


@pytest.mark.parametrize(
    "context",
    [
        {"tipo": "invalido_fora_do_enum", "descricao": "x", "entidades": []},
        {"tipo": "proposta", "descricao": "", "entidades": []},
        {"tipo": "proposta", "entidades": []},
        {"tipo": "proposta", "descricao": "x", "entidades": "nao-e-lista"},
    ],
)
def test_invalid_task_context_fails_before_any_search(context):
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    with pytest.raises(InvalidTaskContext):
        builder.build(context, request_context={"tenant_id": "t1"}, request_id="req-1")

    assert endpoint.calls == []


def test_derived_searches_inherit_unmodified_auth_context():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)
    auth_context = {"tenant_id": "acme", "clearance": "confidencial"}

    builder.build(_valid_context(), request_context=auth_context, request_id="req-1")

    assert len(endpoint.calls) >= 1
    for call in endpoint.calls:
        assert call["request_context"] == auth_context


def test_uncategorizable_result_is_marked_not_discarded():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result(answer=f"sobre {payload['message']}"))
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(
        _valid_context(entidades=["Fornecedor X"]),
        request_context={"tenant_id": "t1"},
        request_id="req-1",
    )

    assert len(package["uncategorized"]) == 1
    assert package["uncategorized"][0]["answer"]


def test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel():
    def responder(payload, ctx, rid):
        if "Precedentes" in payload["message"]:
            return _denied_result()
        if "Risco" in payload["message"]:
            return _unavailable_result()
        return _ok_result()

    endpoint = StubEndpoint(responder)
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    assert package["groups"]["precedentes"]["state"] == "negado (parcial)"
    assert package["groups"]["risco"]["state"] == "indisponivel"
    assert package["groups"]["contrato"]["state"] == "ok"
    assert package["groups"]["decisao_passada"]["state"] == "ok"
    assert package["groups"]["proximos_passos"]["state"] == "ok"


def test_all_searches_denied_yields_whole_package_denied():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _denied_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    assert package == {"state": "negado", "error": "MIND_CHAT_DENIED"}


def test_all_searches_empty_yields_vazio_groups_never_inflated():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result(answer="", citations=[], state="empty"))
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    for group in _FIXED_GROUPS:
        assert package["groups"][group]["state"] == "vazio"
        assert package["groups"][group]["items"] == []


def test_package_citations_trace_back_to_originating_gcc_p01_response():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result(citations=["doc-7 p.3"]))
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    for group in _FIXED_GROUPS:
        for item in package["groups"][group]["items"]:
            assert item["citations"] == ["doc-7 p.3"]


def test_entidades_empty_list_is_valid_and_generates_only_fixed_group_searches():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(entidades=[]), request_context={"tenant_id": "t1"}, request_id="req-1")

    assert len(endpoint.calls) == len(_FIXED_GROUPS)
    assert package["uncategorized"] == []


def test_endpoint_exception_marks_that_group_indisponivel_not_whole_package():
    def responder(payload, ctx, rid):
        if "Contrato" in payload["message"]:
            raise RuntimeError("falha interna do endpoint")
        return _ok_result()

    endpoint = StubEndpoint(responder)
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    assert package["groups"]["contrato"]["state"] == "indisponivel"
    assert package["groups"]["precedentes"]["state"] == "ok"


def test_each_derived_search_gets_distinct_traceable_request_id():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    builder.build(_valid_context(), request_context={"tenant_id": "t1"}, request_id="req-1")

    ids = [call["request_id"] for call in endpoint.calls]
    assert len(ids) == len(set(ids))
    assert all(rid.startswith("req-1") for rid in ids)


def test_entity_search_failure_is_visible_not_silently_discarded():
    def responder(payload, ctx, rid):
        if "Fornecedor X" in payload["message"]:
            return _denied_result()
        return _ok_result()

    endpoint = StubEndpoint(responder)
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(
        _valid_context(entidades=["Fornecedor X"]),
        request_context={"tenant_id": "t1"},
        request_id="req-1",
    )

    assert len(package["uncategorized"]) == 1
    assert package["uncategorized"][0]["state"] == "negado (parcial)"


def test_mixed_denied_and_unavailable_does_not_yield_whole_package_denied():
    def responder(payload, ctx, rid):
        if "Fornecedor X" in payload["message"]:
            return _unavailable_result()
        return _denied_result()

    endpoint = StubEndpoint(responder)
    builder = JITPackageBuilder(endpoint, clock=_now)

    package = builder.build(
        _valid_context(entidades=["Fornecedor X"]),
        request_context={"tenant_id": "t1"},
        request_id="req-1",
    )

    assert package.get("state") != "negado"
    for group in _FIXED_GROUPS:
        assert package["groups"][group]["state"] == "negado (parcial)"
    assert package["uncategorized"][0]["state"] == "indisponivel"


def test_non_string_tipo_raises_invalid_task_context_not_typeerror():
    endpoint = StubEndpoint(lambda payload, ctx, rid: _ok_result())
    builder = JITPackageBuilder(endpoint, clock=_now)

    with pytest.raises(InvalidTaskContext):
        builder.build(
            {"tipo": [], "descricao": "x", "entidades": []},
            request_context={"tenant_id": "t1"},
            request_id="req-1",
        )

    assert endpoint.calls == []
