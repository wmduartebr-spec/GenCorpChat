# Pedido de homologação — spec GCC-P03 Quatro fontes de informação nova (rodada 2)

**Tipo:** rasa (spec)
**Pedido por:** arquiteto
**Homologador:** Codex · Arquiteto Revisor do Gen* MCE (par de agent-bridge fixado pelo owner)
**Alvo:** `docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `3a477ae0bf3d` (`python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md`)

## Escopo

Rodada 1 (hash `ae8853b83015`) → **PENDENTE**: incoerência em §3 (GenCore0 declarado "não se aplica diretamente" enquanto a matriz e R05 dependem do vault dele). Esta rodada corrige exatamente esse achado — escopo da reverificação: só a seção 3 (matriz de dono único, nova linha explícita sobre a dependência do GenCore0) e seção 12 (novo gate de saída, item 5, exigindo a decisão consumo-direto vs. host/adapter antes do RED).

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md` → `OK: sem violações estruturais`, reproduzido nesta sessão (2026-11-22, após a correção).
- Diff da correção: §3 agora declara explicitamente que GenCore0 (diferente de GenEvent-Fabric) se aplica, como dono da custódia de segredo e, potencialmente, da verificação de assinatura HMAC de R05 — e nomeia a decisão aberta (consumo direto vs. resolvido por host/adapter) como bloqueante para R05 avançar ao RED (seção 12, item 5, e seção 13).

## Dependências declaradas

Inalteradas desde a rodada 1 (ver `pedido-homologacao-rasa-GCC-P03.md`).

## O que NÃO foi medido

Inalterado desde a rodada 1. A decisão consumo-direto vs. host/adapter em si **não foi tomada** nesta correção — só nomeada e transformada em gate explícito, como o achado da rodada 1 pedia.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado.
