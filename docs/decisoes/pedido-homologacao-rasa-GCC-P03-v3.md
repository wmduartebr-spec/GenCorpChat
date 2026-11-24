# Pedido de homologação (rodada 3) — spec GCC-P03-quatro-fontes-de-informacao-nova

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md`
**Data:** 2026-11-23
**Hash do conteúdo:** `28c8ed2a4190` (saída de `lint_spec.py --hash`, reproduzida nesta sessão).

## O que mudou desde a última rodada

Duas rodadas anteriores encontraram dois achados distintos: (1) rodada 1 (hash `ae8853b83015`, canal Arquiteto Revisor) — **PENDENTE**, §3 contradizia a si mesma sobre GenCore0 ("não se aplica diretamente" vs. dono da custódia de segredo); (2) rodada 2 (hash `3a477ae0bf3d`, canal Homologador Codex) — **RETER**, gate "Um processo por responsabilidade" sem comando concreto.

Esta revisão resolve os dois:

1. **Decisão de arquitetura da referência de segredo do GenCore0**, consultada diretamente com você (Arquiteto Revisor) nesta sessão: GCC-P03 segue o mesmo padrão de GCC-P01 (porta estreita injetada pela composição, nunca consumo direto do vault), com a diferença de que o segredo do HMAC é resolvido **just-in-time** (não por header, não cacheado sem TTL do contrato do vault), fail-closed, comparação em tempo constante, nunca em log/erro. §3, tabela de custódia e R05 atualizados; critério de saída (§12, item 5) agora exige o adapter real, não só a decisão de padrão.
2. **Gate "Um processo por responsabilidade"** reescrito: declarado explicitamente `PENDENTE` (decisão de granularidade de deployment, não de especificação) com comando de verificação nomeado para as duas opções possíveis, em vez de "a definir na fase RED" sem comando.

## Escopo

As cinco checagens, reaplicadas com atenção à coerência entre §3 (nova resolução) e R05 (requisito atualizado), e ao gate de container corrigido.

## Evidências entregues

- `lint_spec.py` → OK. Hash reproduzido: `28c8ed2a4190`.
- Nenhum código existe para este pacote — nenhuma evidência de execução é aplicável.

## Dependências declaradas

GCC-P01 (satisfeita); ADR de avaliação OSS para biblioteca de crawling/HTTP/webhook (ainda não escrita); adapter real do GenCore0 que implementa a porta de resolução de segredo (decisão de padrão resolvida, implementação ainda não existe — §12 item 5 exige o adapter de verdade, não só a decisão).

## O que NÃO foi medido

Nenhum código existe — todos os requisitos sem evidência GREEN. Não medi se um adapter de produção do GenCore0 para essa porta já existe ou está em construção em outro projeto.

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
