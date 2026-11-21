# DP-004 — Disparo automático do KMS JIT adiado

**Data:** 2026-11-21
**Decidida por:** owner
**Escopo:** GenCorpChat (Gen-MindChat); pacote GCC-P02

## Decisão

Adiar a decisão sobre o mecanismo de disparo automático do KMS JIT (seção 29 do documento V3: "ao abrir ticket, contrato, proposta ou reunião, o sistema entrega automaticamente pacote"). GCC-P02 cobre, por ora, só a montagem do pacote sob chamada explícita (`docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`); nenhuma infraestrutura de evento de abertura de tarefa será construída agora.

## Opções consideradas

- **Adiar (escolhida):** revisitar quando GCC-P02 estiver construído e em uso real, decidindo com dado real em vez de especular infraestrutura agora.
- **Construir em GenWorkflow:** GenWorkflow passaria a emitir um evento real de abertura de tarefa que GCC-P02 consumiria. Custo: abre escopo novo fora do GenCorpChat, em outro projeto, antes de o núcleo (GCC-P01/P02) estar homologado.
- **Chamada explícita do app externo que abre a tarefa:** zero infraestrutura nova, mas depende de cada app externo (CRM, sistema de tarefas do cliente) ser configurado para chamar o endpoint de GCC-P02 — decisão de integração por cliente, não de arquitetura deste produto.

## Análise que informou

Investigação de 2026-11-21 (registrada em `docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`, seção 1): busca em GenWorkflow e GenCore0/1/2 não encontrou nenhum mecanismo real de evento "tarefa aberta"/"ticket criado". O próprio documento V3 só descreve o gatilho em nível conceitual, sem apontar um sistema real.

## Derivadas autorizadas

- O arquiteto mantém GCC-P02 escopado só à chamada explícita; nenhuma spec de disparo automático é escrita até esta decisão ser revisitada.

## O que continua em aberto

- Quando revisitar: sugestão é depois de GCC-P02 construído, homologado e em uso real (sem prazo fixado pelo owner nesta rodada).
