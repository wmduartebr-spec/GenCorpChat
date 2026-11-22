# Pedido de homologação (reenvio) — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `d9ad65b46e23` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Substitui `docs/decisoes/pedido-homologacao-rasa-GCC-P02.md` (hash `3de8a32bc958`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P02-3de8a32bc958-2026-11-21.md`).

## O que mudou desde o RETER

1. **Atribuição errada de DP (achado 1) — corrigido.** §7 agora cita DP-004 (não DP-002) como origem da decisão de adiar o disparo automático.
2. **Gates sem comando (achado 2) — corrigido.** Tabela "Pronto para container" (§3) ganhou coluna de comando planejado (grep sobre arquivo ainda inexistente, mesmo padrão de GCC-P01); tabela de requisitos (§4) ganhou nome de teste planejado (`tests/test_gcc_p02_jit_sob_requisicao.py::test_*`) em vez de "a escrever na fase RED"; critério de saída (§12) ganhou comando de verificação (`lint_spec.py --hash` + veredito HOMOLOGAR vigente, para esta spec e para GCC-P01).
3. **Estados incompletos (achado 3) — corrigido.** §5 ganhou o estado "inválido (descrição vazia)" (distinto de "ausente") e "negado (parcial)" (distinto de "negado" total e de "indisponível" por falha técnica).

## Escopo

As cinco checagens da homologação rasa, reaplicadas ao conteúdo corrigido.

## Evidências entregues

- Lint estrutural: `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → OK.
- Hash reproduzido nesta sessão: `d9ad65b46e23`.
- Continua sem código — nenhuma evidência de execução é aplicável, como no pedido anterior.

## Dependências declaradas

GCC-P01 segue bloqueante — hash corrente `f3b74842d628` (ver `pedido-homologacao-rasa-GCC-P01-v3.md`, enviado no mesmo ciclo), ainda sem veredito HOMOLOGAR.

## O que NÃO foi medido

Mesmo do pedido anterior: risco de inferência por agregação (§9), formato de entrega por canal (fora de escopo). Os comandos planejados citados acima não foram executados — não há código para executar.

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759` (não à sessão antiga `3cc0c436-1aa9-434c-abf7-0d1e9ccdad6b`, que está inativa e sem processo).
