# Pedido de homologação (reenvio 7 — resposta ao RETER) — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec + correção de código real, resposta a RETER)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-27
**Hash do conteúdo:** `e4c524be8e35` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Sucede `pedido-homologacao-rasa-GCC-P02-v7.md` (hash `1ad3f9d2abd5`, veredito **RETER**, parecer em `/Users/wduarte/Downloads/pareceres-gen/GCC-P02-v7-6f8cf17.md`).

## O que mudou em resposta ao RETER

O parecer de `v7` encontrou três achados de código reais (não só documentais) sobre o commit `ed4ca36`, mais três achados documentais/de escopo. Todos corrigidos:

**Código (TDD, novo commit `3720d07`, pai `ed4ca36`, branch local `feature/gencorpchat-v0.1.0`):**
1. **ALTO** — busca de entidade (grupo `None`) negada/indisponível desaparecia por completo de `uncategorized`. Reproduzido falhando antes do fix (`test_entity_search_failure_is_visible_not_silently_discarded`), corrigido em `_record_outcome`: toda entrada de `uncategorized` agora carrega seu próprio `state`.
2. **MÉDIO** — agregação do estado global `"negado"` olhava só os cinco grupos fixos + `uncategorized` vazio, driblável por uma busca de entidade "indisponível". Reproduzido falhando (`test_mixed_denied_and_unavailable_does_not_yield_whole_package_denied`), corrigido: `build()` agora agrega sobre o estado de **toda** busca realizada (`estados_das_buscas`), só retorna `"negado"` quando 100% são `"negado (parcial)"`.
3. **MÉDIO** — `tipo` não-string levantava `TypeError` cru (membership em `frozenset` com valor não-hashable). Reproduzido falhando (`test_non_string_tipo_raises_invalid_task_context_not_typeerror`), corrigido validando `isinstance(tipo, str)` antes do teste de pertencimento.

`pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → **17 passed** (14 anteriores + 3 novos testes de regressão, um por achado). Suíte completa: `pytest` → **28 passed**.

**Spec (mesmo pedido, hash `e4c524be8e35`):**
4. **MÉDIO** — lane "Integração" alegava "passou" citando só a suíte completa contra `StubEndpoint`. Corrigido rebaixando **estado da spec de `integrada` para `green`** (seção cabeçalho e seção 11) — `green` não exige a lane Integração; a lane passa a dizer honestamente "não iniciado", sem inflar a evidência. Critério para voltar a `integrada` registrado na seção 12: exige composição real (não dublê) com o endpoint concreto de GenAKLmm.
5. **MÉDIO** — R02/seção 5 prometiam HTTP 422 sem adaptador HTTP existir para este pacote. Corrigido: seção 4 agora separa explicitamente o contrato de biblioteca testado (`InvalidTaskContext`) do comportamento HTTP 422 projetado para uma futura borda, ainda não implementada.
6. **Documental** — linguagem stale ("nenhum código existe", "draft → RED") nas seções 5/9/12, e a linha "Um processo por responsabilidade" da seção 3 usando contagem de classes/funções como prova de topologia de processo. Todas corrigidas — seção 3 agora declara "não" com a ressalva de que o grep mede só coesão de módulo, não topologia.

## Escopo

Resposta completa aos seis achados do parecer anterior — três correções de código com evidência GREEN nova, três correções documentais/de escopo de evidência.

## Evidências entregues

- `pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → 17 passed (reproduzível a partir do commit `3720d07`).
- RED reproduzido para os três achados de código antes do fix, isoladamente contra `ed4ca36` (os três testes novos falhavam exatamente como o parecer descreveu: `TypeError`, entrada ausente, `{"state": "negado"}` indevido).
- `pytest` (suíte completa) → 28 passed.
- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → OK.
- Hash reproduzido: `e4c524be8e35`.

## Dependências declaradas

GCC-P01 — sem mudança, satisfeita (HOMOLOGAR para `38c993bfb035`).

## O que NÃO foi medido

Mesma limitação declarada e agora refletida honestamente no estado da spec (`green`, não `integrada`): nenhum teste de integração contra o endpoint concreto real de GenAKLmm, só `StubEndpoint`. Nenhum teste de concorrência real (código é serial por desenho, documentado na seção 5). Risco de inferência por agregação entre grupos (seção 9) ainda não investigado. Nenhum container/Dockerfile.

## Critério (pacote)

Resposta a RETER — critério de saída desta rodada: os três achados de código reproduzidos como RED e corrigidos como GREEN (commit `3720d07`), lint OK, hash reproduz (`e4c524be8e35`), e a lane Integração não alega mais "passou" sem composição real.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
