# Pedido de homologação (reenvio 2) — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `f3be7387f53d` (saída de `lint_spec.py --hash`, reproduzida nesta sessão; inclui a atualização de referência ao hash corrente de GCC-P01 no cabeçalho). Substitui `pedido-homologacao-rasa-GCC-P02-v2.md` (hash `d9ad65b46e23`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P02-d9ad65b46e23-2026-11-21.md`).

## O que mudou desde o RETER

1. **Comandos não invocáveis (achado 1) — corrigido.** Cada célula de requisito (§4, R01–R06) agora cita primeiro um comando **invocável hoje** (`test -f tests/test_gcc_p02_jit_sob_requisicao.py && echo existe || echo "nao existe (draft)"` — testado nesta sessão, retorna `nao existe (draft)`), e só depois o nome do teste planejado para a fase RED, explicitamente marcado como não invocável ainda.
2. **R05 contradizia a seção 5 (achado 2) — corrigido.** R05 agora distingue os dois casos explicitamente: 403 (negado por clearance) → estado "negado (parcial)"; 503 (falha técnica) → estado "indisponível". Texto anterior agrupava os dois como "indisponível", contradizendo a seção 5.

## Escopo

As cinco checagens, reaplicadas: requisitos agora têm comando invocável hoje + teste planejado; R05 e seção 5 batem exatamente.

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → OK.
- Hash reproduzido: `f3be7387f53d`.
- Comando comum testado nesta sessão: `test -f tests/test_gcc_p02_jit_sob_requisicao.py && echo existe || echo "nao existe (draft)"` → saída real `nao existe (draft)`.

## Dependências declaradas

GCC-P01 segue bloqueante — hash corrente `b9c1a8c31271` (ver `pedido-homologacao-rasa-GCC-P01-v4.md`, enviado no mesmo ciclo), ainda sem veredito HOMOLOGAR.

## O que NÃO foi medido

Mesmo do pedido anterior — sem código, sem execução de runtime.

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
