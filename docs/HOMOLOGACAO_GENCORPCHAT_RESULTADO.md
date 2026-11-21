# Homologação GenCorpChat — resultado

**Candidato avaliado:** `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125` (branch `feature/gencorpchat-v0.1.0`)
**Linhagem:** `be80e3a4` → `b5e90e8` → `e1b1f62` (confirmada por `git merge-base --is-ancestor`, ambas `OK`)
**Data:** 2026-11-02
**Veredito: HOMOLOGAR**

## Escopo avaliado

Delta do candidato final sobre `b5e90e8`: normalização de headers de transporte
WSGI em `gencorpchat/http.py::_transport_context` — preserva as chaves
`HTTP_*` originais e acrescenta aliases em minúsculas derivados delas
(`HTTP_TENANT_HINT` → também `tenant_hint`), sem perda de dados e sem
substituir nenhuma chave existente. Acompanhado de 1 teste novo
(`tests/test_runtime_contract.py::test_transport_headers_are_available_in_normalized_auth_context`).

Escopo da linhagem completa (host WSGI stdlib para `POST /api/mind-chat` +
shell web local `GET /app/chat`) não mudou nesta rodada — já coberto pelas
rodadas anteriores.

## Verificações reproduzidas

1. **SHA real, não fabricado.** `git show --stat --oneline e1b1f62d...`
   confirma exatamente o delta declarado: `gencorpchat/http.py` (+18/-5) e
   `tests/test_runtime_contract.py` (+20 testes). Ancestralidade com
   `b5e90e8` e `be80e3a4` confirmada.
2. **Isolamento:** `git worktree add --detach /tmp/homolog_gencorpchat/wt e1b1f62d...`
3. **Reprodução:**
   - `pytest -q` → **10 passed** (bate com o declarado).
   - `python3 -m compileall -q .` → OK.
   - `git diff --check b5e90e8 e1b1f62` → OK (sem whitespace/conflict markers).
4. **Leitura integral de `gencorpchat/http.py` e `gencorpchat/frontend.py`:**
   - (a) Nenhuma URL remota/CDN em `frontend.py` (`grep -n "http://\|https://"` e
     `grep -n "<script src\|cdn\."` → vazio). `fetch` só chama `/api/mind-chat`
     (relativo).
   - (b) Renderização via `textContent`, nunca `innerHTML` (`grep -rn innerHTML
     gencorpchat/` → vazio). Linhas exatas em `frontend.py`:
     `answer.textContent = data.answer || ''` (L63), `item.textContent = ...`
     (L71-73) para cada citação — essa é a defesa anti-XSS central.
   - (c) Sem import de MCE nem I/O externo real: `grep -rn "import socket\|
     import requests\|import httpx\|import subprocess\|import urllib\|mce"
     gencorpchat/` → vazio.
   - (d) Normalização de headers verificada isoladamente:
     `_transport_context({"HTTP_X_REQUEST_ID":..., "HTTP_AUTHORIZATION":...,
     "HTTP_TENANT_HINT":...})` → produz 6 chaves (3 `HTTP_*` originais + 3
     aliases minúsculos), nenhuma perdida, nenhuma chave fora de `HTTP_*`
     vazou (`REQUEST_METHOD`/`CONTENT_TYPE` ficaram de fora corretamente).

5. **3+ testes adversariais próprios** (`tests/test_adversarial_homologacao.py`,
   não faz parte do PR — só desta verificação):
   - `test_adversarial_wrong_content_type_rejected_fail_closed`: content-type
     divergente (`application/json-patch+json`, `application/xml`,
     `text/plain`, vazio) com corpo JSON válido e tamanho correto → sempre
     422 `MIND_CHAT_REQUEST_INVALID`, endpoint nunca chamado.
   - `test_adversarial_body_over_1mib_rejected_with_real_oversized_payload`:
     corpo **real** (não `CONTENT_LENGTH` mentiroso) de 1 MiB + 1 byte → 422,
     endpoint nunca chamado.
   - `test_adversarial_body_exactly_at_limit_is_not_penalized` (controle):
     corpo de exatamente 1 MiB → aceito, 200, prova que o corte é `>1MiB` e
     não um off-by-one que rejeitaria o próprio limite.
   - Harness Node (`/tmp/homolog_gencorpchat/xss_harness.js`): executa o JS
     **real** extraído de `CHAT_HTML` (não uma reimplementação) dentro de um
     DOM mínimo cujo `innerHTML` **lança exceção** se usado. Injetei payload
     malicioso (`<img src=x onerror=...>`, `<script>...</script>`, objeto com
     `<svg onload=...>`) simulando resposta do backend. Resultado:
     `XSS_HARNESS_OK` — payload armazenado como texto literal em
     `answer.textContent`/`li.textContent`, nenhum nó HTML real criado,
     `innerHTML` nunca invocado, nenhum script executou
     (`window.__PWNED__` permaneceu `undefined`).

6. **Composição real reproduzida hermeticamente** (sem credencial/rede real):
   usei as mesmas fixtures de `GenAKLmm` release 0.1.0 (SHA `0a34d8d`, já
   homologado — worktree `/private/tmp/genakl-release-0.1.0`) —
   `build_mind_chat_endpoint` com `ContextBroker` real (1 item registrado,
   `citation="doc-1 p.1"`), `GenLLMGwyClient` com `requester` fake (sem rede)
   — e injetei o endpoint resultante no `GenCorpChatWSGI` real do candidato,
   disparando um POST simulado com headers HTTP reais
   (`HTTP_AUTHORIZATION`, `HTTP_TENANT_HINT`). Resultado:
   `200 OK`, `answer == "resposta integrada"`, `citations == ["doc-1 p.1"]`,
   `policy_version == 4`, `llm_receipt.usage_status == "verified"` — bate
   exatamente com o que a mensagem do candidato declarou. Isso também prova
   que o delta desta rodada (alias `tenant_hint`) é o que permite o
   `authenticated_input_resolver` do GenAKLmm ler o tenant a partir do header
   de transporte, sem depender do payload do chat (que já é rejeitado se
   tentar carregar `tenant_id`, por design anterior).

## Fora de escopo (não homologado aqui, por declaração do próprio pacote)

Runtime GenCore/GenLLMGwy/GenCorpChat real, OIDC, deploy, E2E externo,
provider real — nada disso foi testado nem deveria ser; a composição do
item 6 é 100% hermética (requester fake, sem rede, sem credencial).

## Conclusão

Todas as defesas declaradas (fail-closed por método/path/content-type/
request-id/JSON/corpo/resposta, anti-XSS via `textContent`, ausência de
I/O externo e de import de MCE) foram verificadas de forma independente —
não apenas lidas no código, mas exercitadas com payloads adversariais e,
para a defesa de XSS, com execução real do JS extraído em ambiente que
detectaria `innerHTML`. A composição ponta-a-ponta citada na mensagem do
candidato foi reproduzida de forma hermética e bateu exatamente com o
declarado.

**HOMOLOGAR** `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`
(branch `feature/gencorpchat-v0.1.0`).
