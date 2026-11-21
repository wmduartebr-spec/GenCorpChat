# GenCorpChat (Gen-MindChat) — especificação de entrada

**Status:** especificação de produto ativa. Parte do produto (GCC-P01) já está construída e homologada, fora deste repositório publicado. Ver `docs/specs/packages/` para os pacotes SpecDD.

## 1. Propósito

Organizar a construção do agente Gen-MindChat (diretório `GenCorpChat`) a partir de duas famílias de fonte: a definição comercial e arquitetura do MCE original (`docs/sources/mce/`) e a visão de KMS JIT do documento `docs/sources/genaklmm-corpchat-decisions-v3/` (adoção parcial, [`DP-001`](../decisoes/DP-001-adocao-parcial-documento-v3.md)). O MCE não é dependência do produto.

## 2. Definição de produto

O Gen-MindChat é um **KMS orientado por IA**, não apenas um chat:

- **Retrieve Governed Info** do GenAKLmm — busca híbrida (vetor, BM25, grafo, temporal) dentro do subgrafo visível ao usuário, fundida por RRF, nunca filtrada depois da geração.
- **Distribuir JIT**: ao abrir uma tarefa (ticket, contrato, reunião), entregar automaticamente o pacote de conhecimento relevante — precedentes, contrato, decisão passada, risco — sem busca manual.
- **Criar conhecimento novo** quando a memória tem lacuna, a partir de 4 fontes governadas: Internet, LLMs/MicroLLMs via GenLLMGwy, Integration APIs e Agent Crawlers.
- **Validar com HITL**: conhecimento novo de alto impacto (contrato, finança, dado Regulado) nunca persiste sem validação humana.
- **Persistir de volta** no GenAKLmm via o pipeline Ingest→Govern dele, com a conversa como Fonte e o validador como atributo de proveniência.

O texto integral das duas fontes está em [`mce-product-definition-commercial.md`](../sources/mce/mce-product-definition-commercial.md) (posicionamento original) e em [`document-high-res.md`](../sources/genaklmm-corpchat-decisions-v3/document-high-res.md) seções 15–20 e 26–31 (KMS JIT). Esta seção é um índice, não uma substituição das fontes.

## 3. Fronteira arquitetural

O GenCorpChat é uma superfície e um agente autônomo. Não possui banco de grafo, vetor, cache de memória ou policy store próprios que contornem GenAKLmm/GenCore — toda inteligência e governança vêm das dependências.

### 3.1 Dependências diretas previstas

| Módulo | Papel previsto | Estado neste repositório |
|---|---|---|
| **GenCore** | Núcleo, identidade, tenancy, autorização e efeitos governados | Resolver de tenant consumido por GCC-P01 (`authenticated_input_resolver`); contrato formal ainda não versionado aqui |
| **GenLLMGwy** | Único caminho para qualquer chamada de modelo | `GenLLMGwyClient` consumido por GCC-P01; contrato formal ainda não versionado aqui |
| **GenAKLmm** | Memória corporativa, recuperação contextual, proveniência; destino da persistência de volta | `ContextBroker`/`build_mind_chat_endpoint` consumido por GCC-P01 (release 0.1.0 do GenAKLmm); contrato de Ingest→Govern ainda não consumido (necessário a partir de GCC-P04) |

O MCE, seus módulos, Event Fabric, RabbitMQ e Redis não fazem parte da lista de dependências do GenCorpChat (pendência de reconciliação com `GenMCE/COMPOSICAO-CANONICA.md` §7.6, não resolvida por este documento).

Pontos que precisam permanecer explícitos durante a implementação:

- superfície não é capacidade e canal não altera permissão;
- a UI não fala diretamente com o Coordinator/decisor;
- o PDP decide uma vez e as portas verificam localmente a decisão assinada;
- a necessidade de contexto deve ser atendida pelo contrato aprovado do GenAKLmm;
- a inferência deve atravessar o GenLLMGwy, sem caminho paralelo não governado;
- autorização e efeitos devem atravessar o GenCore;
- informação externa (as 4 fontes) nunca vira fato proprietário sem validação humana e sem marca de origem (`is_external`, `source_url`, validador);
- não há adoção do barramento do MCE neste escopo.

## 4. Decisões vinculantes relacionadas

### Decisões de produto (DP)

- [DP-001](../decisoes/DP-001-adocao-parcial-documento-v3.md): adoção parcial do documento V3 — só GenCorpChat; MicroLLM Aluno fica fora da composição canônica. GenDecisions fica fora das dependências deste repositório, mas entrou na composição canônica do GenMCE como módulo #9 (`GenMCE/decisoes/DP-001-gendecisions-modulo-de-uso-9.md`, 2026-11-19, reconciliado com esta DP-001).
- [DP-002](../decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md): SpecDD cobre o produto inteiro; construção fatiada por pacote.
- [DP-003](../decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md): Gen-MindChat incorporado aos pacotes existentes, sem produto ou preço próprio.

### ADRs do MCE (fonte histórica, fronteiras ainda válidas)

- [ADR-000](../sources/mce/adrs/ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md): fronteira de perguntas abertas, efeitos fechados e medição.
- [ADR-096](../sources/mce/adrs/ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md): absorção governada do parque existente e relação com Chat Corporativo.
- [ADR-033](../sources/mce/adrs/ADR-033-on-premises-data-plane-documentos-e-memoria-confidencial-do-workforce.md): plano de dados on-premises e memória confidencial.
- [ADR-053](../sources/mce/adrs/ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md): caminho único governado para provedores de modelo — base de "GenLLMGwy é o único caminho" (seção 17 do documento V3).
- [ADR-080](../sources/mce/adrs/ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md): fonte de permissão.
- [ADR-081](../sources/mce/adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md): fronteira entre Core, camada de dados e módulo.
- [ADR-084](../sources/mce/adrs/ADR-084-reconciliacao-do-barramento-redis-streams-e-scheduler-rabbitmq-outbox-e-o-barramento.md): referência histórica de barramento, outbox e scheduler; não é dependência do GenCorpChat.
- [ADR-087](../sources/mce/adrs/ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md): PDP, PEPs e decisão assinada.
- [ADR-088](../sources/mce/adrs/ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md): autoridade de promoção e empacotamento comercial.

## 5. Pacotes SpecDD

| Pacote | Capacidade | Estado |
|---|---|---|
| [GCC-P01](packages/GCC-P01-nucleo-retrieve-governado.md) | Recuperação governada + resposta com citações | Integrada (código homologado em branch local não publicada; spec formalizada retroativamente); homologação rasa em andamento |
| [GCC-P02](packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md) | Síntese de pacote JIT sob requisição explícita (sem disparo automático — medição de 2026-11-21 não encontrou mecanismo de evento real em nenhum repositório Gen\*) | Draft — especificado, sem código; depende de GCC-P01 homologado para avançar a RED |
| GCC-P03 | 4 fontes de informação nova | Não escrito — decisão pesada (Agent Crawlers tocam robots.txt/termos de terceiros; Integration APIs têm escrita externa) |
| GCC-P04 | HITL e persistência de volta no GenAKLmm | Não escrito — depende do contrato de Ingest→Govern do GenAKLmm, a confirmar no repositório dele |
| GCC-P05 | UI/UX completa | Não escrito — bloqueado por consulta a `ux-designer`, `design-system-architect`, `a11y-architect` (spec de UI incompleta é recusada) |

## 6. Não objetivos deste documento

GenDecisions, MicroLLM Aluno, contrato formal versionado das três dependências (ainda a confirmar nos respectivos repositórios), e qualquer decisão de UI/UX além do shell mínimo já construído em GCC-P01.

## 7. Próximo passo

Medir o estado real do pipeline Ingest→Govern no repositório GenAKLmm antes de especificar GCC-P04; consultar `ux-designer` antes de especificar GCC-P05. GCC-P02 e GCC-P03 podem ser especificados em paralelo, cada um com homologação rasa própria antes de avançar para RED.
