# DP-001 — Adoção parcial do documento GenAKLmm-GenCorpChat-GenDecisions-Documento-Final-V3

**Data:** 2026-11-19
**Decidida por:** owner
**Escopo:** GenCorpChat (Gen-MindChat); composição canônica do GenMCE

## Decisão

Adotar agora, para o GenCorpChat, apenas as seções do documento V3 que descrevem o próprio GenCorpChat (seções 15–20 e as partes de 26–31 que o tocam: RAG governado, GenLLMGwy como único caminho de modelo, KMS JIT, as 4 fontes de informação nova, HITL e persistência de volta no GenAKLmm). GenDecisions e MicroLLM Aluno, que o documento introduz como produtos novos, **não** entram na composição canônica agora e não recebem especificação neste repositório. O documento V3 fica registrado como fonte de referência (ver `docs/sources/genaklmm-corpchat-decisions-v3/`), não como composição vinculante para os dois componentes que ele propõe e que `GenMCE/COMPOSICAO-CANONICA.md` ainda não lista.

## Opções consideradas

- **Adotar o documento inteiro como vinculante:** abriria ADR para incluir GenDecisions e MicroLLM Aluno na composição canônica. Custo: expande a composição a partir de um documento rotulado pelo próprio autor como "hipóteses iniciais... não definitivas", sem passar pelo processo de decisão de produto desses dois componentes.
- **Tratar como brainstorm e peneirar antes:** mais conservador, mas adiaria indefinidamente a especificação do GenCorpChat, que é o pedido imediato.
- **Só a parte do GenCorpChat (escolhida):** avança o que foi pedido sem expandir a composição canônica por conta própria.

## Análise que informou

Leitura integral do documento V3 (1223 linhas, `docs/sources/genaklmm-corpchat-decisions-v3/`) em 2026-11-19, cruzada com `GenMCE/COMPOSICAO-CANONICA.md` (revisão 2, 09/11/2026) e `GenMCE/GLOSSARIO-CANONICO.md`. GenDecisions e MicroLLM Aluno não aparecem em nenhum dos dois; a composição canônica já lista divergências conhecidas a reconciliar (seção 7) e a regra do skill é reportar divergência, nunca corrigi-la por conta própria.

## Derivadas autorizadas

- O arquiteto pode especificar o GenCorpChat citando as seções 15–20/26–31 do documento V3 como origem de decisões derivadas (KMS JIT, 4 fontes, HITL, persist-back), sem precisar de nova aprovação do owner para cada uma.
- O arquiteto pode registrar GenDecisions e MicroLLM Aluno como "fora de escopo, referenciados" nos documentos do GenCorpChat, sem criar diretório, spec ou ADR para eles.

## O que continua em aberto

- Se e quando GenDecisions e MicroLLM Aluno entrarão na composição canônica do GenMCE é decisão do owner, fora do escopo desta rodada.
- As fórmulas matemáticas do documento V3 (RRF, Fellegi-Sunter, GCN/TransE, EV/EU, LoRA) permanecem "hipóteses iniciais"; cada uma exige calibração por agente especialista antes de qualquer implementação, conforme o próprio documento declara.

## Reconciliação (2026-11-19)

O primeiro ponto acima foi resolvido no mesmo dia, em sessão de bootstrap do repositório `GenDecisions`: perguntado diretamente onde o GenDecisions se encaixa na composição canônica, o owner confirmou "módulo de uso #9, standalone" — decisão registrada em `GenMCE/decisoes/DP-001-gendecisions-modulo-de-uso-9.md` e refletida em `GenMCE/COMPOSICAO-CANONICA.md` revisão 3. Essa confirmação foi apresentada ao owner lado a lado com esta `DP-001` (que havia deixado a questão deliberadamente aberta) e supera explicitamente este ponto para GenDecisions; não altera a decisão sobre MicroLLM Aluno, que permanece fora da composição canônica. A adoção parcial do documento V3 neste repositório (GenCorpChat) e a exclusão de ambos de suas dependências diretas continuam valendo como decidido acima.
