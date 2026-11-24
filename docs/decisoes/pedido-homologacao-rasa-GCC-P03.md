# Pedido de homologação — spec GCC-P03-quatro-fontes-de-informacao-nova

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador Codex" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md`
**Data:** 2026-11-23
**Hash do conteúdo:** `3a477ae0bf3d` (saída de `lint_spec.py --hash`, reproduzida nesta sessão).

## Nota de autoria

Esta spec foi escrita por outra sessão minha, em paralelo a outro trabalho desta sessão no mesmo repositório (achado e reconciliado com o owner em 2026-11-22/23 — ver `docs/decisoes/DP-007-gcc-p03-decisao-pesada-gates-de-seguranca.md`). Estou despachando o pedido de homologação porque é o próximo passo natural do processo já em andamento neste repositório; não reescrevi nem revisei o conteúdo além de ler e rodar o lint.

## Escopo

As cinco checagens da homologação rasa. Pontos de atenção específicos: o próprio pacote já se declara **decisão pesada** (`docs/specs/gencorpchat.md` linha 72 — Agent Crawlers tocam robots.txt/termos de terceiros; Integration APIs têm escrita externa) e registra consulta prévia a `security-reviewer` incorporada nos requisitos (seção 4) e citada na seção 7 (`DP-007`). Vale conferir se essa consulta está de fato refletida nos requisitos, não só citada de nome.

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md` → OK, reproduzido nesta sessão.
- Hash reproduzido: `3a477ae0bf3d`.
- Nenhum código existe para este pacote — nenhuma evidência de execução é aplicável.

## Dependências declaradas

GCC-P01 (mesma cadeia de GCC-P02, hoje satisfeita — ver pedido v6 de GCC-P02, enviado no mesmo ciclo); ADR de avaliação OSS para biblioteca de crawling/HTTP/webhook, ainda não escrito (gate declarado antes de qualquer conector real).

## O que NÃO foi medido

Nenhum código existe — todos os requisitos estão sem evidência GREEN. Não medi eu mesmo a consulta a `security-reviewer` citada na spec (não a reproduzi nesta sessão).

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
