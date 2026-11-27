# Pedido de homologação (rodada 4) — spec GCC-P05-ui-ux-completa

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P05-ui-ux-completa.md`
**Data:** 2026-11-26
**Hash do conteúdo:** `84f9de9ff2a8`.

## O que mudou desde a rodada 3

Rodada 3 (hash `2f051f30dfb3`) → **RETER**, dois achados:

1. **Ação "Classificar" ausente** — a captura aprovada do mockup só mostra Validar/Corrigir/Rejeitar; nenhuma linha desta spec especificava onde/como "Classificar" (GCC-P04-R03) aparece na UI. Corrigido: novo requisito **GCC-P05-R09** especifica "Classificar" como ação contextual anexada ao selo de confidencialidade de cada trecho/citação (não um quarto botão na barra primária), com reclassificação exigindo justificativa obrigatória — mesmo padrão de "motivo obrigatório" já usado em R05 para "Rejeitar". Texto também adicionado ao campo "Interação e movimento" (seção 10). **O mockup (imagem) em si não foi alterado** — a aprovação do owner é sobre a imagem aprovada; esta correção é textual/comportamental. Revisão visual futura fica como item em aberto (seção 13), não bloqueante.
2. **§13 ainda listava DP-006 como aberta** ("revisitar assim que o owner revisar"), contradizendo o cabeçalho e a seção 10 (já corrigidos numa rodada anterior) — corrigido, com a pendência real (mockup sem "Classificar" visível) registrada corretamente no lugar certo.

## Escopo

Checagem 2 (requisitos testáveis, novo R09) e coerência documental (achado 2), reaplicadas.

## Evidências entregues

`lint_spec.py` → OK. Hash: `84f9de9ff2a8`.

## Dependências declaradas

Sem mudança — GCC-P01-P04 em draft/homologação própria; GCC-P04-R03 é a origem do requisito que R09 agora cobre na UI.

## O que NÃO foi medido

Nenhum código existe para este pacote. Não produzi uma nova captura de mockup mostrando "Classificar" visualmente — é item em aberto, não bloqueante para a spec textual.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
