# DP-006 — Aprovação visual do mockup de GCC-P05 é ação exclusiva do owner, não fabricável pelo arquiteto

**Data:** 2026-11-22
**Decidida por:** arquiteto (formalização de um limite estrutural, não escolha de valor)
**Escopo:** GenCorpChat; pacote GCC-P05

## Decisão

GCC-P05 ("UI/UX completa") tem toda a sua especificação concluída — jornada por perfil, estados de tela, nível Mesa de Luz, plataformas, acessibilidade, interação e microtextos, desempenho percebido — com base em consulta real a três especialistas (`ux-designer`, `design-system-architect`, `a11y-architect`). **O único campo que não pode ser concluído por mim é "Mockup"**, que `scripts/lint_spec.py` e `references/spec-ui-ux-minimo.md` exigem no formato exato `aprovado em AAAA-MM-DD por owner; ref: <referência>` — uma afirmação de um evento (o owner revisou e aprovou um mockup) que literalmente ainda não ocorreu. Fabricar essa data e essa aprovação violaria a regra de nunca apresentar algo não verificado como fato consumado.

## O que foi feito para não deixar essa decisão "em branco"

Publiquei um mockup candidato real (não um placeholder textual) das duas telas mais críticas do fluxo — Revisão Humana (HITL) e Lacuna Identificada (aprovação das 4 fontes externas) — usando os tokens reais do Mesa de Luz citados pelos especialistas (estados "Aguardando humano"/"Esperando serviço", tipografia Source Serif 4 para conteúdo citado e IBM Plex Mono para metadado técnico): `https://claude.ai/artifact/YJRi5k4km4wVwcAhTgoh5m`.

## Opções consideradas

- **Deixar o campo honestamente `PENDENTE`, com o candidato publicado (escolhida):** respeita a regra de nunca fabricar aprovação; dá ao owner algo concreto para revisar; permite que `python3 scripts/lint_spec.py docs/specs/packages/GCC-P05-ui-ux-completa.md` reproduza exatamente a violação esperada (e só essa), prova de que o resto da spec está correto.
- **Escrever uma data e uma aprovação fictícias:** descartada — violaria diretamente o mínimo de recusa que a própria regra de UI (`spec-ui-ux-minimo.md`) existe para impor, e o princípio geral de nunca apresentar arquitetura planejada como implementação comprovada.
- **Remover o campo Mockup da spec ou marcar "não se aplica":** descartada — o lint (`_violacoes_de_ui`) recusa explicitamente seção UI/UX vazia ou "não se aplica" quando Tipo = UI; e mascarar o campo esconderia o gate real em vez de expô-lo.

## Derivadas autorizadas

- GCC-P05 permanece em `draft`, com o campo Mockup como o único item pendente para avançar a "pronta para RED" (ver §12 da spec).
- Nenhuma outra spec deste repositório (GCC-P01-P04) precisa resolver este campo, porque nenhuma delas é Tipo = UI.

## O que continua em aberto

- O owner revisar o mockup candidato (ou pedir revisão antes de aprovar) e registrar `aprovado em AAAA-MM-DD por owner; ref: https://claude.ai/artifact/YJRi5k4km4wVwcAhTgoh5m` (ou outra referência, se o mockup for revisado) no campo Mockup da spec.
- Até essa aprovação, `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P05-ui-ux-completa.md` reproduzirá a violação do campo Mockup — comportamento esperado, não um bug a corrigir.
