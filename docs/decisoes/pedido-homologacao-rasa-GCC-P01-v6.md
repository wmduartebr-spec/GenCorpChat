# Pedido de homologação (reenvio 5, pós-fix) — spec GCC-P01-nucleo-retrieve-governado

**Tipo:** rasa (spec); código mudou nesta rodada — ver nota sobre homologação profunda abaixo
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`, agent-bridge `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`)
**Homologador:** Codex, sessão "Homologador Codex" (`01a1f313-7508-79a2-a398-064851e77732`)
**Alvo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, repositório `/Users/wduarte/Projetos DEV/GenCorpChat`
**Data:** 2026-11-22
**Hash do conteúdo:** `38c993bfb035` (saída de `lint_spec.py --hash`, reproduzida nesta sessão). Sucede `pedido-homologacao-rasa-GCC-P01-v5.md` (hash `05e467b174ec`, veredito **HOMOLOGAR documental**) — esta rodada é diferente das anteriores: não é correção de achado de homologação, é **atualização pós-correção de código**.

## O que mudou

O owner autorizou (resposta direta "autorizo", 2026-11-22) a correção do bug de Content-Type que as quatro rodadas anteriores confirmaram e documentaram (hashes `5d33ebfd2152` → `b9c1a8c31271`). Fix aplicado com TDD, nesta sessão, em worktree isolada da branch `feature/gencorpchat-v0.1.0`:

1. Teste `tests/test_runtime_contract.py::test_content_type_with_diverging_parameter_fails_before_endpoint` escrito primeiro, reproduzido **falhando** (RED) contra o baseline `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`.
2. `gencorpchat/http.py::_content_type` corrigido: `value.split(";", 1)[0].strip().lower()` → `value.strip().lower()` (para de descartar parâmetros após `;`).
3. Teste reproduzido **passando** (GREEN); suíte completa: `python3 -m pytest -q` → `11 passed`.
4. Commit `dc6b3fc` na branch `feature/gencorpchat-v0.1.0` (ainda não publicada), mensagem: "fix: reject Content-Type with any parameter, not just the literal".

A spec foi atualizada para refletir o fix: o achado antes documentado como bug aberto (seção 5, bullet "desconhecido") agora descreve o comportamento corrigido; o requisito que antes não podia ser formalizado por violar o lint (um requisito falho não cabe nas tabelas validadas no estado `integrada`) agora é **GCC-P01-R10**, GREEN em todas as lanes aplicáveis (seções 4, 6, 11); seção 12 (critério de saída) e seção 13 (decisões abertas) atualizadas para refletir a correção.

## Escopo

As cinco checagens rasas, reaplicadas ao conteúdo pós-fix. Adicionalmente, peço que o homologador reproduza o fix em worktree isolada própria: suíte completa (`11 passed` esperado) e o comando adversarial da seção 5 (esperado agora: `422`/`endpoint_called: False`, não mais `200`/`True`).

## Evidências entregues

- `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md` → OK.
- Hash reproduzido: `38c993bfb035`.
- Suíte completa reproduzida nesta sessão, worktree isolada do baseline `dc6b3fc`: `11 passed`.
- Comando adversarial da seção 5, extraído verbatim do documento e executado nesta sessão: saída `status: 422 Unprocessable Entity` / `endpoint_called: False`.

## Dependências declaradas

Sem mudança — GenCore ainda não confirmado; GenAKLmm e GenLLMGwy confirmados.

## O que NÃO foi medido

- Homologação **profunda** do novo SHA `dc6b3fc` (a de 2026-11-02 cobre `e1b1f62d...`, que não tinha este fix) — não foi pedida nesta rodada; candidata a rodada separada, decisão do owner.
- Contrato GenCore, cobertura de teste dos demais estados fail-closed (corrompido/ausente-stream/leitura curta/JSON raiz errada) — mesmos gaps das rodadas anteriores.
- Publicação da branch em remoto.

## Critério (pacote)

Não se aplica a este pedido (rasa de spec). Se o homologador decidir tratar a reprodução do fix como evidência suficiente para também comentar sobre a qualidade do fix em si (não só da spec), isso é bônus, não exigência deste pedido.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE para a qualidade documental. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
