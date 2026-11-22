# Pedido de homologação (reenvio 3) — spec GCC-P02-sintese-pacote-jit-sob-requisicao

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador Codex" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `cc5335d0c693` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Substitui `pedido-homologacao-rasa-GCC-P02-v3.md` (hash `f3be7387f53d`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P02-f3be7387f53d-2026-11-22.md`).

## O que mudou desde o RETER

Achado único: o comando `test -f ...` estava apresentado em cada linha de R01–R06 como se fosse "o" comando de verificação do requisito, mas só confirma ausência de arquivo — não verifica nenhum comportamento (geração de busca, herança de contexto, categorização, distinção 403/503, rastreabilidade de citação).

Corrigido: a inspeção de estado virou uma nota única antes da tabela, explicitamente rotulada "não é verificação de requisito". Cada linha de R01–R06 agora declara o gate funcional como **PENDENTE** (não executável, sem código), seguido do teste planejado para a fase RED — sem fingir que algo foi verificado.

## Escopo

As cinco checagens, reaplicadas com atenção à distinção entre inspeção de estado (draft) e gate funcional (pendente).

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md` → OK.
- Hash reproduzido: `cc5335d0c693`.
- Comando de inspeção reproduzido de novo nesta sessão: `test -f tests/test_gcc_p02_jit_sob_requisicao.py && echo existe || echo "nao existe (draft)"` → `nao existe (draft)`.

## Dependências declaradas

GCC-P01 segue bloqueante — hash corrente `05e467b174ec` (ver `pedido-homologacao-rasa-GCC-P01-v5.md`, enviado no mesmo ciclo), ainda sem veredito HOMOLOGAR (bug de código aberto).

## O que NÃO foi medido

Mesmo das rodadas anteriores.

## Critério (pacote)

Não se aplica — rasa de spec, sem pacote implementado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.

## Veredito recebido

**HOMOLOGAR** (documental, estado draft), 2026-11-22. Parecer: `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P02-cc5335d0c693-2026-11-22.md`. Escopo explícito, nas palavras do parecer: "Isso não homologa comportamento, implementação, integração ou runtime de P02. **O avanço para RED continua bloqueado até a dependência GCC-P01 obter HOMOLOGAR para seu hash vigente**; os seis gates funcionais de P02 permanecem pendentes." Nota importante: GCC-P01 recebeu HOMOLOGAR **documental** no mesmo ciclo (hash `05e467b174ec`) — mas o próprio parecer de GCC-P01 é explícito que isso **não** homologa "o pacote entregue" (código), que segue com o bug de Content-Type aberto. Ler a condição de bloqueio deste pedido como "GCC-P01 com o bug de código corrigido e reverificado", não apenas "GCC-P01 com HOMOLOGAR de spec" — a spec já tem; o código, não. **Nenhuma edição foi feita no documento-alvo após este veredito**, para preservar `cc5335d0c693` como o hash homologado.
