# Pedido de homologação (rodada 5) — spec GCC-P04-hitl-e-persistencia-de-volta

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`
**Data:** 2026-11-24
**Hash do conteúdo:** `4bc9a26b077f`.

## O que mudou desde a rodada 4

Rodada 4 (hash `b110a50c68fb`) → **RETER**, três achados:

1. Linha 34 ainda chamava os estados de entrega de "estados da decisão HITL" — corrigido: a célula agora rotula explicitamente "campo de **estado de entrega** — não confundir com o desfecho da decisão humana (R03)".
2. Inconsistência `negada-por-autorização` (linhas 34/109) vs. `negada-pela-autorização` (R07/DP-009) — corrigido: todas as ocorrências agora usam `negada-pela-autorização`.
3. Linha 43 ("Um processo por responsabilidade") ainda usava um grep de classes/funções como se verificasse processo — corrigido: a célula agora deixa explícito que o comando mede coesão do módulo, não topologia de deployment (mesma distinção já aplicada em GCC-P03 na rodada anterior).

## Escopo

Checagem de coerência terminológica (achados 1/2) e checagem 3 (gates com comando, achado 3), reaplicadas.

## Evidências entregues

`lint_spec.py` → OK. Hash: `4bc9a26b077f`. `grep -rn "negada-por-autorização\|negada-pela-autorização"` reproduzido nesta sessão: só `negada-pela-autorização` aparece agora, em todas as ocorrências.

## Dependências declaradas

Sem mudança — GCC-P01 satisfeita; GenAKLmm sem rota pública (DP-005); aceite formal do owner para `DP-009` ainda pendente.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
