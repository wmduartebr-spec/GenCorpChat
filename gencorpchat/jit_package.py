"""Síntese de pacote de conhecimento JIT sob requisição explícita (GCC-P02).

Deriva buscas governadas a partir de um contexto de tarefa e categoriza os
resultados nos cinco grupos do documento-fonte. Reaproveita o endpoint já
composto de GCC-P01 (``_Endpoint``) sem modificação — nunca chama
``ContextBroker``/``build_mind_chat_endpoint`` diretamente.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from datetime import datetime, timezone
from typing import Any, Callable

from .http import _Endpoint, _validated_result

_TIPOS_VALIDOS = frozenset({"proposta", "contrato", "reuniao", "suporte"})

_GRUPOS_FIXOS: tuple[tuple[str, str], ...] = (
    ("precedentes", "Precedentes relevantes para"),
    ("contrato", "Contrato vigente relacionado a"),
    ("decisao_passada", "Decisão passada sobre"),
    ("risco", "Risco associado a"),
    ("proximos_passos", "Próximos passos para"),
)


class InvalidTaskContext(ValueError):
    """Contexto de tarefa inválido — falha antes de qualquer busca (GCC-P02-R02)."""


class JITPackageBuilder:
    """Monta o pacote de conhecimento JIT a partir de um contexto de tarefa."""

    def __init__(self, endpoint: _Endpoint, *, clock: Callable[[], datetime] | None = None) -> None:
        if not callable(getattr(endpoint, "handle", None)):
            raise TypeError("endpoint do GenCorpChat inválido")
        self._endpoint = endpoint
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def build(
        self,
        task_context: Mapping[str, Any],
        *,
        request_context: Mapping[str, Any],
        request_id: str,
    ) -> dict[str, Any]:
        tipo, descricao, entidades = _validated_task_context(task_context)
        queries = _derive_queries(tipo, descricao, entidades)

        groups: dict[str, dict[str, Any]] = {
            nome: {"state": None, "items": []} for nome, _ in _GRUPOS_FIXOS
        }
        uncategorized: list[dict[str, Any]] = []
        estados_das_buscas: list[str] = []
        now = self._clock()

        for index, (query_text, grupo) in enumerate(queries):
            sub_request_id = f"{request_id}:{index}"
            payload = {"message": query_text, "purpose": "jit_package"}
            outcome = _run_single_search(
                self._endpoint, payload, request_context, sub_request_id, now
            )
            estados_das_buscas.append(outcome["state"])
            _record_outcome(groups, uncategorized, grupo, query_text, outcome)

        if estados_das_buscas and all(estado == "negado (parcial)" for estado in estados_das_buscas):
            return {"state": "negado", "error": "MIND_CHAT_DENIED"}

        for state in groups.values():
            if state["state"] is None:
                state["state"] = "vazio"

        return {"groups": groups, "uncategorized": uncategorized}


def _validated_task_context(task_context: Mapping[str, Any]) -> tuple[str, str, list[str]]:
    if not isinstance(task_context, Mapping):
        raise InvalidTaskContext("contexto de tarefa deve ser um mapeamento")
    tipo = task_context.get("tipo")
    if not isinstance(tipo, str) or tipo not in _TIPOS_VALIDOS:
        raise InvalidTaskContext(f"tipo fora do enum fechado: use um de {sorted(_TIPOS_VALIDOS)}")
    descricao = task_context.get("descricao")
    if not isinstance(descricao, str) or not descricao:
        raise InvalidTaskContext("descricao obrigatória e não pode ser vazia")
    entidades = task_context.get("entidades", [])
    if not isinstance(entidades, Sequence) or isinstance(entidades, (str, bytes)):
        raise InvalidTaskContext("entidades deve ser uma lista")
    if not all(isinstance(e, str) for e in entidades):
        raise InvalidTaskContext("cada entidade deve ser uma string")
    return tipo, descricao, list(entidades)


def _derive_queries(tipo: str, descricao: str, entidades: list[str]) -> list[tuple[str, str | None]]:
    queries: list[tuple[str, str | None]] = [
        (f"{prefixo}: {descricao}", grupo) for grupo, prefixo in _GRUPOS_FIXOS
    ]
    for entidade in entidades:
        queries.append((f"Histórico de {entidade} relevante para: {descricao}", None))
    return queries


def _run_single_search(
    endpoint: _Endpoint,
    payload: Mapping[str, Any],
    request_context: Mapping[str, Any],
    request_id: str,
    now: datetime,
) -> dict[str, Any]:
    try:
        raw = endpoint.handle(payload, request_context=request_context, request_id=request_id, now=now)
        status, body = _validated_result(raw)
    except Exception:
        return {"state": "indisponivel", "body": None}
    if status == 403:
        return {"state": "negado (parcial)", "body": None}
    if status != 200:
        return {"state": "indisponivel", "body": None}
    if body.get("state") == "empty" or not body.get("citations"):
        return {"state": "vazio", "body": body}
    return {"state": "ok", "body": body}


def _record_outcome(
    groups: dict[str, dict[str, Any]],
    uncategorized: list[dict[str, Any]],
    grupo: str | None,
    query_text: str,
    outcome: dict[str, Any],
) -> None:
    item = None
    if outcome["body"] is not None:
        body = outcome["body"]
        item = {
            "query": query_text,
            "answer": body.get("answer", ""),
            "citations": list(body.get("citations", [])),
            "coverage": body.get("coverage"),
            "truncation": body.get("truncation"),
        }
    if grupo is None:
        entry: dict[str, Any] = {"query": query_text, "state": outcome["state"]}
        if item is not None and outcome["state"] == "ok":
            entry.update(item)
        uncategorized.append(entry)
        return
    slot = groups[grupo]
    _merge_group_state(slot, outcome["state"])
    if item is not None and outcome["state"] == "ok":
        slot["items"].append(item)


_PRIORIDADE_ESTADO = {"ok": 0, "vazio": 1, "indisponivel": 2, "negado (parcial)": 3}


def _merge_group_state(slot: dict[str, Any], novo_estado: str) -> None:
    atual = slot["state"]
    if atual is None or _PRIORIDADE_ESTADO[novo_estado] > _PRIORIDADE_ESTADO.get(atual, -1):
        slot["state"] = novo_estado
