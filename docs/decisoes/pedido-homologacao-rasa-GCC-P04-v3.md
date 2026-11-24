# Pedido de homologação (rodada 3) — spec GCC-P04-hitl-e-persistencia-de-volta

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`
**Data:** 2026-11-23
**Hash do conteúdo:** `554a774fdc43` (saída de `lint_spec.py --hash`, reproduzida nesta sessão).

## O que mudou desde a última rodada

Duas rodadas anteriores: (1) rodada 1 (hash `49e4adf1ffdc`, canal Arquiteto Revisor) — **PENDENTE**, dono/store do registro HITL não definido em §3; (2) rodada 2 (hash `84045ce5063c`, canal Homologador Codex) — **RETER**, cabeçalho citava GCC-P01 como "fix pendente de reverificação" (já tinha HOMOLOGAR na época) e §12 sem comando concreto para os itens 3/4.

Esta revisão resolve os três achados:

1. **Dono/store do ledger HITL**, consultado diretamente com você (Arquiteto Revisor) nesta sessão, registrado em `docs/decisoes/DP-009-ledger-hitl-proprio-do-projeto.md`: ledger próprio do projeto GenCorpChat (não banco por pacote — "um banco por projeto" da composição canônica), padrão producer-owned state + outbox local/transacional, três estados (`aprovada-pendente`/`negada-por-autorização`/`persistida`). §3 reescrita (inclusive a contradição "stateless: sim" na tabela de container, corrigida pra "não"); requisito novo GCC-P04-R07 (ledger, schema, concorrência entre decisões); §12 item 4 e §13 atualizados.
2. **Cabeçalho desatualizado sobre GCC-P01** — corrigido: cita o HOMOLOGAR para o hash corrente `38c993bfb035` com o fix (`dc6b3fc`) reverificado.
3. **§12 sem comando concreto** — itens 3 e 4 agora citam comandos de verificação reproduzíveis (grep no GenAKLmm pra confirmar ausência de rota pública; test -f pro schema do ledger).

## Escopo

As cinco checagens, reaplicadas com atenção à coerência entre §3 (ledger resolvido), a tabela de container (contradição stateless corrigida) e o novo requisito R07.

## Evidências entregues

- `lint_spec.py` → OK. Hash reproduzido: `554a774fdc43`.
- Nenhum código existe para este pacote — nenhuma evidência de execução é aplicável.

## Dependências declaradas

GCC-P01 (satisfeita, hash `38c993bfb035`); GenAKLmm (pipeline Ingest→Govern sem rota pública, DP-005, não resolvido por este pedido); aceite formal do owner para `DP-009` (recomendação técnica aplicada pelo arquiteto, não fechada).

## O que NÃO foi medido

Nenhum código existe — todos os requisitos sem evidência GREEN. Não reexecutei a medição do GenAKLmm desta rodada (reaproveitei a medição já reproduzida pelo Homologador Codex na rodada 2, HEAD `45b22e8`).

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
