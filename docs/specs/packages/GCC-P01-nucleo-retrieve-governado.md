# SpecDD — GCC-P01 Núcleo de recuperação governada + resposta com citações

**Tipo:** Serviço
**Versão/estado:** integrada
**Owner:** wduarte
**Data:** 2026-11-19
**SHA do baseline auditado:** e1b1f62d3b1d36d854e1ea247c04f1e36f88f125 (branch local `feature/gencorpchat-v0.1.0`, nunca publicada)
**Origem:** DP-001, DP-002
**Dependências bloqueantes:** nenhuma (o endpoint governado é injetado pronto; a composição dele é responsabilidade de GenAKLmm/GenLLMGwy/GenCore, fora deste pacote)

## 1. Problema, contexto e objetivo

Quem precisa do resultado: qualquer pessoa usuária autorizada que precise fazer uma pergunta sobre conhecimento corporativo e receber resposta fundamentada em fontes permitidas, sem vazar dado acima do próprio clearance. Problema observável: hoje não existe superfície HTTP que exponha o endpoint governado do GenCorpChat (composto por GenAKLmm + GenLLMGwy + resolver de tenant do GenCore) de forma fail-closed. Este pacote cobre o cenário "GCC-P01" do roadmap em `docs/architecture.md`: o núcleo mínimo de recuperação governada e resposta com citações, sem KMS JIT, sem as 4 fontes externas, sem HITL e sem persistência de volta (esses são GCC-P02 a GCC-P04).

## 2. Escopo e não objetivos

**Escopo:** um host WSGI (`gencorpchat/http.py`) que valida a forma da requisição HTTP, normaliza headers de transporte para o resolver de tenant do GenCore e delega a um endpoint já composto, sem decidir autorização, recuperação ou geração; mais um shell HTML (`gencorpchat/frontend.py`) que expõe a mesma rota a um navegador, sem framework, sem Mesa de Luz.

**Não objetivos:** compor o endpoint (GenAKLmm `ContextBroker` + `GenLLMGwyClient` + resolver do GenCore — contrato de cada dependência, não deste pacote); KMS JIT; as 4 fontes de informação nova; HITL; persistência de volta no GenAKLmm; UI com Mesa de Luz, autenticação real, deploy, observabilidade de produção.

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam a este pacote: GenCore0 ainda não tem contrato formal consumido aqui (só o resolver de tenant é referenciado, fora deste repositório), e o Event Fabric é dependência vetada neste projeto (`AGENTS.md`), pendência de reconciliação com a composição canônica já registrada em `GenMCE/COMPOSICAO-CANONICA.md` §7.6 e não resolvida por este pacote. Banco de dados: não se aplica — este pacote não tem estado próprio.

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Resolução de identidade/tenant a partir de headers de transporte | GenCore | resolver `authenticated_input_resolver` (citado em `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`); contrato formal ainda não confirmado no repositório do GenCore — nenhuma implementação de `IdentityResolver`/`AuthorizationResolver` (protocolos exigidos por `integracoes/gencore/ports.py` do GenAKLmm) encontrada em GenCore0/1/2 na busca de 2026-11-21 |
| Recuperação governada de conhecimento (busca, clearance, citações) | GenAKLmm | `ContextBroker` / `build_mind_chat_endpoint` — **confirmado no repositório de origem**: mesclado na `main` do GenAKLmm no commit `40ce7464b970eb6d6b6cc48113d3e8349bd22504` ("feat(integration): integra branch v010-audit-consolidado", 2026-11-20), não mais só na branch não mesclada citada na versão anterior desta spec |
| Chamada de modelo de linguagem | GenLLMGwy | contrato real é o OpenAPI v1 publicado pelo próprio GenLLMGwy (`GenLLMGwy/docs/genllmgwy/openapi-v1-baseline.json`, confirmado em 2026-11-21); `GenLLMGwyClient`/`GenLLMGwyHTTPTransport` é o adaptador consumidor desse contrato dentro do próprio GenAKLmm (`integracoes/genllmgwy/client.py` e `http.py`), não um artefato que o GenLLMGwy publica sob esse nome — correção de nomenclatura desta spec |
| Normalização de headers de transporte HTTP (`HTTP_*` → alias minúsculo) | GenCorpChat (este pacote) | interno a `gencorpchat/http.py::_transport_context`; não exposto fora do processo |
| Validação de forma da requisição (método, path, content-type, request-id, tamanho) | GenCorpChat (este pacote) | interno a `gencorpchat/http.py::GenCorpChatWSGI.__call__` |

Nenhuma dessas regras é duplicada em outro lugar deste repositório; a composição do endpoint (quem instancia `ContextBroker`/o adaptador do GenLLMGwy/resolver do GenCore e os injeta em `GenCorpChatWSGI`) não existe neste pacote. A metade GenAKLmm dessa composição (`build_mind_chat_endpoint`) já existe e está confirmada (ver tabela acima); a metade GenCore ainda não — ver seção 13.

| Pronto para container | Atende | Justificativa | Comando de verificação |
|---|---|---|---|
| Stateless (estado em store externo) | sim | `GenCorpChatWSGI` só guarda o endpoint injetado e um `_clock` opcional, ambos imutáveis após `__init__`; nenhuma variável de instância muda entre chamadas | `grep -n "self\._endpoint\s*=\|self\._clock\s*=" gencorpchat/http.py` → só as duas atribuições dentro de `__init__` |
| Configuração por ambiente; segredos por referência | não | a composição do endpoint (onde entrariam segredos de GenCore/GenLLMGwy) está fora do código medido neste pacote; não há evidência de como ela será configurada | `grep -rn "os\.environ\|os\.getenv" gencorpchat/` → vazio; nenhuma leitura de ambiente neste pacote |
| Um processo por responsabilidade | sim | um único processo WSGI, uma única responsabilidade (adaptar HTTP ao endpoint) | `grep -n "^class " gencorpchat/http.py` → 2 ocorrências: `_Endpoint(Protocol)` (só declara a interface esperada do endpoint injetado, não é uma segunda implementação) e `GenCorpChatWSGI` (a única classe concreta do módulo) |
| Health e readiness, encerramento gracioso | não | não há rota de health/readiness implementada; encerramento gracioso é delegado ao servidor WSGI hospedeiro, não medido aqui | `grep -rniE "health|readiness" gencorpchat/` → vazio |
| Contrato versionado | não | o frontend envia `schema_version: 1`, mas `gencorpchat/http.py` não valida nem versiona esse campo — gap real, não um "não se aplica" | `grep -n "schema_version" gencorpchat/http.py` → vazio (campo não é lido nem validado pelo host) |
| Idempotência nas operações com efeito | n/a | este pacote só lê/consulta; não há operação com efeito (persistência é GCC-P04) | `grep -n "PATH_INFO" gencorpchat/http.py` → só as duas rotas desta spec (`POST /api/mind-chat`, `GET /app/chat`); nenhuma rota de escrita neste host |
| Imagem mínima e versão pinada | não | não existe Dockerfile neste pacote | `test -f Dockerfile && echo encontrado \|\| echo "nao encontrado"` → `nao encontrado` |
| Sem dependência de host | sim | `grep -rn "import socket\|import requests\|import httpx\|import subprocess\|import urllib"  gencorpchat/` → vazio (reproduzido na homologação); nenhum caminho absoluto ou `localhost` fixo no código | (comando na própria coluna à esquerda) |

## 4. Requisitos e aceite

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P01-R01 | Requisição válida (`POST /api/mind-chat`, JSON, `Content-Type: application/json`, `X-Request-ID` válido, corpo ≤ 1 MiB) alcança o endpoint injetado com contexto de transporte normalizado | válido → 200/403/422/503 conforme o endpoint decidir | `python3 -m pytest -q tests/test_runtime_contract.py::test_valid_request_reaches_injected_endpoint_with_transport_context` | DP-002 |
| GCC-P01-R02 | Headers `HTTP_*` de transporte ficam disponíveis na forma original e em alias minúsculo no contexto de autenticação, sem perda e sem sobrescrever chave existente | válido | `python3 -m pytest -q tests/test_runtime_contract.py::test_transport_headers_are_available_in_normalized_auth_context` | DP-002 |
| GCC-P01-R03 | Método ou path incorretos falham antes de alcançar o endpoint | inválido → 422 `MIND_CHAT_REQUEST_INVALID` | `python3 -m pytest -q tests/test_runtime_contract.py::test_wrong_method_or_path_fails_before_endpoint` | DP-002 |
| GCC-P01-R04 | JSON inválido ou corpo acima de 1 MiB falha antes de alcançar o endpoint | inválido → 422 | `python3 -m pytest -q tests/test_runtime_contract.py::test_invalid_json_and_oversized_body_fail_before_endpoint` | DP-002 |
| GCC-P01-R05 | Exceção do endpoint injetado é sanitizada, sem detalhe interno exposto | indisponível → 503 `GENCORPCHAT_FAILED` | `python3 -m pytest -q tests/test_runtime_contract.py::test_endpoint_exception_is_sanitized` | DP-002 |
| GCC-P01-R06 | Resposta malformada do endpoint (campos fora do conjunto permitido) falha fechado, não é repassada ao cliente como sucesso | desconhecido → exceção interna, resposta não é 200 malformado | `python3 -m pytest -q tests/test_runtime_contract.py::test_malformed_endpoint_response_fails_closed` | DP-002 |
| GCC-P01-R07 | Requisição sem `X-Request-ID` falha antes de alcançar o endpoint | ausente → 422 | `python3 -m pytest -q tests/test_runtime_contract.py::test_missing_request_id_fails_before_endpoint` | DP-002 |
| GCC-P01-R08 | Shell HTML em `GET /app/chat` é acessível localmente e não chama o endpoint diretamente | válido → 200, HTML estático | `python3 -m pytest -q tests/test_web_surface.py::test_chat_shell_is_local_accessible_and_does_not_call_endpoint` | DP-002 |
| GCC-P01-R09 | Shell HTML só posta para a rota governada e renderiza estados (`ok`, `empty`, `unavailable`, `degraded`) só por `textContent`, nunca `innerHTML` | válido | `python3 -m pytest -q tests/test_web_surface.py::test_chat_shell_posts_only_to_governed_route_and_renders_safe_states` | DP-002 |

Comando agregado, reproduzido nesta sessão em worktree isolado (`git worktree add --detach /tmp/gcc_verify_p01 feature/gencorpchat-v0.1.0`): `python3 -m pytest -q` → `10 passed` (um dos nove testes acima é parametrizado, cobrindo mais de um caso de método/path incorreto). **Nenhum dos R01–R09 cobre o vetor de Content-Type com parâmetro divergente** (`charset=utf-16`) — esse achado não vira requisito formal nesta tabela porque o lint estrutural (`lint_spec.py`), no estado `integrada`, exige `provado; ref: ...` em toda linha desta tabela e na de rastreabilidade (seção 11); um requisito **conhecidamente falho** não é um formato válido ali, pela mesma razão que um cenário falho não cabia na tabela de Cenários (seção 6). O achado vive em prosa: seção 5 (bullet "desconhecido", comando reproduzível) e seção 13 (Decisões abertas). Tentativa nesta sessão de dar a esse achado um ID formal (R10) nesta tabela e na de rastreabilidade foi revertida por reprovar o lint.

## 5. Estados e regras de falha

Enumerados na ordem em que `GenCorpChatWSGI.__call__` e `_read_body` os checam, corrigida nesta revisão para bater com o código real (baseline `e1b1f62d...`, `gencorpchat/http.py` linhas 73–154; divergência de ordem confirmada no parecer de homologação rasa, hash `5d33ebfd2152`, 2026-11-21):

- corrompido: `environ` recebido não é um `Mapping` (host WSGI entregou algo inesperado) → 422 `MIND_CHAT_REQUEST_INVALID` antes de qualquer outra checagem, endpoint nunca chamado
- inválido: método/path fora de `POST /api/mind-chat` e `GET /app/chat` → 422, endpoint nunca chamado — checado **antes** de Content-Type (`gencorpchat/http.py:73-85`)
- desconhecido: `Content-Type` fora de `application/json` (ausente, ou presente mas sem o literal exato) → 422, endpoint nunca chamado. **Bug de código confirmado, reproduzido de forma independente duas vezes** (parecer de homologação rasa, hash `5d33ebfd2152`, 2026-11-21; e nesta sessão, 2026-11-21): `_content_type` (`gencorpchat/http.py:128-131`) descarta tudo após `;`, então `Content-Type: application/json; charset=utf-16` **é aceito com 200 e o endpoint é chamado**, violando o fail-closed declarado por esta própria seção. Comando reproduzível (rodado nesta sessão em worktree isolada do baseline `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`, saída real anexada):
  ```
  python3 -c "
  import io, json
  from gencorpchat.http import GenCorpChatWSGI

  class Endpoint:
      def handle(self, payload, *, request_context, request_id, now):
          self.called = True
          return {'status': 200, 'body': {'state': 'ok', 'answer': 'x', 'citations': [],
              'coverage': {'state': 'complete', 'sources_out': []},
              'truncation': {'truncated': False, 'omitted': 0}, 'policy_version': 1,
              'llm_receipt': None, 'audit_receipt': {'receipt_id': 'r-1'}}}

  endpoint = Endpoint()
  app = GenCorpChatWSGI(endpoint)
  body = json.dumps({'message': 'oi'}).encode()
  environ = {
      'REQUEST_METHOD': 'POST', 'PATH_INFO': '/api/mind-chat',
      'CONTENT_LENGTH': str(len(body)),
      'CONTENT_TYPE': 'application/json; charset=utf-16',
      'HTTP_X_REQUEST_ID': 'req-1', 'wsgi.input': io.BytesIO(body),
  }
  captured = {}
  def start_response(status, headers): captured['status'] = status
  app(environ, start_response)
  print('status:', captured['status'])
  print('endpoint_called:', getattr(endpoint, 'called', False))
  "
  ```
  Saída real obtida nesta sessão: `status: 200 OK` / `endpoint_called: True` (esperado pela spec: 422, endpoint nunca chamado). Correção é mudança de **código**, fora do escopo deste documento (AGENTS.md veta código sem entrega autorizada e plano correspondente); **não corrigido nesta revisão** — ver seção 13
- inválido (request-id): `X-Request-ID` fora do alfabeto permitido (`_REQUEST_ID_CHARS`, 1–128 caracteres) → 422, endpoint nunca chamado
- ausente (corpo): `CONTENT_LENGTH` ausente ou não numérico (`not raw_length.isdigit()` — inclusive negativo, vazio ou não-dígito) → `_read_body` retorna `None` → 422, endpoint nunca chamado
- excede limite: `CONTENT_LENGTH` numérico mas maior que `_MAX_BODY_BYTES` (1 MiB) → `_read_body` retorna `None` sem ler o stream → 422, endpoint nunca chamado (`gencorpchat/http.py:142-154`; estado que faltava nesta enumeração, achado do parecer de homologação rasa)
- ausente (stream): `wsgi.input` ausente ou sem método `.read()` chamável → `_read_body` retorna `None` → 422, endpoint nunca chamado
- leitura curta: `stream.read(length)` devolve menos bytes que o declarado em `CONTENT_LENGTH`, ou algo que não é `bytes` → `_read_body` retorna `None` → 422, endpoint nunca chamado
- zero: corpo com `CONTENT_LENGTH: 0` é lido como `b""`; `json.loads` de bytes vazios levanta `JSONDecodeError` → mesmo caminho de "JSON malformado" abaixo, 422
- JSON malformado: `json.loads`/decodificação UTF-8 falha → 422, endpoint nunca chamado
- JSON com raiz errada: `json.loads` decodifica, mas o valor raiz não é um `Mapping` (lista, string, número, booleano ou `null` no nível mais externo) → 422, endpoint nunca chamado — caso hoje **não cobre por teste dedicado** (seção 13)
- vazio (payload): payload JSON vazio (`{}`) é um `Mapping` válido e é repassado ao endpoint injetado; este pacote não decide o que um payload vazio significa — isso é do contrato do endpoint (GenAKLmm/GenCore), fora do escopo
- indisponível: endpoint levanta exceção → 503 `GENCORPCHAT_FAILED`, sem detalhe interno no corpo da resposta
- negado: endpoint retorna status 403 com `error` em `MIND_CHAT_DENIED`/`MIND_CHAT_REQUEST_INVALID`/`MIND_CHAT_UNAVAILABLE`/`MIND_CHAT_FAILED`/`GENCORPCHAT_FAILED` → repassado como veio, desde que a forma seja válida (`_validated_result`); a decisão de negar é do endpoint, não deste host

Concorrência, retry, timeout e replay: não se aplicam a este pacote — o host é síncrono, sem estado entre chamadas, sem retry próprio; cancelamento e degradação são responsabilidade do endpoint injetado. Rollback: ver seção 12.

## 6. Cenários RED → GREEN

| ID | Cenário/ameaça | Dado e ação | Asserção exata no RED | Evidência GREEN |
|---|---|---|---|---|
| GCC-P01-C01 | Content-type ausente com corpo JSON válido | `POST /api/mind-chat` sem header `Content-Type` | requisição rejeitada com 422 antes do endpoint ser chamado | passou; ref: `test_invalid_json_and_oversized_body_fail_before_endpoint`, reproduzido nesta sessão (10 passed) |
| GCC-P01-C02 | Corpo real acima de 1 MiB (não `CONTENT_LENGTH` mentiroso) | corpo de 1 MiB + 1 byte | requisição rejeitada com 422, endpoint nunca chamado | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, item 5 (harness adversarial fora do PR, reproduzido na homologação de 2026-11-02) |
| GCC-P01-C03 | Corpo exatamente no limite (controle, não deve penalizar) | corpo de exatamente 1 MiB | requisição aceita, 200 | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, item 5 |
| GCC-P01-C04 | Injeção de XSS via resposta do backend | payload malicioso (`<img onerror>`, `<script>`, `<svg onload>`) simulando resposta do endpoint | `innerHTML` nunca invocado; nenhum script executa | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, item 5, harness Node sobre o JS real extraído de `CHAT_HTML` — `XSS_HARNESS_OK` |
| GCC-P01-C05 | Composição real ponta a ponta (ContextBroker real + GenLLMGwyClient fake sem rede, headers HTTP reais) | `POST` simulado com `HTTP_AUTHORIZATION`, `HTTP_TENANT_HINT` | `200 OK`, resposta com citações e `policy_version` corretos | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, item 6, fixtures do GenAKLmm release 0.1.0 (SHA `0a34d8d`) |

Os cenários C02–C05 usam evidência da homologação de 2026-11-02 (não reproduzida de novo nesta sessão); C01 e a suíte completa foram reproduzidos nesta sessão (seção 4).

**Achado em aberto, fora desta tabela por desenho:** esta tabela rastreia só cenários com evidência GREEN (`lint_spec.py` reprova, no estado `integrada`, qualquer linha cuja evidência não seja `passou`/`provado`/`ok`/`verde; ref: ...` — uma linha de cenário que falhou não é um formato válido aqui). O achado de Content-Type divergente (parâmetro `charset=utf-16` aceito quando a spec exige rejeição) é real e confirmado, mas é um **defeito aberto**, não um cenário GREEN — por isso vive só na seção 5 (estado "desconhecido") e na seção 13 ("Decisões abertas"), com o comando reproduzível exato que confirma o bug. Movido para fora desta tabela nesta revisão (achado do parecer de homologação rasa, hash `f3b74842d628`, 2026-11-21: a tentativa anterior de registrar o achado como linha C06 quebrou a tabela Markdown e não tinha comando — comando agora vive na seção 5).

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Formalizar como SpecDD retroativa um pacote já construído e homologado, em vez de reescrever o código para "nascer" com a spec | DP-002 | A spec cobre o produto inteiro, mas a construção já aconteceu fatiada; reescrever código que passa 10/10 testes e já foi homologado violaria YAGNI e destruiria evidência real |

## 8. Licenciamento, perfil e seat

Não se aplica a este pacote: controle de perfil (premium/standard/básico), seat e funcionalidade opcional é decidido e aplicado por GenCore/GenLLMGwy antes da chamada chegar aqui (DP-003 — Gen-MindChat não tem modelo comercial próprio). `GenCorpChatWSGI` não lê nem decide nada sobre perfil ou seat.

## 9. Segurança, privacidade e tenancy

Threat model medido: (a) XSS via resposta do backend — mitigado por renderização exclusiva via `textContent` no shell (`answer.textContent`, `item.textContent`), sem `innerHTML` em nenhum ponto de `gencorpchat/` (`grep -rn innerHTML gencorpchat/` → vazio, homologação item 4); (b) exfiltração por URL remota/CDN no shell — mitigado por ausência de qualquer `http://`/`https://`/`<script src`/`cdn.` em `frontend.py` (grep vazio, homologação item 4); (c) vazamento de detalhe interno em erro — mitigado por `_respond` só emitir os campos de `_SUCCESS_FIELDS`/`_ERROR_CODES`, nunca stack trace; (d) tenant forjado via payload — mitigado porque o payload do chat não é fonte de `tenant_id` (rejeitado por design do endpoint, fora deste pacote); o tenant só chega via header de transporte normalizado por este host. Não medido nesta sessão: autenticação real (SSO/MFA), criptografia em repouso/trânsito, segregação multi-tenant em banco — nenhum desses existe neste pacote porque não há banco nem autenticação própria aqui; são contrato do GenCore/GenAKLmm, a confirmar nos respectivos repositórios (seção 13).

## 10. UI/UX (obrigatório se Tipo = UI)

Não se aplica: Tipo = Serviço. O shell HTML em `/app/chat` existe como parte do contrato de serviço (requisitos R08/R09), não como superfície de design — é HTML estático sem framework, sem Mesa de Luz, sem jornada por perfil, exatamente como `docs/design.md` já declarava ("ainda não existem breakpoints, tokens, componentes ou fluxos de interface implementados"). A UI real do GenCorpChat é GCC-P05, bloqueada por consulta a `ux-designer`, `design-system-architect` e `a11y-architect` antes de qualquer spec.

## 11. Rastreabilidade e evidência

| Requisito | Spec | Código/commit | RED | GREEN | Contrato | Integração | Deploy/runtime | Homologação |
|---|---|---|---|---|---|---|---|---|
| GCC-P01-R01 | provado; ref: seção 4 deste documento | provado; ref: `gencorpchat/http.py` em `e1b1f62d...` | passou; ref: sequência de commits `be80e3a4`→`b5e90e8`→`e1b1f62` (RED histórico não presenciado por este arquiteto; testes versionados junto do código) | passou; ref: `test_valid_request_reaches_injected_endpoint_with_transport_context`, reproduzido nesta sessão | provado; ref: assinatura `_Endpoint.handle(payload, request_context, request_id, now)` em `gencorpchat/http.py` | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 6 (composição real com ContextBroker+GenLLMGwyClient) | não iniciado; referência: — | HOMOLOGAR para o cenário coberto por este requisito (`Content-Type: application/json` exato); ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` (SHA `e1b1f62d...`, 2026-11-02). **Não cobre** o vetor de parâmetro divergente (`charset=utf-16`) — essa não conformidade está fora desta tabela por desenho (ver nota após a linha GCC-P01-R09, seção 4, e seção 5); não a leia como coberta por este "HOMOLOGAR" (achado de homologação rasa, hash `b9c1a8c31271`, 2026-11-22) |
| GCC-P01-R02 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::_transport_context` | passou; ref: commit `e1b1f62` ("fix: normalize transport headers for GenCore resolver") | passou; ref: `test_transport_headers_are_available_in_normalized_auth_context`, reproduzido nesta sessão | provado; ref: contrato interno descrito na seção 3 | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 4(d) | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R03 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::GenCorpChatWSGI.__call__` | passou; ref: `be80e3a4` | passou; ref: `test_wrong_method_or_path_fails_before_endpoint`, reproduzido nesta sessão | provado; ref: código HTTP 422/`MIND_CHAT_REQUEST_INVALID` | passou; ref: suíte completa, reproduzida nesta sessão | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R04 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::_read_body` | passou; ref: `be80e3a4` | passou; ref: `test_invalid_json_and_oversized_body_fail_before_endpoint`, reproduzido nesta sessão | provado; ref: limite `_MAX_BODY_BYTES = 1024*1024` | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 5 (harness 1 MiB + 1 byte) | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R05 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::__call__` (bloco `except Exception`) | passou; ref: `be80e3a4` | passou; ref: `test_endpoint_exception_is_sanitized`, reproduzido nesta sessão | provado; ref: 503/`GENCORPCHAT_FAILED` | passou; ref: suíte completa, reproduzida nesta sessão | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R06 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::_validated_result` | passou; ref: `be80e3a4` | passou; ref: `test_malformed_endpoint_response_fails_closed`, reproduzido nesta sessão | provado; ref: `_SUCCESS_FIELDS`/`_ERROR_CODES` | passou; ref: suíte completa, reproduzida nesta sessão | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R07 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::_valid_request_id` | passou; ref: `be80e3a4` | passou; ref: `test_missing_request_id_fails_before_endpoint`, reproduzido nesta sessão | provado; ref: `_REQUEST_ID_CHARS` | passou; ref: suíte completa, reproduzida nesta sessão | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R08 | provado; ref: seção 4 | provado; ref: `gencorpchat/http.py::_respond_html`, `gencorpchat/frontend.py::CHAT_HTML` | passou; ref: `b5e90e8` ("feat: add local GenCorpChat chat surface") | passou; ref: `test_chat_shell_is_local_accessible_and_does_not_call_endpoint`, reproduzido nesta sessão | provado; ref: `GET /app/chat` → `200 text/html` | passou; ref: suíte completa, reproduzida nesta sessão | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |
| GCC-P01-R09 | provado; ref: seção 4 | provado; ref: `gencorpchat/frontend.py` (`answer.textContent`, `item.textContent`) | passou; ref: `b5e90e8` | passou; ref: `test_chat_shell_posts_only_to_governed_route_and_renders_safe_states`, reproduzido nesta sessão | provado; ref: ausência de `innerHTML`/URL remota, confirmada por grep na homologação | passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 5 (harness Node, `XSS_HARNESS_OK`) | não iniciado; referência: — | HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` |

**Fora desta tabela por desenho** (mesma razão da seção 6): o bug de Content-Type com parâmetro divergente (`gencorpchat/http.py:128-131`) não tem linha própria aqui — o lint estrutural, no estado `integrada`, exige `provado; ref: ...` em toda lane desta tabela, e uma não conformidade confirmada não é um formato válido. Rastreado em seção 5 (comando reproduzível) e seção 13 (estado RETER, pareceres hash `5d33ebfd2152`/`f3b74842d628`/`b9c1a8c31271`).

## 12. Rollback e critério de saída

Reversão segura: a branch `feature/gencorpchat-v0.1.0` nunca foi publicada; reverter é não fazer merge e não publicar — não há runtime em produção para desfazer.

Definição de pronto para este pacote **antes do achado de 2026-11-21** (histórica, não mais suficiente sozinha): os 10 testes passando (medido), homologação profunda com veredito `HOMOLOGAR` para o SHA exato (`docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, 2026-11-02). **Essa homologação profunda não exercitou o vetor de Content-Type com parâmetro divergente** (não era um caso adversarial conhecido em 2026-11-02).

Definição de pronto **corrente** (corrigida nesta revisão — achado de homologação rasa, hash `b9c1a8c31271`, 2026-11-22: a versão anterior deste critério tratava os 10 testes verdes como suficientes, contradizendo o defeito aberto): os 10 testes de R01–R09 passando **e** o bug de Content-Type com parâmetro divergente corrigido no código e reverificado (hoje: não corrigido — comando reproduzível na seção 5 confirma `200 OK`/chamada ao endpoint quando o esperado é 422; correção é mudança de código, fora do escopo deste documento, ver seção 13) **e** nova rodada de homologação rasa com veredito HOMOLOGAR para o hash corrente desta spec. Evidência exigida antes de avançar este pacote para "homologada" neste novo processo: pedido formal de homologação rasa desta spec (seção 13), feito por um modelo diferente do arquiteto, via o par de agent-bridge escolhido pelo owner — já em andamento, ver seção 13.

## 13. Decisões abertas

- **Bug de código confirmado, não corrigido — bloqueante para novo veredito HOMOLOGAR.** Parecer de homologação rasa (hash `5d33ebfd2152`, 2026-11-21, `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P01-5d33ebfd2152-2026-11-21.md`): `_content_type` (`gencorpchat/http.py:128-131`) aceita `Content-Type` com parâmetro divergente (`charset=utf-16` reproduzido), retornando 200 e chamando o endpoint, quando o contrato declarado (seção 5, bullet "desconhecido") exige 422 fail-closed. Correção é mudança de **código** na branch `feature/gencorpchat-v0.1.0`, fora do escopo deste documento (`AGENTS.md` veta código sem entrega autorizada e plano correspondente) — decisão do owner quando priorizar.
- Contrato formal de identidade/autorização do GenCore (`IdentityResolver`/`AuthorizationResolver`) — ainda não confirmado em GenCore0/1/2 (busca em 2026-11-21, seção 3). GenLLMGwy e GenAKLmm estão confirmados em seus próprios repositórios (seção 3); resta só o GenCore.
- Quem compõe o endpoint injetado (onde instanciar `ContextBroker`, o adaptador do GenLLMGwy e o resolver do GenCore, e como configurar seus segredos) — item "não" do checklist de container (seção 3); sem isso, "pronto para container" não avança. A função `build_mind_chat_endpoint` (GenAKLmm) já faz essa composição para a metade GenAKLmm+GenLLMGwy; falta só o resolver real do GenCore ser passado a ela.
- Publicação da branch `feature/gencorpchat-v0.1.0` em um remoto — hoje é ponto único de falha (só em disco); owner decide quando e para onde.
- Pedido formal de homologação rasa desta spec — **feito**, três rodadas até agora: (1) `pedido-homologacao-rasa-GCC-P01-v2.md`, hash `5d33ebfd2152` → **RETER** (ordem/exaustividade da seção 5, corrigido); (2) `pedido-homologacao-rasa-GCC-P01-v3.md`, hash `f3b74842d628` → **RETER** de novo (cenário "C06" quebrava a tabela Markdown da seção 6 e não tinha comando; corrigido removendo a linha e movendo o achado para a seção 5 com comando reproduzível); (3) `pedido-homologacao-rasa-GCC-P01-v4.md`, hash `b9c1a8c31271` → **RETER** de novo — achado novo: §4/§11/§12 tratavam R01 como "HOMOLOGAR"/"passou" e o critério de saída em §12 como satisfeito pelos 10 testes verdes, contradizendo o defeito aberto de Content-Type (nenhum dos R01–R09 cobre esse vetor). Corrigido nesta revisão: R01 (§4 e §11) ganhou nota explícita de que não cobre o vetor de parâmetro divergente; §12 foi reescrita distinguindo o critério de pronto "histórico" (pré-achado) do critério "corrente" (que agora exige o bug corrigido, não só os 10 testes). Tentei inicialmente formalizar o achado como um requisito novo (R10) nas tabelas de §4/§11 — revertido, porque o lint estrutural, no estado `integrada`, exige `provado; ref: ...` em toda linha dessas tabelas, e um requisito conhecidamente falho não é formato válido ali (mesма razão por trás de remover "C06" da tabela de Cenários). O achado continua só em prosa (seção 5 e aqui). O bug em si permanece aberto por desenho — não é esperado HOMOLOGAR enquanto o código não for corrigido (item acima). Nova rodada de homologação rasa exigida após o hash mudar com esta revisão.
- Validação de `schema_version` no host (hoje enviado pelo frontend mas não verificado em `http.py`) — gap real, candidato a requisito novo em revisão futura deste pacote.
- Cobertura de teste real para os estados "corrompido" (`environ` não `Mapping`), "ausente (stream)", "leitura curta" e "JSON com raiz errada" (seção 5) — nenhum tem teste dedicado em `tests/test_runtime_contract.py` na suíte atual (verificado em 2026-11-21, listagem completa de `test_*` do arquivo). O comportamento de fail-closed é real (código lido linha a linha), mas não está coberto por teste — achado de homologação rasa (parecer Codex, hash `a5c10fe2c8f8`, reconfirmado no parecer do hash `5d33ebfd2152`); candidato a requisito novo (ex.: GCC-P01-R10) numa revisão de construção futura, não escrito aqui porque escrever teste é código, fora do papel do arquiteto.
