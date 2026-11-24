# Pedido de homologação — spec GCC-P04-hitl-e-persistencia-de-volta

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador Codex" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`
**Data:** 2026-11-23
**Hash do conteúdo:** `84045ce5063c` (saída de `lint_spec.py --hash`, reproduzida nesta sessão).

## Nota de autoria

Esta spec foi escrita por outra sessão minha, em paralelo a outro trabalho desta sessão no mesmo repositório (achado e reconciliado com o owner em 2026-11-22/23). Estou despachando o pedido de homologação como próximo passo do processo já em andamento; não reescrevi o conteúdo além de ler e rodar o lint.

## Escopo

As cinco checagens da homologação rasa. Ponto de atenção: a spec declara uma investigação real do pipeline Ingest→Govern do GenAKLmm (`docs/decisoes/DP-005-persistencia-ingest-govern-adiada-ate-rota-publica.md`), concluindo que não existe hoje rota pública, contrato ratificado nem adapter de autorização do GenCore0 — por isso o pacote cobre só a captura da decisão HITL e a montagem do payload de proveniência, adiando a chamada real de persistência. Vale reproduzir essa medição (ou ao menos conferir que os arquivos/testes citados em DP-005 existem de fato no GenAKLmm) antes de aceitar a conclusão.

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md` → OK, reproduzido nesta sessão.
- Hash reproduzido: `84045ce5063c`.
- Nenhum código existe para este pacote — nenhuma evidência de execução é aplicável.

## Dependências declaradas

GCC-P01 (mesma cadeia de GCC-P02, hoje satisfeita); GenAKLmm (pipeline Ingest→Govern sem rota pública — bloqueante real, não resolvido por este pedido, ver DP-005).

## O que NÃO foi medido

Nenhum código existe — todos os requisitos estão sem evidência GREEN. Não reproduzi eu mesmo a investigação do GenAKLmm citada em DP-005 nesta sessão.

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
