# Pedido de homologação — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `GenCorpChat-arquiteto`, agent-bridge `3cc0c436`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313`), par fixado pelo owner via agent-bridge em 2026-11-21
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `a5c10fe2c8f8` (saída de `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`). O veredito vale só para este conteúdo exato; qualquer mudança no texto invalida e exige novo pedido com novo hash.

## Escopo

As cinco checagens da homologação rasa (`references/homologacao.md`):
1. Coerência com ADRs, invariantes e glossário do GenMCE citados na spec.
2. Requisitos (GCC-P01-R01..R09) testáveis.
3. Todo gate tem comando de verificação reproduzível.
4. Estados (seção 5: ausente/desconhecido/inválido/vazio/indisponível/negado/zero) enumerados sem lacuna.
5. Decisões derivadas (seção 7) citam origem (DP-nnn) e análise.

Fora de escopo: julgar o mérito das três dependências externas ainda não confirmadas (GenCore, GenLLMGwy, GenAKLmm — seção 13), e homologação profunda do código em si (isso é item separado, ainda pendente, sobre a branch `feature/gencorpchat-v0.1.0`).

## Evidências entregues

- Lint estrutural, reproduzível agora: `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → `OK: sem violações estruturais (o lint não julga semântica nem autentica aprovação)`, exit 0.
- Suíte de testes da branch com o código real (não reexecutada nesta rodada; evidência da sessão de 2026-11-19): `git worktree add --detach /tmp/gcc_verify_p01 feature/gencorpchat-v0.1.0` (SHA `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`) → `python3 -m pytest -q` → `10 passed`.
- `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` (homologação anterior de 2026-11-02, citada pela spec, não a mesma homologação pedida aqui).
- Histórico git do pacote: commits `48a814f` (fonte + decisões DP-001..003) e `014a620` (correção dos documentos de domínio + criação da spec GCC-P01), ambos em `main`, árvore limpa.

## Dependências declaradas

| Dependência | Contrato citado | Estado |
|---|---|---|
| GenCore | resolver `authenticated_input_resolver` | não confirmado no repositório do GenCore |
| GenLLMGwy | `GenLLMGwyClient` | não confirmado no repositório do GenLLMGwy |
| GenAKLmm | `ContextBroker` / `build_mind_chat_endpoint`, release 0.1.0 | parcialmente confirmado — `integracoes/mind_chat/` existe no SHA `0a34d8d`, mas só na branch não mesclada `codex/genakl-v010-integration-audit`, não em `main` |

Nenhuma delas foi verificada nesta rodada de pedido — é exatamente o que a seção "O que NÃO foi medido" declara.

## O que NÃO foi medido

- Os três contratos de dependência não foram confirmados nos repositórios de origem (GenCore, GenLLMGwy, GenAKLmm) nesta rodada.
- A suíte de 10 testes não foi reexecutada nesta rodada especificamente para este pedido (ref. é a medição de 2026-11-19).
- `schema_version` não é validado pelo host (`gencorpchat/http.py`) — gap já declarado na própria spec (seção 3, linha "Contrato versionado").
- Não há rota de health/readiness, Dockerfile, nem configuração de segredos — já declarados "não" no checklist "Pronto para container" (seção 3).
- A branch `feature/gencorpchat-v0.1.0` nunca foi publicada em remoto.

## Critério (pacote)

Não se aplica neste pedido — é homologação **rasa de spec**, não profunda de pacote.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado, enviado de volta via agent-bridge ao par `3cc0c436 (claude) <-> Codex · Homologador CODEX (01a1f313)`.
