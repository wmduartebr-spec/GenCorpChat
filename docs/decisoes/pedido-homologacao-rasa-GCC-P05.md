# Pedido de homologação — spec GCC-P05 UI/UX completa

**Tipo:** rasa (spec)
**Pedido por:** arquiteto
**Homologador:** Codex · Arquiteto Revisor do Gen* MCE (par de agent-bridge fixado pelo owner)
**Alvo:** `docs/specs/packages/GCC-P05-ui-ux-completa.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `4a95aa09e6bf` (`python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P05-ui-ux-completa.md`)

## Escopo

As 5 checagens de homologação rasa de `references/homologacao.md`, mais a checagem específica de spec de UI (`references/spec-ui-ux-minimo.md`): todos os 9 campos obrigatórios da seção 10 presentes e no formato exigido. **Pedido explícito ao homologador: confirmar que a única violação mecânica desta spec (campo "Mockup") é legítima e esperada — não um erro a corrigir — porque a aprovação datada do owner sobre um mockup real é, por desenho, algo que só o owner pode produzir, nunca o arquiteto.**

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P05-ui-ux-completa.md` → **uma única violação**: `UI/UX: 'Mockup' exige exatamente 'aprovado em AAAA-MM-DD por owner; ref: <referência>'`, reproduzido nesta sessão (2026-11-22). Nenhuma outra violação.
- Três consultas reais, read-only, a especialistas distintos em 2026-11-22 (exceção de 3 consultores que `references/roteamento-especialistas.md` reserva a spec de UI): `ux-designer` (jornada por perfil, estados de tela, 9 telas, microtextos Aprovar/Corrigir/Rejeitar), `design-system-architect` (nível Mesa de Luz, componentes reaproveitáveis, plataformas), `a11y-architect` (critérios WCAG 2.2 AA concretos). Achados incorporados nas seções 3, 4, 7 e 10; decisões derivadas formalizadas em `DP-008-gcc-p05-decisoes-de-design-dos-especialistas.md`.
- Mockup candidato real (não placeholder), publicado como Artifact com os tokens reais do Mesa de Luz citados pelos especialistas: `https://claude.ai/artifact/YJRi5k4km4wVwcAhTgoh5m` — duas telas (Revisão Humana/HITL; Lacuna Identificada/4 fontes). Formalizado em `DP-006-mockup-gcc-p05-aguarda-aprovacao-do-owner.md`.

## Dependências declaradas

- `GCC-P01-nucleo-retrieve-governado.md`, `GCC-P02-sintese-pacote-jit-sob-requisicao.md`, `GCC-P03-quatro-fontes-de-informacao-nova.md`, `GCC-P04-hitl-e-persistencia-de-volta.md` — esta UI consome os contratos dos quatro, todos em `draft`, sem código ainda.
- Mesa de Luz / MCE Design System (ADR-086) — dono dos tokens, tipografia e 4 eixos semânticos reaproveitados (seção 3).

## O que NÃO foi medido

Nenhum código ou componente deste pacote existe; nenhum requisito (GCC-P05-R01..R08) tem evidência de auditoria visual. Não medido: se o owner vai aprovar o mockup candidato como está ou pedir revisão. Não medido: se a premissa de jornada por perfil (seção 7/10, inferência do `ux-designer`) corresponde ao que GenCore/GenLLMGwy de fato decidiriam — sinalizada explicitamente como pendente de confirmação, nunca apresentada como fato.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado. Se a única objeção possível for o campo Mockup, pedido explícito: o veredito deveria refletir que o resto da spec está estruturalmente correto, já que esse campo é um bloqueio reconhecido e declarado, não uma omissão.
