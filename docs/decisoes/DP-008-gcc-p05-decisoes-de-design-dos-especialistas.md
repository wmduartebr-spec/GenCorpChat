# DP-008 — GCC-P05: decisões de design derivadas da consulta aos três especialistas

**Data:** 2026-11-22
**Decidida por:** arquiteto (derivada; síntese de consulta a especialistas, sem escolha de valor do owner — exceto onde sinalizado como pendente de confirmação)
**Escopo:** GenCorpChat; pacote GCC-P05

## Decisão

Consultei, read-only, três especialistas em 2026-11-22 (`ux-designer`, `design-system-architect`, `a11y-architect`, exceção de três consultores por decisão independente que `references/roteamento-especialistas.md` reserva a spec de UI) e incorporo as seguintes decisões derivadas na spec `GCC-P05-ui-ux-completa.md`:

1. **Mesa de Luz nível 1, sem exceção.** A tabela de conformidade do próprio documento Mesa de Luz lista "toda superfície nova" como critério de N1; N3 é isenção nomeada taxativamente só para ferramentas internas de operador já existentes, terminando quando a superfície deixa de ser ferramenta interna — GenCorpChat nunca se qualificaria. N2 está vazio na tabela vigente.
2. **Plataformas: web e desktop; mobile fora de escopo nesta versão.** O sistema de design, como está, não define breakpoints, colapso de componente nem comportamento de token para tela pequena — reivindicar N1 em mobile hoje seria inverificável contra os próprios critérios de aceite do Mesa de Luz.
3. **Três componentes não têm dono no Mesa de Luz hoje** (indicador de proveniência externa `is_external`; preview de pacote JIT multi-formato com estados parciais por seção; interface de conversa/citação inline) — busca textual no documento Mesa de Luz inteiro confirmou zero ocorrências de "proveniência"/"externa"/"fonte"; o sistema é hoje um console de governança, não um sistema de chat.
4. **A jornada por perfil (seção 10 da spec) é inferência de UX, não decisão de produto já tomada** — sinalizada explicitamente como pendente de confirmação do owner, porque `GCC-P01-nucleo-retrieve-governado.md` §8 já declara que perfil/seat é decidido por GenCore/GenLLMGwy, não pelo GenCorpChat.
5. **HITL Obrigatório é disparado pelo risco do conteúdo, nunca pelo perfil do usuário** — texto direto do documento-fonte (linha 675), não inferência; nenhuma UI pode propor atalho de "perfil premium pula revisão".

## Opções consideradas

- **Incorporar as cinco decisões como derivadas formais, citando a análise de cada especialista (escolhida):** mantém a spec rastreável a quem decidiu o quê e por quê, sem apresentar inferência de UX como fato decidido (item 4) nem reaproveitamento inflado de sistema de design (item 3).
- **Deixar a UI "genérica" sem nível/plataforma/componente definidos até o owner decidir tudo:** descartada — contradiz o próprio mandato do arquiteto de decidir o derivado e escalar só o que de fato exige o owner; os itens 1-3 e 5 são conclusões técnicas sustentadas por evidência, não escolhas de valor.

## Derivadas autorizadas

- GCC-P05 fixa Mesa de Luz nível 1 e plataformas web/desktop como requisito, não como proposta.
- Os três componentes novos seguem o processo de proposta formal descrito na spec §13 (design-system-architect → ux-designer → ADR se exigir eixo/cor nova → a11y-architect), nunca inventados diretamente nesta spec.
- A tabela de jornada por perfil entra na spec com a ressalva explícita de que é inferência pendente de confirmação do owner, nunca apresentada como decisão fechada.

## O que continua em aberto

- O owner confirmar (ou corrigir) a premissa de mapeamento perfil→funcionalidade da jornada por perfil (item 4).
- O processo de proposta dos três componentes novos (item 3) — não iniciado nesta spec.
