# Pedido de homologação (reenvio 3) — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador CODEX" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-21
**Hash do conteúdo:** `b9c1a8c31271` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Substitui `pedido-homologacao-rasa-GCC-P01-v3.md` (hash `f3b74842d628`, veredito **RETER**, parecer `/Users/wduarte/Documents/Codex/PARECER-HOMOLOGACAO-RASA-GCC-P01-f3b74842d628-2026-11-21.md`).

## O que mudou desde o RETER

Achado único do parecer anterior: cenário "C06" (Content-Type divergente) estava como linha solta fora da tabela Markdown da seção 6, sem comando reproduzível. Corrigido **removendo** a linha da tabela de Cenários — no estado `integrada`, `lint_spec.py` só aceita, nessa tabela, evidência `passou`/`provado`/`ok`/`verde; ref: ...`; um defeito confirmado e aberto não é um formato válido ali (rodei o lint, que agora reprova exatamente essa combinação — `VIOLAÇÃO: Cenários: a partir de GREEN a evidência exige 'passou; ref: <referência>'...`). O achado foi movido para a seção 5 (bullet "desconhecido"), com o comando Python completo embutido e a saída real reproduzida **duas vezes nesta sessão** (worktree isolada do baseline `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`): `status: 200 OK` / `endpoint_called: True`, confirmando o bug (esperado pela spec: 422, endpoint nunca chamado).

O bug em si (parâmetro `charset` divergente aceito por `_content_type`, `gencorpchat/http.py:128-131`) continua **não corrigido** — é código, fora do escopo deste documento. Não espero HOMOLOGAR para esse achado específico; só confirmação de que a forma de documentá-lo agora é adequada (comando reproduzível, fora da tabela de cenários GREEN, honesto sobre não estar corrigido).

## Escopo

As cinco checagens da homologação rasa, reaplicadas: tabela de Cenários agora só contém C01–C05 (todos GREEN, evidência válida); achado de Content-Type documentado em prosa na seção 5 com comando reproduzível, não mais em formato de tabela.

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → OK (reproduzido nesta sessão, após a correção).
- Hash reproduzido: `b9c1a8c31271`.
- Comando de reprodução do bug extraído verbatim do documento e executado em worktree isolada e descartável desta sessão: saída `status: 200 OK` / `endpoint_called: True`, idêntica à documentada.

## Dependências declaradas

Sem mudança desde o pedido anterior.

## O que NÃO foi medido

Mesmo do pedido v3: bug não corrigido, contrato GenCore, cobertura de teste dos demais estados fail-closed.

## Critério (pacote)

Não se aplica — rasa de spec.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
