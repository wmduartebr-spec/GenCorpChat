# SpecDD — GCC-P02 Síntese de pacote de conhecimento JIT sob requisição explícita

**Tipo:** Serviço
**Versão/estado:** integrada
**Owner:** wduarte
**Data:** 2026-11-21
**SHA do baseline auditado:** ed4ca36 (branch local `feature/gencorpchat-v0.1.0`, nunca publicada) — primeira construção deste pacote, commit "feat: add GCC-P02 JIT package synthesis over GCC-P01 endpoint", 2026-11-27
**Origem:** DP-001, DP-002
**Dependências bloqueantes:** GCC-P01 — **satisfeita**. Cinco rodadas de homologação rasa ao todo: três RETER (`5d33ebfd2152`, `f3b74842d628`, `b9c1a8c31271`), depois HOMOLOGAR documental (`05e467b174ec`, pré-fix) e, após o owner autorizar e o bug de Content-Type ser corrigido (commit `dc6b3fc`), **HOMOLOGAR para o hash corrente `38c993bfb035`**, com o homologador reproduzindo o próprio commit do fix (`dc6b3fc`: `422`/`endpoint_called: False`, contra `e1b1f62d...`: `200`/`True`) — as duas condições deste critério (HOMOLOGAR do hash corrente e fix reverificado no código) estão cumpridas. GenCore (resolver de identidade) segue não confirmado — isso bloqueia "pronto para container"/deploy real de GCC-P01, não a homologação de spec deste pacote

## 1. Problema, contexto e objetivo

Quem precisa do resultado: a mesma pessoa usuária de GCC-P01, no momento em que abre uma tarefa (preparar proposta, responder cliente, revisar contrato) e precisaria hoje fazer várias buscas manuais no GenAKLmm para montar o contexto da tarefa. Problema observável: GCC-P01 só responde a uma pergunta por vez; não existe hoje nenhuma forma de pedir "monte o pacote de conhecimento desta tarefa" e receber de volta um conjunto estruturado (precedentes, contrato, decisão passada, risco, próximos passos), como descrito nas seções 15–20/26–31 do documento V3 (`docs/sources/genaklmm-corpchat-decisions-v3/document-high-res.md`, linha 653 e 1028).

Investigação feita antes de escrever esta spec (2026-11-21): busquei em todo o ecossistema Gen\* (GenWorkflow, GenCore0/1/2) por qualquer mecanismo real de evento "tarefa aberta"/"ticket criado". Não encontrei nenhum. O próprio documento V3 só descreve o gatilho em nível conceitual ("COMO: trigger por evento de abertura de tarefa"), sem apontar um sistema real — é consistente com o próprio documento se declarar "hipóteses iniciais, não definitivas" ([DP-001](../decisoes/DP-001-adocao-parcial-documento-v3.md)).

Por isso, este pacote cobre só a montagem do pacote dado um contexto de tarefa explícito, não o disparo automático. É uma fatia real e pedida pelo documento-fonte (seção 29: "entregar automaticamente pacote... sem busca manual" — automática aqui significa "sem o usuário montar manualmente as buscas", não "sem o usuário pedir"), mas menor que a visão completa do KMS JIT.

## 2. Escopo e não objetivos

**Escopo:** um serviço que recebe um contexto de tarefa estruturado (tipo de tarefa, descrição livre, entidades relevantes conhecidas), deriva um conjunto de buscas governadas a partir dele, chama o endpoint de GCC-P01 uma vez por busca (reaproveitando-o, nunca duplicando a recuperação governada), categoriza os resultados nos cinco grupos do documento-fonte (precedentes, contrato, decisão passada, risco, próximos passos) e devolve o pacote estruturado, com citações de cada item herdadas das respostas de GCC-P01.

**Não objetivos:** qualquer mecanismo de disparo automático por evento de abertura de tarefa (seção 13, dependência aberta, decisão do owner); as 4 fontes de informação nova (GCC-P03); HITL e persistência de volta (GCC-P04); formatação final por canal de entrega — e-mail, slide, checklist, "Passo 5" do documento-fonte, linha 669 (candidato a revisão futura); qualquer UI (GCC-P05).

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam, pela mesma razão de GCC-P01 (`AGENTS.md` deste repositório veta Event Fabric como dependência direta; pendência de reconciliação já registrada em `GenMCE/COMPOSICAO-CANONICA.md` §7.6, não resolvida aqui). Banco de dados: não se aplica — este pacote não tem estado próprio; cada chamada é independente.

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Recuperação governada de uma busca individual | GenAKLmm (via GCC-P01) | reaproveita o endpoint de GCC-P01 sem modificação; este pacote nunca chama `ContextBroker`/`build_mind_chat_endpoint` diretamente — herda o dono único já confirmado em GCC-P01 §3, evitando duplicar a mesma regra de negócio |
| Derivação de múltiplas buscas a partir de um contexto de tarefa | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| Categorização dos resultados nos cinco grupos do documento-fonte | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| Disparo automático por evento de abertura de tarefa | nenhum dono ainda | não existe no ecossistema Gen\* hoje (seção 13); não especificado, não inventado |

| Pronto para container | Atende | Justificativa | Comando de verificação |
|---|---|---|---|
| Stateless (estado em store externo) | sim | `JITPackageBuilder` só guarda o endpoint injetado e `_clock`, ambos imutáveis após `__init__`; nenhuma outra atribuição a `self.` existe — medido no baseline `ed4ca36` | `grep -n "self\._" gencorpchat/jit_package.py` → só as duas atribuições dentro de `__init__` (reproduzido nesta sessão) |
| Configuração por ambiente; segredos por referência | n/a | este pacote não tem segredo próprio; a composição do endpoint continua responsabilidade de GCC-P01 | `grep -rn "os\.environ\|os\.getenv" gencorpchat/jit_package.py` → vazio (reproduzido nesta sessão) |
| Um processo por responsabilidade | sim | um único módulo, uma responsabilidade (derivar buscas e categorizar respostas): 2 classes + 6 funções auxiliares, todas dessa mesma responsabilidade | `grep -n "^class \|^def " gencorpchat/jit_package.py` → 8 ocorrências, todas de derivação/categorização (reproduzido nesta sessão) |
| Health e readiness, encerramento gracioso | não | não há rota de health/readiness implementada; mesma lacuna já registrada em GCC-P01 | `grep -rniE "health|readiness" gencorpchat/jit_package.py` → vazio (reproduzido nesta sessão) |
| Contrato versionado | não | nenhum campo de versão de contrato foi desenhado para o payload de contexto de tarefa nem para o pacote de resposta — gap real, não resolvido nesta construção | `grep -n "schema_version" gencorpchat/jit_package.py` → vazio (reproduzido nesta sessão) |
| Idempotência nas operações com efeito | n/a | este pacote só lê/consulta (monta pacote a partir de buscas); não há operação com efeito — persistência é GCC-P04 | não aplicável; nenhuma rota de escrita no módulo (reproduzido nesta sessão) |
| Imagem mínima e versão pinada | não | não existe Dockerfile ainda — o código em si existe (`jit_package.py`), mas não foi empacotado | `test -f Dockerfile && echo encontrado \|\| echo "nao encontrado"` → `nao encontrado` (reproduzido nesta sessão) |
| Sem dependência de host | sim | por desenho, este pacote só chama o endpoint de GCC-P01 (sem dependência de host, confirmado em GCC-P01) e não importa nenhuma biblioteca de rede/processo própria — medido no baseline `ed4ca36` | `grep -rn "import socket\|import requests\|import httpx\|import subprocess\|import urllib" gencorpchat/jit_package.py` → vazio (reproduzido nesta sessão) |

## 4. Requisitos e aceite

**Inspeção de estado:** `test -f tests/test_gcc_p02_jit_sob_requisicao.py && echo existe || echo "nao existe"` → `existe` (reproduzido nesta sessão, baseline `ed4ca36`). O arquivo existe e os 14 testes nele passam (seção abaixo) — isto por si só não substitui a evidência por requisito, que segue na coluna "Comando de verificação" de cada linha.

Cada requisito abaixo tem evidência GREEN real nesta sessão: `pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → **14 passed**, contra o `StubEndpoint` (dublê da interface `_Endpoint` de `gencorpchat/http.py`, sem rede real) descrito no arquivo de teste.

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P02-R01 | Contexto de tarefa válido (`tipo` em enum fechado — proposta, contrato, reunião, suporte —, `descricao` não vazia, `entidades` opcional) gera pelo menos uma busca governada via GCC-P01 | válido → pacote com ≥1 item | passou; ref: `test_valid_task_context_generates_at_least_one_governed_search`, reproduzido nesta sessão (14 passed) | DP-001 |
| GCC-P02-R02 | Contexto de tarefa inválido (tipo fora do enum, descrição vazia) falha antes de qualquer busca | inválido → 422, nenhuma chamada a GCC-P01 | passou; ref: `test_invalid_task_context_fails_before_any_search` (4 casos parametrizados: tipo fora do enum, descrição vazia, descrição ausente, entidades não-lista), reproduzido nesta sessão (14 passed) | DP-001 |
| GCC-P02-R03 | Cada busca derivada herda o mesmo contexto de autenticação/tenant da requisição original, sem elevar nem reduzir clearance | válido | passou; ref: `test_derived_searches_inherit_unmodified_auth_context`, reproduzido nesta sessão (14 passed) | DP-001 |
| GCC-P02-R04 | Resultado de cada busca é categorizado em exatamente um dos cinco grupos (precedentes, contrato, decisão passada, risco, próximos passos) ou em "não categorizado" — nunca descartado em silêncio | desconhecido → grupo "não categorizado", nunca descartado | passou; ref: `test_uncategorizable_result_is_marked_not_discarded`, reproduzido nesta sessão (14 passed) | DP-001 |
| GCC-P02-R05 | Falha de uma busca individual: se GCC-P01 retorna 403 (negado por clearance), o grupo correspondente vem marcado como "negado (parcial)"; se retorna 503 (falha técnica), vem marcado como "indisponível". Em nenhum dos dois casos o pacote inteiro é derrubado — os demais grupos são entregues | negado (parcial) [403] ou indisponível [503] → 200 com o grupo marcado conforme o caso, nunca 503 geral | passou; ref: `test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel` e `test_endpoint_exception_marks_that_group_indisponivel_not_whole_package` (exceção não tratada do endpoint também cai em "indisponível", não derruba o pacote), reproduzido nesta sessão (14 passed) | DP-001 |
| GCC-P02-R06 | Toda citação do pacote final é rastreável até a resposta original de GCC-P01 que a originou, sem nova síntese que perca a citação | válido | passou; ref: `test_package_citations_trace_back_to_originating_gcc_p01_response`, reproduzido nesta sessão (14 passed) | DP-001 |

Testes adicionais, além dos seis requisitos formais (mesma suíte, mesma rodada GREEN): `test_all_searches_denied_yields_whole_package_denied` (R05 levado ao limite — todas as buscas negadas → pacote inteiro `{"state": "negado", "error": "MIND_CHAT_DENIED"}`, nunca inferido por junção parcial); `test_all_searches_empty_yields_vazio_groups_never_inflated` (estado "vazio" da seção 5, nunca confundido com conteúdo real); `test_entidades_empty_list_is_valid_and_generates_only_fixed_group_searches` (estado "zero" da seção 5); `test_each_derived_search_gets_distinct_traceable_request_id` (cada sub-busca tem `request_id` distinto e rastreável, prefixado pelo `request_id` original).

## 5. Estados e regras de falha

- ausente: contexto de tarefa sem o campo `descricao` (obrigatório) → 422, nenhuma busca disparada
- inválido (descrição vazia): contexto de tarefa com `descricao: ""` (campo presente, mas vazio) → 422, nenhuma busca disparada — estado distinto de "ausente" (campo não presente); R02 já previa este caso no requisito, mas esta seção não o enumerava separadamente (achado do parecer de homologação rasa, hash `3de8a32bc958`, 2026-11-21)
- desconhecido: resultado de uma busca individual não se encaixa claramente em nenhum dos cinco grupos do documento-fonte → categorizado como "não categorizado", nunca descartado em silêncio (R04)
- inválido: `tipo` fora do enum fechado (proposta, contrato, reunião, suporte), ou `entidades` malformado (tipo errado, não lista) → 422, nenhuma busca disparada
- vazio: todas as buscas derivadas retornam zero resultado governado (não é erro, é ausência real de conhecimento) → pacote devolvido com todos os grupos vazios e marcados "sem conhecimento encontrado", nunca inflado com conteúdo não citável
- indisponível: uma ou mais buscas individuais falham por erro técnico (GCC-P01 responde 503) → pacote devolvido com os grupos disponíveis e os indisponíveis marcados explicitamente, nunca omitidos em silêncio
- negado (parcial): uma ou mais buscas derivadas são negadas por clearance (GCC-P01 responde 403) enquanto outras têm sucesso ou resultado vazio → pacote devolvido 200 com os grupos negados marcados explicitamente como negados (nunca como "indisponível" nem omitidos), demais grupos entregues normalmente — estado distinto de "negado" (abaixo, todas negadas) e de "indisponível" (falha técnica, não de autorização); faltava nesta enumeração (achado do parecer de homologação rasa, hash `3de8a32bc958`, 2026-11-21; R05 já previa "falha individual 403/503" sem distinguir os dois casos)
- negado: GCC-P01 nega por clearance em **todas** as buscas derivadas → pacote inteiro negado, mesmo código de erro repassado, sem inferir conteúdo do que foi negado
- zero: contexto de tarefa com `entidades: []` (lista vazia, não ausente) é válido — zero entidades conhecidas ainda gera a busca derivada do `tipo`/`descricao`, só sem filtro adicional por entidade

Concorrência: as N buscas derivadas de um único contexto de tarefa podem ser feitas em paralelo ou em série — decisão técnica a tomar na construção, sem efeito no contrato (seção 4); nenhuma delas pode compartilhar estado mutável entre si. Rollback: não se aplica — nenhum código existe para reverter.

## 6. Cenários RED → GREEN

Todos os cenários abaixo têm evidência GREEN real nesta sessão (`pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → 14 passed, baseline `ed4ca36`):

| ID | Cenário/ameaça | Dado e ação | Asserção exata no RED | Evidência GREEN |
|---|---|---|---|---|
| GCC-P02-C01 | Contexto de tarefa completo, caminho feliz | contexto válido (`tipo="proposta"`, `descricao` não vazia, `entidades=[]`), `builder.build(...)` | pacote com os cinco grupos fixos presentes, pelo menos uma busca disparada | passou; ref: `test_valid_task_context_generates_at_least_one_governed_search`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C02 | Contexto de tarefa inválido em quatro formas distintas | tipo fora do enum / descrição vazia ou ausente / `entidades` não-lista, `builder.build(...)` | `InvalidTaskContext` levantada, zero chamadas ao endpoint | passou; ref: `test_invalid_task_context_fails_before_any_search` (4 casos parametrizados), reproduzido nesta sessão (14 passed) |
| GCC-P02-C03 | Vazamento de clearance entre buscas derivadas | `request_context={"tenant_id": "acme", "clearance": "confidencial"}`, `builder.build(...)` | toda sub-busca recebe exatamente o mesmo `request_context`, sem alteração | passou; ref: `test_derived_searches_inherit_unmodified_auth_context`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C04 | Resultado que não se encaixa em nenhum grupo fixo é descartado em silêncio | entidade conhecida (`entidades=["Fornecedor X"]`) cuja busca derivada não pertence a nenhum dos cinco grupos, `builder.build(...)` | resultado aparece em `uncategorized`, nunca descartado | passou; ref: `test_uncategorizable_result_is_marked_not_discarded`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C05 | Uma busca derivada falhando derruba o pacote inteiro | grupo "precedentes" responde 403, grupo "risco" responde 503, demais respondem 200, `builder.build(...)` | grupo "precedentes" = `negado (parcial)`, grupo "risco" = `indisponivel`, demais grupos = `ok`, pacote inteiro não é derrubado | passou; ref: `test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C06 | Negação total inferida como conteúdo parcial | todas as buscas derivadas respondem 403, `builder.build(...)` | pacote inteiro `{"state": "negado", "error": "MIND_CHAT_DENIED"}`, sem inferência de conteúdo negado | passou; ref: `test_all_searches_denied_yields_whole_package_denied`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C07 | Ausência real de conhecimento inflada como conteúdo | todas as buscas derivadas respondem 200 com `citations=[]` (estado "empty"), `builder.build(...)` | todos os cinco grupos fixos marcados "vazio", `items=[]`, nunca inflado | passou; ref: `test_all_searches_empty_yields_vazio_groups_never_inflated`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C08 | Citação perdida por nova síntese | contexto válido com citação real em cada resposta (`doc-7 p.3`), `builder.build(...)` | toda citação em todo item de todo grupo rastreia de volta à citação original da resposta de GCC-P01 | passou; ref: `test_package_citations_trace_back_to_originating_gcc_p01_response`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C09 | Lista de entidades vazia tratada como ausente | `entidades=[]` (lista vazia, não ausente), `builder.build(...)` | exatamente 5 chamadas ao endpoint (uma por grupo fixo), `uncategorized=[]` | passou; ref: `test_entidades_empty_list_is_valid_and_generates_only_fixed_group_searches`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C10 | Exceção não tratada de uma busca derruba o pacote inteiro | endpoint levanta `RuntimeError` para a busca do grupo "contrato", `builder.build(...)` | grupo "contrato" = `indisponivel`, demais grupos seguem `ok`, exceção não propaga | passou; ref: `test_endpoint_exception_marks_that_group_indisponivel_not_whole_package`, reproduzido nesta sessão (14 passed) |
| GCC-P02-C11 | Sub-buscas com `request_id` colidente, perdendo rastreabilidade | contexto válido, `request_id="req-1"`, `builder.build(...)` | todo `request_id` de sub-busca é distinto e prefixado por `req-1` | passou; ref: `test_each_derived_search_gets_distinct_traceable_request_id`, reproduzido nesta sessão (14 passed) |

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Escopar este pacote só à montagem sob requisição explícita, sem o disparo automático por evento de abertura de tarefa | DP-004 | Investigação de 2026-11-21 (seção 1) não encontrou nenhum mecanismo de evento real no ecossistema Gen\*; especificar o disparo automático agora exigiria inventar um sistema inexistente, violando a regra de nunca apresentar arquitetura planejada como implementação comprovada. Correção de atribuição (parecer de homologação rasa, hash `3de8a32bc958`, 2026-11-21): a decisão formal de adiar é da [`DP-004`](../decisoes/DP-004-disparo-automatico-jit-adiado.md), não da DP-002 (que só decide visão completa com construção fatiada) |

## 8. Licenciamento, perfil e seat

Não se aplica: pela mesma razão de GCC-P01 — DP-003 decide que Gen-MindChat não tem modelo comercial próprio; perfil/seat é decidido antes da chamada chegar a este pacote.

## 9. Segurança, privacidade e tenancy

Threat model previsto, não medido (pacote ainda não construído): vazamento de clearance entre buscas derivadas — mitigação prevista é herdar o mesmo contexto de autenticação da requisição original para cada busca (R03), nunca elevar; inferência de conteúdo negado via agregação de múltiplas buscas parciais — a verificar na construção se o agrupamento em grupos pode, por si, revelar algo que uma busca individual negaria; registrado como risco a medir, não descartado aqui. Não medido: tudo — não há código.

## 10. UI/UX (obrigatório se Tipo = UI)

Não se aplica: Tipo = Serviço, sem UI prevista neste pacote — a UI real do GenCorpChat é GCC-P05, bloqueada por consulta a especialistas.

## 11. Rastreabilidade e evidência

| Requisito | Spec | Código | RED | GREEN | Contrato | Integração | Deploy | Homologação |
|---|---|---|---|---|---|---|---|---|
| GCC-P02-R01 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::JITPackageBuilder.build`, `_derive_queries` | passou; ref: `tests/test_gcc_p02_jit_sob_requisicao.py` reproduzido falhando (`ModuleNotFoundError: No module named 'gencorpchat.jit_package'`) antes do código existir, nesta sessão | passou; ref: `test_valid_task_context_generates_at_least_one_governed_search`, reproduzido nesta sessão (14 passed) | provado; ref: reaproveita `_Endpoint`/`_validated_result` de `gencorpchat/http.py` sem alteração | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — nota: integração testada só contra `StubEndpoint` (dublê da interface `_Endpoint`), nenhuma composição real com o endpoint concreto de GenAKLmm em execução, mesma limitação já registrada em GCC-P01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |
| GCC-P02-R02 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::_validated_task_context` | passou; ref: mesmo commit `ed4ca36`, RED idêntico ao R01 | passou; ref: `test_invalid_task_context_fails_before_any_search` (4 casos parametrizados), reproduzido nesta sessão (14 passed) | provado; ref: `InvalidTaskContext(ValueError)` | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — mesma nota de limitação da linha GCC-P02-R01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |
| GCC-P02-R03 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::build` (passa `request_context` sem cópia nem alteração a cada `_run_single_search`) | passou; ref: mesmo commit `ed4ca36` | passou; ref: `test_derived_searches_inherit_unmodified_auth_context`, reproduzido nesta sessão (14 passed) | provado; ref: mesmo `request_context` em toda sub-chamada, verificado por igualdade no teste | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — mesma nota de limitação da linha GCC-P02-R01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |
| GCC-P02-R04 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::_record_outcome` (grupo `None` → `uncategorized`) | passou; ref: mesmo commit `ed4ca36` | passou; ref: `test_uncategorizable_result_is_marked_not_discarded`, reproduzido nesta sessão (14 passed) | provado; ref: nunca descarta, sempre categoriza ou marca não-categorizado | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — mesma nota de limitação da linha GCC-P02-R01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |
| GCC-P02-R05 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::_run_single_search`, `_merge_group_state` | passou; ref: mesmo commit `ed4ca36` | passou; ref: `test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel`, `test_endpoint_exception_marks_that_group_indisponivel_not_whole_package`, reproduzido nesta sessão (14 passed) | provado; ref: estados "negado (parcial)"/"indisponivel" isolados por grupo, seção 5 | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — mesma nota de limitação da linha GCC-P02-R01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |
| GCC-P02-R06 | provado; ref: seção 4 | provado; ref: `gencorpchat/jit_package.py::_record_outcome` (citações copiadas de `body.get("citations")`) | passou; ref: mesmo commit `ed4ca36` | passou; ref: `test_package_citations_trace_back_to_originating_gcc_p01_response`, reproduzido nesta sessão (14 passed) | provado; ref: citação nunca re-sintetizada | passou; ref: suíte completa, reproduzida nesta sessão (25 passed, 11 de GCC-P01 + 14 de GCC-P02) — mesma nota de limitação da linha GCC-P02-R01 | não iniciado; referência: — | pendente nova rodada de homologação rasa para o hash corrente desta spec |

Nenhuma lane de Integração contra GCC-P01 real (processo vivo, não dublê) ou de Deploy existe ainda — declarado explicitamente, não inventado. Suíte completa do repositório nesta sessão: `pytest` → **25 passed** (11 de GCC-P01 + 14 de GCC-P02).

## 12. Rollback e critério de saída

Reversão: não se aplica — nenhum código existe para reverter. Definição de pronto para avançar este pacote de "draft" para a fase RED, verificável por comando: (1) `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` reproduz o hash registrado no pedido de homologação vigente **e** esse pedido tem veredito `HOMOLOGAR` registrado; (2) o mesmo comando sobre `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` também reproduz hash com veredito `HOMOLOGAR` vigente (dependência bloqueante, cabeçalho). Comando sem coluna de verificação era o próprio achado do parecer de homologação rasa (hash `3de8a32bc958`, 2026-11-21); corrigido nesta revisão.

## 13. Decisões abertas

- Mecanismo de disparo automático por evento de abertura de tarefa — **decidido**: adiado ([DP-004](../decisoes/DP-004-disparo-automatico-jit-adiado.md), 2026-11-21). Este pacote cobre só a chamada explícita (seções 1–2); nenhuma infraestrutura de evento é construída agora.
- Formato de entrega final por canal (e-mail, proposta, slide, checklist — "Passo 5" do documento-fonte) — fora de escopo deste pacote; candidato a revisão futura ou a GCC-P05 (UI/UX), a decidir.
- Risco de inferência por agregação entre grupos (seção 9) — não investigado; candidato a consulta ao especialista de segurança antes da construção.
- Pedido formal de homologação rasa desta spec (estado draft) — **feito**, três rodadas: (1) hash `3de8a32bc958` → **RETER**; (2) hash `d9ad65b46e23` → **RETER**; (3) hash `f3be7387f53d` → **RETER** — achados corrigidos em cada rodada, ver histórico nas revisões anteriores deste arquivo.
- **Construção real (2026-11-27):** pacote implementado via TDD na worktree de build (`feature/gencorpchat-v0.1.0`, commit `ed4ca36`, "feat: add GCC-P02 JIT package synthesis over GCC-P01 endpoint"). RED escrito primeiro (`tests/test_gcc_p02_jit_sob_requisicao.py`, confirmado falhando com `ModuleNotFoundError` antes do código existir), depois `gencorpchat/jit_package.py` implementado até GREEN: 14/14 testes novos, 25/25 na suíte completa do repositório. Grafo reconstruído contra esta worktree: 7 arquivos, 70 nós, 458 arestas, 24 fluxos, 5 comunidades. Esta revisão da spec (estado `draft` → `integrada`) atualiza cabeçalho, tabela de prontidão para container (seção 3), requisitos (seção 4), cenários (seção 6) e rastreabilidade (seção 11) para citar essa evidência real, sem inventar nada além do que foi reproduzido nesta sessão.
- **Pendente:** nova rodada de homologação (rasa, e desta vez também passível de homologação profunda já que há código real) para o hash desta revisão — a submeter via agent-bridge à sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`), citando o commit `ed4ca36` e os 25 testes passando como evidência.
