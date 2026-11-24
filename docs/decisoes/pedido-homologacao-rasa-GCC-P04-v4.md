# Pedido de homologação (rodada 4) — spec GCC-P04-hitl-e-persistencia-de-volta

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`
**Data:** 2026-11-23
**Hash do conteúdo:** `b110a50c68fb`.

## O que mudou

Achado da rodada 3: R07 confundia desfecho da decisão humana (4 valores: validada/corrigida/rejeitada/classificada, de R03) com estado de entrega ao GenAKLmm (3 valores), num enum só que não cobria `rejeitada` nem distinguia claramente `corrigida`/`classificada`. Corrigido: R07 agora declara dois campos independentes — desfecho da decisão (sempre um dos quatro) e estado de entrega (só quando o desfecho produz claim a persistir: `validada`/`corrigida`/`classificada` — nunca `rejeitada`, que é terminal por R06). R05 e §3 atualizados para o mesmo vocabulário. Achado de bookkeeping também corrigido: §11 citava "seis requisitos" com R07 já existindo.

## Escopo

Checagem 2 (requisitos testáveis) e 4 (estados sem lacuna) reaplicadas ao schema corrigido de R07; demais checagens sem mudança desde a rodada 3.

## Evidências entregues

`lint_spec.py` → OK. Hash: `b110a50c68fb`.

## Dependências declaradas

Sem mudança desde a rodada 3 — GCC-P01 satisfeita; GenAKLmm sem rota pública (DP-005); aceite formal do owner para `DP-009` ainda pendente (recomendação técnica aplicada, não fechada).

## O que NÃO foi medido

Mesmo das rodadas anteriores.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
