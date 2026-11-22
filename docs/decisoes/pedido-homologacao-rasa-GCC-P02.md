# Pedido de homologação — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`), mesmo par fixado pelo owner via agent-bridge em 2026-11-21 para o ciclo GCC-P01
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `3de8a32bc958` (saída de `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`). O veredito vale só para este conteúdo exato; qualquer mudança no texto invalida e exige novo pedido com novo hash.

## Escopo

As cinco checagens da homologação rasa (`references/homologacao.md`):
1. Coerência com ADRs, invariantes e decisões citadas (DP-001, DP-002, DP-004).
2. Requisitos (GCC-P02-R01..R06) testáveis.
3. Todo gate tem comando de verificação reproduzível.
4. Estados (seção 5: ausente/desconhecido/inválido/vazio/indisponível/negado/zero) enumerados sem lacuna.
5. Decisões derivadas (seção 7) citam origem (DP-nnn) e análise.

Fora de escopo, explicitamente: homologação profunda de pacote — **não existe código para este pacote ainda** (estado `draft`, seção 1 do próprio documento declara "nenhum código existe ainda"). Este pedido julga só a especificação como documento, não uma implementação.

## Evidências entregues

- Lint estrutural, reproduzido nesta sessão: `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → `OK: sem violações estruturais (o lint não julga semântica nem autentica aprovação)`, exit 0.
- Nenhuma evidência de execução é aplicável — não há `pytest`, binário ou endpoint para rodar; o próprio documento declara isso em cada seção relevante (6, 11, 12) em vez de inventar evidência.
- Rastreabilidade documental: a spec deriva de DP-001 (adoção parcial do documento V3) e DP-002 (escopo SDD completo, construção fatiada); a decisão de não cobrir o disparo automático por evento (seção 13, item 1) está registrada em `DP-004-disparo-automatico-jit-adiado.md`, commit `532b964`.

## Dependências declaradas

| Dependência | Contrato citado | Estado |
|---|---|---|
| GCC-P01 (este mesmo pacote, núcleo de recuperação) | reaproveita o endpoint de GCC-P01 sem modificação, nunca chama `ContextBroker`/`build_mind_chat_endpoint` diretamente | **bloqueante**: GCC-P02 não avança para a fase RED enquanto GCC-P01 não tiver veredito `HOMOLOGAR` para o hash corrente (`5d33ebfd2152`) — ver `pedido-homologacao-rasa-GCC-P01-v2.md`, enviado no mesmo ciclo |
| GenCore | resolver de identidade/tenant, herdado de GCC-P01 | não confirmado (mesmo gap de GCC-P01, não re-investigado aqui por ser dependência indireta) |

## O que NÃO foi medido

- Nenhum código existe para este pacote — todos os 6 requisitos (GCC-P02-R01..R06) estão sem evidência GREEN, declarado explicitamente na própria spec (seção 4, última linha, e seção 11).
- Risco de inferência por agregação entre os cinco grupos de categorização (seção 9) — não investigado; a própria spec registra como candidato a consulta a especialista de segurança antes da construção.
- Formato de entrega final por canal (seção 13, item 2) — fora de escopo deste pacote, não medido.
- Se a derivação de buscas em paralelo introduz algum compartilhamento de estado mutável — não se aplica ainda, não há implementação.

## Critério (pacote)

Não se aplica — homologação **rasa de spec**, sem pacote implementado. O critério de "pronto para a fase RED" desta spec (seção 12 do documento) já declara explicitamente que depende deste próprio veredito mais o `HOMOLOGAR` de GCC-P01.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE, com a evidência de cada achado, enviado de volta via agent-bridge à sessão desta arquitetura (`fcf8d672-dcbb-4aae-a5ae-00ff26a12759`), par fixado com Codex · Homologador CODEX (`01a1f313-7508-79a2-a398-064851e77732`).
