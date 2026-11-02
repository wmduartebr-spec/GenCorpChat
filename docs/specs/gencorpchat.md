# GenCorpChat — especificação de entrada

**Status:** fundação documental; não é implementação nem homologação.

## 1. Propósito

Organizar a construção do agente autônomo GenCorpChat a partir de especificações de referência capturadas do MCE, preservando o material original e mantendo rastreabilidade para cada decisão. O MCE não é dependência do produto.

## 2. Definição de produto

As fontes capturadas do MCE descrevem o **Chat Corporativo e KMS** como a capacidade de oferecer conversação corporativa contextualizada, busca e recuperação de conhecimento, respostas fundamentadas em fontes autorizadas, memória organizacional e acesso governado a documentos, decisões, processos e evidências. O GenCorpChat adota esses requisitos como referência de produto, mas os implementará por meio dos módulos Gen aprovados.

O texto integral está em [`mce-product-definition-commercial.md`](../sources/mce/mce-product-definition-commercial.md). Esta seção é um índice, não uma substituição da fonte.

## 3. Fronteira arquitetural

O GenCorpChat é uma superfície e um agente autônomo. A arquitetura integral em [`mce-arquitetura-tres-planos-design.md`](../sources/mce/mce-arquitetura-tres-planos-design.md) é referência histórica para relações entre meios de entrega, UI, módulos funcionais, contexto, gateways, decisão, workflow e eventos; ela não autoriza importar a arquitetura do MCE para o runtime do GenCorpChat.

### 3.1 Dependências diretas previstas

| Módulo | Papel previsto | Estado neste repositório |
|---|---|---|
| **GenCore** | Núcleo, identidade, tenancy, autorização e efeitos governados | Dependência alvo; contrato ainda não validado aqui |
| **GenLLMGwy** | Inferência, modelos e roteamento governado | Dependência alvo; contrato ainda não validado aqui |
| **GenAKLmm** | Memória corporativa, recuperação contextual e proveniência | Dependência alvo; contrato ainda não validado aqui |

O MCE, seus módulos, Event Fabric, RabbitMQ e Redis não fazem parte da lista de dependências do GenCorpChat.

Pontos que precisam permanecer explícitos durante a implementação:

- superfície não é capacidade e canal não altera permissão;
- a UI não fala diretamente com o Coordinator;
- módulos declaram a operação, o teto de efeito, a necessidade de contexto e a exigência de aprovação;
- o PDP decide uma vez e as portas verificam localmente a decisão assinada;
- a necessidade de contexto deve ser atendida pelo contrato aprovado do GenAKLmm;
- a inferência deve atravessar o GenLLMGwy, sem caminho paralelo não governado;
- autorização e efeitos devem atravessar o GenCore;
- não há adoção do barramento do MCE neste escopo.

Esses pontos devem ser conferidos no texto integral e nos ADRs, não tratados como implementação presente.

## 4. Decisões vinculantes relacionadas

- [ADR-000](../sources/mce/adrs/ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md): fronteira de perguntas abertas, efeitos fechados e medição.
- [ADR-096](../sources/mce/adrs/ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md): absorção governada do parque existente e relação com Chat Corporativo.
- [ADR-033](../sources/mce/adrs/ADR-033-on-premises-data-plane-documentos-e-memoria-confidencial-do-workforce.md): plano de dados on-premises e memória confidencial.
- [ADR-053](../sources/mce/adrs/ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md): caminho único governado para provedores de modelo.
- [ADR-080](../sources/mce/adrs/ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md): fonte de permissão.
- [ADR-081](../sources/mce/adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md): fronteira entre Core, camada de dados e módulo.
- [ADR-084](../sources/mce/adrs/ADR-084-reconciliacao-do-barramento-redis-streams-e-scheduler-rabbitmq-outbox-e-o-barramento.md): referência histórica de barramento, outbox e scheduler; não é dependência do GenCorpChat.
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
