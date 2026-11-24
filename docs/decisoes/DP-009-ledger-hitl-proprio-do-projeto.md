# DP-009 — Registro durável da decisão HITL vive em ledger próprio do projeto GenCorpChat

**Data:** 2026-11-23
**Decidida por:** arquiteto (derivada; recomendação técnica do Arquiteto Revisor do Gen* MCE, consultado por exigência de manter o padrão original do MCE/Gen*; aceite final é do owner, não fechada sozinha aqui)
**Escopo:** GenCorpChat; pacote GCC-P04

## Decisão

GCC-P04 (HITL e persistência de volta) exige, pelo requisito R05, que uma decisão humana aprovada nunca se perca mesmo enquanto o GenAKLmm não expuser rota pública de Ingest→Govern (DP-005). Até esta revisão, a spec exigia esse comportamento sem declarar quem é o dono do registro durável que o sustenta — achado da homologação rasa rodada 1 (2026-11-22, canal Arquiteto Revisor).

Decisão: o registro durável da decisão HITL vive em um **ledger próprio do projeto GenCorpChat** — não no GenAKLmm, não em fila do GenEvent-Fabric. Padrão: **producer-owned state + outbox local/transacional** (o produtor grava a decisão e o fato de domínio na mesma transação; a entrega ao GenAKLmm acontece depois, via outbox/dispatcher, só quando o contrato Ingest→Govern existir). Cada registro distingue dois campos (correção de homologação rasa rodada 3, 2026-11-23 — a formulação original confundia os dois num enum só, que não cobria o desfecho "rejeitada"): o desfecho da decisão humana (`validada`/`corrigida`/`rejeitada`/`classificada`) e, só quando aplicável, o estado de entrega ao GenAKLmm (`aprovada-pendente`/`negada-pela-autorização`/`persistida` — este último só após confirmação de entrega/ack, nunca inferido).

## Análise que informou

- `GenMCE/COMPOSICAO-CANONICA.md` §1.3: "Banco de dados sempre presente, um por projeto" — interpretado como um banco por *projeto*, não por *pacote*: GCC-P04 usa uma tabela/ledger dentro do banco do projeto GenCorpChat, não um banco à parte.
- Colocar o registro dentro do `AdmissionStore`/`GovernedAdmissionStore` interno do GenAKLmm criaria acoplamento ao banco privado de outro projeto e dependeria de uma API que DP-005 já mediu como inexistente (sem rota pública, sem adapter Core0 ratificado).
- Analogia mais próxima encontrada no ecossistema (não é precedente idêntico): o padrão de outbox do GenLLMGwy (`event_fabric_outbox.py`) grava evento no store do produtor, na mesma transação do fato de domínio. O Work/Outbox interno do GenAKLmm é também domínio local, mas continua `pending` sem dispatcher/ack (`memory-admission-v1.md`) — não serve de store para a decisão de GCC-P04.
- A decisão humana (quem decidiu, quando, sobre qual versão/escopo) e o conteúdo admitido/governado são fatos de domínios diferentes: a primeira pertence ao fluxo de revisão do GenCorpChat; o segundo só existe como conhecimento governado depois da admissão no GenAKLmm.

## O que esta decisão NÃO resolve

- Schema/versão exato do registro, retenção, idempotência e conflito de retries, concorrência entre revisores sobre a mesma claim, e a relação entre o escopo aprovado e o clearance do ator — seguem como decisões abertas de GCC-P04 §13, a fechar antes da fase RED.
- A dívida de composição do Event Fabric (vetado aqui por `AGENTS.md`, mas "sempre presente" na composição canônica) **não** é resolvida por esta decisão — reaproveitar o princípio transacional de outbox não é adotar Event Fabric. Fica como pendência separada, já registrada em `GenMCE/COMPOSICAO-CANONICA.md` §7.6.
- Esta é recomendação técnica do Arquiteto Revisor, não uma decisão fechada por aceite formal do owner — tratada como decisão de produto derivada, aplicável pelo arquiteto, mas reversível se o owner discordar.

## Opções consideradas

- **Store intermediário do lado do GenAKLmm** (rejeitada): dependeria de uma API que não existe hoje (DP-005); criaria acoplamento ao banco privado de outro projeto antes de qualquer contrato ratificado.
- **Fila do GenEvent-Fabric** (rejeitada): `AGENTS.md` deste repositório veta Event Fabric como dependência direta; adotá-lo agora também reabriria, por via oblíqua, a dívida de composição canônica não resolvida.
- **Banco próprio só para este pacote** (rejeitada): contradiz a leitura mais direta de "um banco por projeto" da composição canônica — GenCorpChat ganha um banco de projeto, não um banco por pacote.
