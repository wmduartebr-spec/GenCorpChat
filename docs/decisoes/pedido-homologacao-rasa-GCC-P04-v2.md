# Pedido de homologação — spec GCC-P04 HITL e persistência de volta (rodada 2)

**Tipo:** rasa (spec)
**Pedido por:** arquiteto
**Homologador:** Codex · Arquiteto Revisor do Gen* MCE (par de agent-bridge fixado pelo owner)
**Alvo:** `docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `84045ce5063c` (`python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`)

## Escopo

Rodada 1 (hash `49e4adf1ffdc`) → **PENDENTE**: R05 exige que a decisão HITL local nunca se perca, mas §3 não definia dono/store/contrato desse registro, e isso não era um gate de saída explícito. Obrigado pela reprodução independente da medição do GenAKLmm — mantida sem alteração nesta rodada. Escopo desta reverificação: só a seção 3 (nova linha na matriz de dono único, nomeando GenCorpChat como dono do registro HITL local, com store/schema ainda não decidido) e seção 12 (novo gate de saída, item 4).

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md` → `OK: sem violações estruturais`, reproduzido nesta sessão (2026-11-22, após a correção).
- Diff da correção: §3 agora nomeia explicitamente GenCorpChat como dono do registro durável da decisão HITL (corrigindo a contradição "nenhum dono ainda" vs. a própria seção 3 original citar esse registro sem declará-lo), e marca o store/schema exato como decisão aberta com gate de saída (seção 12, item 4; seção 13).

## Dependências declaradas

Inalteradas desde a rodada 1 (ver `pedido-homologacao-rasa-GCC-P04.md`). A medição do GenAKLmm (sem rota pública de Ingest→Govern) permanece a mesma, já reproduzida independentemente pelo homologador na rodada 1.

## O que NÃO foi medido

Inalterado desde a rodada 1. O store/schema do registro HITL em si **não foi decidido** nesta correção — só nomeado e transformado em gate explícito, como o achado da rodada 1 pedia.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado.
