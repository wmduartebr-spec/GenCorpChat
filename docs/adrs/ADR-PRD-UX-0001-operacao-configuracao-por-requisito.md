# ADR-PRD-UX-0001 — UX de operação/configuração rastreada ao PRD

Data: 2026-12-09. Estado: decisão documental do Arquiteto, conforme instrução de William nesta sessão. Projeto: GenCorpChat.

## Decisão
Adotar [CRITERIOS-PRD-UX-OPERACAO](../../../GenMCE/design-system/CRITERIOS-PRD-UX-OPERACAO.md) como detalhamento do mandato UX01–15, associado aos PRDs locais. Cada requisito tem jornadas, configurações, erros/recuperação e evidências; padrão gráfico comum não muda autoridade do backend. Sem CLI nas jornadas humanas essenciais; superfícies compostas não exigem console duplicado. Preservar temas, idiomas e preferências regionais, autorização e isolamento.

## Limites
Não substitui ADRs de domínio, não cria endpoints/defaults/serviços, não libera implementação fora do escopo autorizado nem homologa UI. O inventário inicial dos PRDs precisa de detalhamento na spec de cada requisito. Arquiteto aprova desenho; homologador avalia implementação; produto permanece com William.

## Emenda — modelo SGO-Argus (09/12/2026)

Por instrução explícita de William, adota-se a organização visão geral + PRDs por capacidade coesa + SDD par, conforme [modelo Gen*](../../../GenMCE/docs/product/MODELO-PRD-CAPACIDADE-GEN.md). Preservam-se decisões, IDs e evidências. A estrutura SGO é referência de profundidade e verificabilidade, não fonte de regras de negócio, RBAC, stack ou aparência para os Gen*. Conversão detalhada ainda pendente; não declarar completude apenas pela criação destes documentos.


## Emenda documental — capacidades, 09/12/2026

Adota-se [PRD-00 e PRDs por capacidade](../prd/PRD-00-visao-geral.md), preservando IDs originais, classificação do legado e estado das fontes em COBERTURA.json. A estrutura segue modelo SGO-Argus sem importar RBAC/regras desse produto. Conversão editorial não altera contratos, prioridades, aceites ou estado de implementação; conflitos/superados não se tornam RF aceitos. Fontes próprias e módulos indexados têm destino, com limites de revisão explicitados.

## Revisão crítica do detalhamento — 09/12/2026

A organização por capacidade não significa completude semântica nem prontidão de todos os requisitos. A revisão posterior corrigiu rastreabilidade e detalhamento em docs/prd; campos/contratos ainda abertos permanecem identificados. O relatório global GenMCE/docs/product/REVISAO-QUALIDADE-PRDS-2026-12-09.md e os relatórios por grupo discriminam correções e resíduos. Sem nova autoridade, default ou autorização de implementação; decisões normativas existentes conservadas.
