# Rastreabilidade exaustiva do legado — GenCorpChat / PRD-CONSOLIDADO-2026-12-09.md

Esta é uma reconciliação documental com o corpus legado congelado em 09/12/2026. As classificações medem a cobertura do PRD **antes** desta auditoria. O anexo registra todos os resultados atribuídos a este PRD, inclusive lacunas e conflitos; a presença no anexo não transforma uma proposta em requisito aprovado ou funcionalidade implementada.

**Como usar:** COBERTO aponta cobertura existente; PARCIAL e LACUNA trazem complemento para revisão de produto; CONFLITO exige reconciliação na ADR do responsável; SUPERADO conserva a regra anterior e a justificativa de substituição; REFERENCIA preserva contexto histórico/técnico. Não há autorização de desenvolvimento, nova oferta, SLA ou serviço por inclusão editorial. Pendências de ownership explicitamente destinadas ao GenMCE não atribuem um executor por suposição. Referências históricas sem requisito/destino ficam apenas na matriz global.

As fontes, hashes, linhas e justificativas estão discriminados abaixo. Os números de linha referem-se à cópia congelada, não a uma futura edição da fonte.

**Entregue e futuro:** o PRD descreve o produto inteiro. Ausência de código não elimina uma capacidade prevista. Uma lacuna de redação também não reabre uma decisão já aceita: a exigência conserva o status da fonte normativa vigente. “Complemento proposto” refere-se à redação/encaixe no PRD; quando envolver mudança de produto, autoridade ou contrato, a pendência deve ser resolvida pela instância competente e registrada na ADR correspondente. Esta auditoria não verificou implementação de cada capacidade.


Unidades atribuídas: **2**. Documentos de origem: **2**.

## LACUNA — 0

Nenhuma unidade deste tipo atribuída neste corpus. Isso não comprova completude de outras fontes.

## PARCIAL — 1

### MCE-130-U06 — Contexto citado e limitado tratado como dado; copied/confirmed não prova pasted/injected, que exige evidência ou confirmação humana explícita.

Fonte: [docs/mind-cortex/desktop-bridge-design.md](<../../../GenMCE/docs/product/auditoria-legado-2026-12-09/fontes-legado/docs/mind-cortex/desktop-bridge-design.md>), linhas 647-712; 782-805; 1816-1827. SHA-256: `591aade4ba6fb587ccac1a3260fb3a7fcf0277b76ebaf1f20db4aca0d790fde2`.

Destino no PRD: PRD-01/02/03/06.

**Avaliação:** Chat cobre citação, estados e ack de persistência, mas não prova entrega manual do context pack a cliente externo. Limite do clipboard é relevante independente de topologia.

**Complemento documental proposto:** Preservar preparado/revisado/copied/entrega confirmada como estados distintos se existir exportação manual; nunca inferir paste pelo clipboard.

## CONFLITO — 0

Nenhuma unidade deste tipo atribuída neste corpus. Isso não comprova completude de outras fontes.

## SUPERADO — 0

Nenhuma unidade deste tipo atribuída neste corpus. Isso não comprova completude de outras fontes.

## COBERTO — 1

### MCE-194-U02 — Chat/KMS com resposta autorizada, fonte, memória e ciclo de vida.

Fonte: [docs/mind-cortex/mce-product-definition-commercial.md](<../../../GenMCE/docs/product/auditoria-legado-2026-12-09/fontes-legado/docs/mind-cortex/mce-product-definition-commercial.md>), linhas 44-48. SHA-256: `c913ca626a31d73286e420015b5cc6a607fbfe8b07b9089fb99b6d9ac18be230`.

Destino no PRD: ### PRD-01 — Resposta com citações (P0).

**Avaliação:** PRD Chat exige fonte autorizada viaAKL e retorno governado.

## REFERENCIA — 0

Nenhuma unidade deste tipo atribuída neste corpus. Isso não comprova completude de outras fontes.
