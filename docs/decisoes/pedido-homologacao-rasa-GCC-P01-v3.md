# Pedido de homologação (reenvio 2) — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `f3b74842d628` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Substitui `docs/decisoes/pedido-homologacao-rasa-GCC-P01-v2.md` (hash `5d33ebfd2152`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P01-5d33ebfd2152-2026-11-21.md`).

## O que mudou desde o RETER

Achados do parecer (hash `5d33ebfd2152`) e o que foi feito a respeito:

1. **Bug de Content-Type (achado 1) — NÃO corrigido, declarado aberto.** `_content_type` (`gencorpchat/http.py:128-131`) aceita parâmetro divergente (`charset=utf-16`), violando o contrato de fail-closed da spec. Correção é código, fora do escopo deste documento (`AGENTS.md`). A spec agora **documenta o comportamento real** (seção 5, bullet "desconhecido") e adiciona o cenário GCC-P01-C06 marcado como não-passou, em vez de manter a afirmação divergente da realidade. Este pedido **não** pretende HOMOLOGAR esse bug — é esperado que o homologador mantenha RETER (ou PENDENTE até correção de código) enquanto o comportamento inseguro existir; o objetivo deste reenvio é confirmar que as demais 4 checagens da homologação rasa (coerência, requisitos testáveis, gates com comando, decisões derivadas) estão corretas, e que a documentação do bug em si está completa e honesta (não que o bug está resolvido).
2. **Ordem e exaustividade da seção 5 (achado 2) — corrigido.** Seção 5 reordenada para bater com `__call__`/`_read_body` (corrompido → inválido método/path → desconhecido Content-Type → inválido request-id → ausente corpo → excede limite → ...); estado "excede limite" (`CONTENT_LENGTH > _MAX_BODY_BYTES`) adicionado, que faltava.
3. **Seção 13 desatualizada (achado 3) — corrigido.** Linha "pedido ainda não feito" substituída pelo registro real do pedido v2 e do veredito RETER recebido.

## Escopo

As cinco checagens da homologação rasa, reaplicadas: coerência com ADRs/DPs; requisitos R01–R09 testáveis; gates com comando; estados (seção 5) enumerados sem lacuna — **exceto** o bug de Content-Type, que é uma divergência spec↔código intencionalmente documentada como aberta, não uma lacuna de enumeração; decisões derivadas citam origem.

## Evidências entregues

- Lint estrutural: `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → OK.
- Hash reproduzido nesta sessão: `f3b74842d628`.
- Nenhuma mudança de código desde o baseline `e1b1f62d...` — a suíte `10 passed` e o grafo de código (36 nós/230 arestas) reproduzidos na sessão anterior continuam válidos; não reexecutados nesta rodada por não haver mudança de código.

## Dependências declaradas

Sem mudança desde o pedido v2: GenCore não confirmado; GenAKLmm e GenLLMGwy confirmados.

## O que NÃO foi medido

- O bug de Content-Type continua não corrigido nem retestado — só documentado.
- Contrato GenCore, cobertura de teste dos 4 estados fail-closed sem teste dedicado, `schema_version`, health/readiness, Dockerfile — mesmo estado do pedido anterior.

## Critério (pacote)

Não se aplica — rasa de spec.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, separando explicitamente (a) a qualidade da documentação do bug de Content-Type (completa e honesta, ou não) de (b) o bug em si (que permanece aberto por desenho deste pedido). Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759` (não à sessão antiga `3cc0c436-1aa9-434c-abf7-0d1e9ccdad6b`, que está inativa e sem processo — a resposta anterior ficou presa lá 164 minutos sem leitura).
