# Mind Chat Corporativo — especificação de entrada

**Status:** fundação documental; não é implementação nem homologação.

## 1. Propósito

Organizar a construção do agente Mind Chat Corporativo a partir das especificações vigentes no MCE, preservando o material original e mantendo rastreabilidade para cada decisão.

## 2. Definição de produto

O MCE define o **Chat Corporativo e KMS** como a capacidade de oferecer conversação corporativa contextualizada, busca e recuperação de conhecimento, respostas fundamentadas em fontes autorizadas, memória organizacional e acesso governado a documentos, decisões, processos e evidências.

O texto integral está em [`mce-product-definition-commercial.md`](../sources/mce/mce-product-definition-commercial.md). Esta seção é um índice, não uma substituição da fonte.

## 3. Fronteira arquitetural

O Chat Corporativo é uma superfície externa do MCE. A arquitetura integral em [`mce-arquitetura-tres-planos-design.md`](../sources/mce/mce-arquitetura-tres-planos-design.md) define as relações entre meios de entrega, UI, módulos funcionais, Context Broker, engines, gateways, ponto de decisão, workflow durável e fabric de eventos.

Pontos que precisam permanecer explícitos durante a implementação:

- superfície não é capacidade e canal não altera permissão;
- a UI não fala diretamente com o Coordinator;
- módulos declaram a operação, o teto de efeito, a necessidade de contexto e a exigência de aprovação;
- o PDP decide uma vez e as portas verificam localmente a decisão assinada;
- o Context Broker é chamado quando a operação declara necessidade de contexto;
- LLM Gateway e MCP Gateway permanecem fronteiras distintas;
- o barramento carrega fatos após o efeito, não ordens para decidir.

Esses pontos devem ser conferidos no texto integral e nos ADRs, não tratados como implementação presente.

## 4. Decisões vinculantes relacionadas

- [ADR-000](../sources/mce/adrs/ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md): fronteira de perguntas abertas, efeitos fechados e medição.
- [ADR-096](../sources/mce/adrs/ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md): absorção governada do parque existente e relação com Chat Corporativo.
- [ADR-033](../sources/mce/adrs/ADR-033-on-premises-data-plane-documentos-e-memoria-confidencial-do-workforce.md): plano de dados on-premises e memória confidencial.
- [ADR-053](../sources/mce/adrs/ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md): caminho único governado para provedores de modelo.
- [ADR-080](../sources/mce/adrs/ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md): fonte de permissão.
- [ADR-081](../sources/mce/adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md): fronteira entre Core, camada de dados e módulo.
- [ADR-084](../sources/mce/adrs/ADR-084-reconciliacao-do-barramento-redis-streams-e-scheduler-rabbitmq-outbox-e-o-barramento.md): barramento, outbox e scheduler.
- [ADR-087](../sources/mce/adrs/ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md): PDP, PEPs e decisão assinada.
- [ADR-088](../sources/mce/adrs/ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md): autoridade de promoção e empacotamento comercial.

## 5. Rastreabilidade

| Tópico | Fonte integral | Estado neste repositório |
|---|---|---|
| Posicionamento, problema e valor | `mce-product-definition-commercial.md` | Copiado integralmente |
| Superfícies, planos e fluxo de decisão | `mce-arquitetura-tres-planos-design.md` | Copiado integralmente |
| Regra de abertura/fechamento/medição | `ADR-000...md` | Copiado integralmente |
| Absorção do parque e Chat Corporativo | `ADR-096...md` | Copiado integralmente |
| Decisões de suporte | ADRs 033, 053, 080, 081, 084, 087 e 088 | Copiados integralmente |

## 6. Não objetivos deste commit

Não há contrato de API, esquema de dados, tela, prompt operacional, escolha de modelo, integração, teste de runtime, deploy ou aprovação formal do agente.

## 7. Próximo passo

Após validação do conteúdo, decompor esta especificação em requisitos verificáveis e plano de implementação, mantendo cada requisito ligado à decisão e à evidência correspondente.
