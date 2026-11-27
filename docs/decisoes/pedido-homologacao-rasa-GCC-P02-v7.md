# Pedido de homologação (reenvio 6 — primeira construção real) — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec + primeira evidência de código real; não é homologação profunda)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-27
**Hash do conteúdo:** `1ad3f9d2abd5` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Sucede `pedido-homologacao-rasa-GCC-P02-v6.md` (hash `80b770fd6b17`, veredito **HOMOLOGAR**, dependência GCC-P01 então satisfeita).

## O que mudou desde o último HOMOLOGAR

Até `v6` esta spec estava em estado `draft`: os seis requisitos (GCC-P02-R01..R06) eram só especificação, sem nenhum código. Nesta sessão o pacote foi **construído de verdade** via TDD:

1. RED escrito primeiro: `tests/test_gcc_p02_jit_sob_requisicao.py` (14 testes), reproduzido falhando com `ModuleNotFoundError: No module named 'gencorpchat.jit_package'` antes de qualquer implementação.
2. GREEN: `gencorpchat/jit_package.py` implementado (`JITPackageBuilder`, `InvalidTaskContext`, helpers de derivação/categorização). `pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → **14 passed**. Suíte completa do repositório: `pytest` → **25 passed** (11 de GCC-P01 + 14 de GCC-P02).
3. Commit no branch local (nunca publicado): `ed4ca36` ("feat: add GCC-P02 JIT package synthesis over GCC-P01 endpoint").
4. Grafo de código reconstruído contra esta worktree: 7 arquivos, 70 nós, 458 arestas, 24 fluxos, 5 comunidades.
5. Todos os greps de prontidão-para-container da seção 3 rodados de novo contra o código real, confirmando cada predição da tabela (sem resultado inventado).

A spec mudou de estado `draft` → `integrada`: cabeçalho, tabela de prontidão para container (seção 3), requisitos (seção 4), cenários (seção 6, agora GCC-P02-C01..C11 com evidência GREEN real) e matriz de rastreabilidade (seção 11, lanes Spec/Código/RED/GREEN/Contrato/Integração todas preenchidas) foram reescritos para citar essa evidência, não mais "PENDENTE"/"não aplicável (draft)".

## Limitação declarada (não escondida)

A lane "Integração" da matriz de rastreabilidade (seção 11) está preenchida com `passou; ref: suíte completa (25 passed)`, seguindo a mesma convenção já aceita nas rodadas de GCC-P01 para a maioria dos requisitos — mas com nota explícita: os 14 testes de GCC-P02 rodam contra um `StubEndpoint` (dublê manual da interface `_Endpoint` de `gencorpchat/http.py`), nunca contra o endpoint concreto real de GenAKLmm (`ContextBroker`/`build_mind_chat_endpoint`) em execução. Nenhuma composição real ponta a ponta foi testada para este pacote — mesma limitação estrutural já registrada em GCC-P01 para o resolver de identidade GenCore.

## Escopo

Checagem completa: requisitos testáveis (agora com evidência GREEN real, não mais planejada), coerência documental, e a mudança de estado `draft` → `integrada` em si — incluindo se a limitação acima foi declarada com honestidade suficiente para justificar `integrada` em vez de exigir composição real primeiro.

## Evidências entregues

- `pytest tests/test_gcc_p02_jit_sob_requisicao.py -v` → 14 passed (reproduzível a partir do commit `ed4ca36`).
- `pytest` (suíte completa) → 25 passed.
- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → OK.
- Hash reproduzido: `1ad3f9d2abd5`.
- Greps de prontidão-para-container da seção 3, todos reproduzidos contra `gencorpchat/jit_package.py` no commit `ed4ca36`.

## Dependências declaradas

GCC-P01 — satisfeita (sem mudança desde `v6`): HOMOLOGAR para o hash `38c993bfb035`, fix de Content-Type (`dc6b3fc`) reverificado no código.

## O que NÃO foi medido

Nenhum teste de integração contra o endpoint concreto real de GenAKLmm (só `StubEndpoint`); nenhum teste de concorrência real entre as N buscas derivadas (seção 5 declara decisão de paralelismo como "a tomar na construção", ainda não resolvida); nenhum teste do risco de inferência por agregação entre grupos (seção 9, ainda não investigado); nenhum container/Dockerfile.

## Critério (pacote)

Primeira construção — não há rodada de homologação profunda anterior para comparar. Critério de saída desta rodada rasa: hash reproduz (`1ad3f9d2abd5`), `lint_spec.py` OK, e os 14 testes + suíte completa (25 testes) são reproduzíveis a partir do commit `ed4ca36` citado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
