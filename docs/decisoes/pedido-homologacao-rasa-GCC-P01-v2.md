# Pedido de homologação (reenvio) — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`), mesmo par fixado pelo owner via agent-bridge em 2026-11-21 (`docs/decisoes/pedido-homologacao-rasa-GCC-P01.md`)
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `5d33ebfd2152` (saída de `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, reproduzida nesta sessão). Supersede o pedido anterior — **não reaproveitar** o veredito de `a5c10fe2c8f8`.

## Relação com o pedido anterior

Este pedido **substitui** `docs/decisoes/pedido-homologacao-rasa-GCC-P01.md` (hash `a5c10fe2c8f8`, veredito **RETER** do mesmo homologador). A correção foi aplicada no commit `5256b7f` ("docs(gcc-p01): corrige RETER e confirma contratos GenAKLmm/GenLLMGwy") e mudou o conteúdo da spec, gerando o novo hash acima — por isso é um pedido novo, não uma reafirmação do anterior.

Achados do RETER endereçados nesta correção:
- Seção 5 (estados e regras de falha) não enumerava "corrompido" (`environ` não `Mapping`), "ausente (stream)", "leitura curta" e "JSON com raiz errada" — adicionados.
- Tabela "Pronto para container" (seção 3) tinha linhas sem comando de verificação reproduzível — todas as linhas passaram a ter comando.
- Dependência GenAKLmm estava registrada como só em branch não mesclada; achado independente desta sessão: `build_mind_chat_endpoint` foi mesclado na `main` do GenAKLmm no commit `40ce7464b970eb6d6b6cc48113d3e8349bd22504` — corrigido.
- Nomenclatura do contrato GenLLMGwy estava errada (`GenLLMGwyClient` tratado como artefato do GenLLMGwy; na verdade é adaptador consumidor dentro do próprio GenAKLmm) — corrigido.

Achado do RETER **não** corrigido nesta rodada, declarado explicitamente na própria spec (seção 13, última linha): ausência de teste dedicado para os quatro estados de fail-closed listados acima (comportamento existe no código, lido linha a linha, mas sem teste próprio). Não é uma correção de texto de spec — é lacuna de código/teste, fora do papel do arquiteto; registrado como candidato a requisito futuro (`GCC-P01-R10`), não escrito como requisito formal aqui.

## Escopo

As cinco checagens da homologação rasa (`references/homologacao.md`), reaplicadas ao conteúdo corrigido:
1. Coerência com ADRs, invariantes e glossário do GenMCE citados na spec.
2. Requisitos (GCC-P01-R01..R09) testáveis.
3. Todo gate tem comando de verificação reproduzível.
4. Estados (seção 5) enumerados sem lacuna.
5. Decisões derivadas (seção 7) citam origem (DP-nnn) e análise.

Fora de escopo: julgar o mérito da dependência GenCore ainda não confirmada (seção 13), e homologação profunda do código em si — essa já existe e tem veredito **HOMOLOGAR** registrado (`docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`, SHA `e1b1f62d...`, 2026-11-02); este pedido não a reabre, porque o código não mudou desde então (só a spec).

## Evidências entregues

- Lint estrutural, reproduzido nesta sessão: `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → `OK: sem violações estruturais (o lint não julga semântica nem autentica aprovação)`, exit 0.
- Grafo de código reconstruído nesta sessão sobre um worktree isolado e descartável (`git worktree add --detach <scratchpad>/gcc-feature-inspect feature/gencorpchat-v0.1.0`, SHA `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`, removido ao final): 5 arquivos, 36 nós, 230 arestas — confirma que o código referenciado pela spec existe e bate com a estrutura descrita.
- Suíte de testes, reproduzida nesta sessão no mesmo worktree isolado: `python3 -m pytest -q` → `10 passed`.
- Histórico git do pacote: commits `014a620` (spec original), `bba90e9` (pedido anterior), `5256b7f` (correção pós-RETER), árvore `main` limpa.

## Dependências declaradas

| Dependência | Contrato citado | Estado |
|---|---|---|
| GenCore | resolver `authenticated_input_resolver` | não confirmado no repositório do GenCore (mesmo estado do pedido anterior; sem mudança) |
| GenLLMGwy | OpenAPI v1 (`GenLLMGwy/docs/genllmgwy/openapi-v1-baseline.json`) | confirmado no repositório de origem; `GenLLMGwyClient`/`GenLLMGwyHTTPTransport` são adaptadores dentro do GenAKLmm, não artefato publicado pelo GenLLMGwy sob esse nome (correção desta rodada) |
| GenAKLmm | `ContextBroker` / `build_mind_chat_endpoint` | confirmado — mesclado na `main` do GenAKLmm, commit `40ce7464b970eb6d6b6cc48113d3e8349bd22504`, 2026-11-20 (atualização desde o pedido anterior, que só via branch não mesclada) |

## O que NÃO foi medido

- O contrato GenCore (`IdentityResolver`/`AuthorizationResolver`) não foi confirmado nesta rodada — mesmo gap do pedido anterior.
- Cobertura de teste para os quatro estados de fail-closed listados acima ("Relação com o pedido anterior") — comportamento existe no código, sem teste dedicado.
- `schema_version` não é validado pelo host (`gencorpchat/http.py`) — gap já declarado na própria spec (seção 3), sem mudança nesta rodada.
- Não há rota de health/readiness, Dockerfile, nem configuração de segredos — mesmo estado do pedido anterior.
- A branch `feature/gencorpchat-v0.1.0` continua nunca publicada em remoto.

## Critério (pacote)

Não se aplica neste pedido — é homologação **rasa de spec**, não profunda de pacote (a profunda já existe, 2026-11-02, e não é reaberta porque o código não mudou).

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado, enviado de volta via agent-bridge à sessão desta arquitetura (`fcf8d672-dcbb-4aae-a5ae-00ff26a12759`), par fixado com Codex · Homologador CODEX (`01a1f313-7508-79a2-a398-064851e77732`).
