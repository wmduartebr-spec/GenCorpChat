# Pedido de homologação (reenvio 4) — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador Codex" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `05e467b174ec` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Substitui `pedido-homologacao-rasa-GCC-P01-v4.md` (hash `b9c1a8c31271`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P01-b9c1a8c31271-2026-11-22.md`).

## O que mudou desde o RETER

Achado único: §4 apresentava R01 como coberto, §11 mantinha R01 como "passou/HOMOLOGAR" e §12 usava os 10 testes verdes como condição de pronto — nada disso reconciliava com o defeito aberto de Content-Type (nenhum R01–R09 cobre o vetor `charset`).

Tentei primeiro formalizar o achado como requisito novo (R10) nas tabelas de §4 e §11 — **revertido**: `lint_spec.py`, no estado `integrada`, exige `provado; ref: ...` em toda lane dessas tabelas, e reprovou a tentativa (reproduzi a violação antes de reverter). Correção final, só em prosa:
- §4: nota após a linha R09 explicando por que o achado não vira requisito formal, com referência à seção 5.
- §11: nota equivalente após a linha R09; a célula de Homologação de R01 ganhou ressalva explícita de que não cobre o vetor divergente.
- §12: critério de saída reescrito distinguindo "pronto histórico" (pré-achado, 10 testes + homologação de 2026-11-02) de "pronto corrente" (exige também o bug corrigido e nova homologação rasa HOMOLOGAR).
- §13: round 3 registrado, incluindo a tentativa revertida de criar R10.

## Escopo

As cinco checagens, reaplicadas com atenção a: nenhuma tabela valida-por-lint (Cenários, Requisitos, Rastreabilidade) contém mais uma linha conflitante com GREEN/HOMOLOGAR; o achado vive só em prosa nas três seções citadas.

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → OK.
- Hash reproduzido: `05e467b174ec`.
- Sem mudança de código; suíte e comando de reprodução do bug seguem os mesmos da rodada anterior.

## Dependências declaradas

Sem mudança.

## O que NÃO foi medido

Mesmo das rodadas anteriores — bug não corrigido, contrato GenCore, cobertura de teste dos demais estados fail-closed.

## Critério (pacote)

Não se aplica — rasa de spec.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.

## Veredito recebido

**HOMOLOGAR** (documental), 2026-11-22. Parecer: `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P01-05e467b174ec-2026-11-22.md`. Escopo explícito do veredito, nas palavras do próprio parecer: "HOMOLOGAR a qualidade documental da spec `05e467b174ec` nas cinco checagens rasas. O defeito de implementação permanece reproduzível e bloqueia a prontidão corrente e qualquer homologação do pacote entregue; este parecer não o aprova, não homologa código/runtime/deploy/integração, e não substitui a correção do bug." Isto fecha o ciclo de homologação rasa **da spec** iniciado em `pedido-homologacao-rasa-GCC-P01.md`; o pacote entregue (código) continua com o bug de Content-Type aberto, item em `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` seção 13 — essa parte não foi, e não poderia ser, resolvida por este pedido. **Nenhuma edição foi feita no documento-alvo após este veredito**, para preservar `05e467b174ec` como o hash homologado — qualquer edição futura da spec invalida este veredito e exige novo pedido.
