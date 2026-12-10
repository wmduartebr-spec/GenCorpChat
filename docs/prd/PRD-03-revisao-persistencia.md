# PRD-03 · Revisão humana, classificação e retorno ao AKL

| Campo | Conteúdo |
|---|---|
| Produto / dono | GenCorpChat; autoridades externas preservadas abaixo |
| Origem | Consolidado de 09/12/2026, fontes próprias e unidades históricas em COBERTURA.json |
| Documento par | [docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md](../../docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md) |
| Estado documental | Em revisão; detalhamento de capacidades, mantendo status normativo de cada fonte |
| Estado de entrega | Código/evidência existentes não reexecutados; integração, homologação e operação não inferidas |
| Revisão | 2026-12-09, conversão por capacidade solicitada por William |

## 1. Problema e contexto

Validadores precisam decidir sobre candidatos sem confundir aprovação humana e gravação confirmada na memória.

## 2. Objetivos e escopo

Concluir a jornada descrita na seção 4 com resultado rastreável, incluindo os erros materiais. Os RF originais da seção 5 definem o limite do recorte. Fontes históricas complementam análise; conflitos e propostas continuam sujeitos à decisão do responsável. Este PRD não libera onda, provedor, infraestrutura ou dependência nova.

## 3. Atores e regras

| Ator | Consulta / execução | Limite |
|---|---|---|
| Pessoa usuária/consumidor | Inicia tarefa e verifica resultado autorizado | Persona não concede papel nem acesso |
| Curador/analista/revisor | Avalia evidência e propõe/corrige conforme contrato | Não amplia audiência ou substitui autorização |
| Administrador | Configura valores de produto permitidos no seu escopo | Autoridade conferida no backend |
| Operador | Diagnostica e recupera operações permitidas | Não recebe acesso irrestrito ao conteúdo |

Sem ACK de admissão não mostrar persistida. Recusa ou timeout mantém pendência reconciliável. DP-009 e contrato de reentrada conservam gates próprios.

## 4. Jornada, telas e configuração

Abrir candidato e evidências; validar, corrigir, rejeitar ou Classificar; informar justificativa quando exigida e acompanhar envio/ACK separadamente. Reclassificação apresenta nível anterior e novo e mantém atribuição.

Configuração específica: Classificação, justificativa, destino autorizado e versão do candidato. Revisor autorizado pelo backend; valores de classe são os contratados, sem escala local concorrente.

| Campo obrigatório de cada controle | Regra aplicável |
|---|---|
| Dono e superfície | Backend GenCorpChat para capacidades próprias; apresentação no produto/superfície consumidora autorizada, com contexto da Mesa Única |
| Escopo e tipo | Exibir pessoa/tenant/ambiente e tipo/unidade de cada valor descrito acima; nunca derivar escopo da preferência de idioma |
| Valor e precedência | Mostrar atual, proposto e efetivo; política obrigatória > preferência > padrão contratado; ausência de default fica explícita |
| Permissão e validação | Consultar/alterar somente conforme contrato do backend; validar antes do envio e exibir erro associado ao campo |
| Impacto e aplicação | Informar alvo e instante de aplicação; aplicado, pendente, reinício necessário ou falha somente quando retornados pelo contrato |
| Segredo | Referência mascarada, nunca recuperação do valor na UI ou no erro |
| Concorrência | Usar revisão/versão do contrato existente; recusar sobrescrita silenciosa; se contrato não define controle, lacuna bloqueia mutação concorrente |
| Recuperação | Reabrir valor confirmado, preservar apenas rascunho autorizado não sensível e reconciliar resultado desconhecido antes de repetir efeito |

Carregando, vazio, parcial, negado, indisponível, sessão expirada, conflito e sucesso precisam distinguir a causa real. Resposta atrasada após troca de tenant é descartada; duas abas não podem misturar contextos. Cancelar/desfazer só é oferecido quando suportado pelo backend. Bootstrap anterior à UI requer instalador/host responsável; a ausência dessa jornada permanece pendência de operação.

### 4.1 Controles da revisão e confirmação

Fontes: GCC-P04-R03/R07 e GCC-P05-R02/R05/R09. Ações têm efeitos distintos: Validar registra aprovador/instante/escopo; Corrigir cria nova versão ligada à anterior; Rejeitar exige motivo e bloqueia reuso até nova revisão, sem apagar trilha. Classificar é ação contextual no selo de confidencialidade do trecho/citação: abre seletor do novo nível e justificativa obrigatória, registra ator e nível anterior/novo. Não criar quarto botão primário como substituto dessa jornada.

A ação de efeito “Aprovar e persistir” abre confirmação com resumo, visibilidade e hash da ação idêntico ao validado no servidor; após confirmação o botão trava. A interface mostra desfecho humano separado do estado de entrega; rejeitada não recebe estado de entrega.

Aceites RF-PRD-05/06/08: sem justificativa, rejeição e classificação não submetem; com justificativa, classificação registra antes/depois e permanece alcançável por teclado. Corrigir não apaga a versão anterior. Duplo clique na confirmação produz um efeito; ausência de ACK continua `aprovada-pendente`. Decisões concorrentes sobre a mesma claim bloqueiam a segunda ou exigem reconciliação explícita (GCC-P04-R07).

## 5. Requisitos funcionais e IDs preservados

### RF-PRD-05 — Revisão humana (P0)

- Requisito: Disponibilizar validar, corrigir, rejeitar e classificar com atribuição.
- Aceite observável: Rejeição e reclassificação exigem justificativa conforme os requisitos do pacote.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-06 — Persistência de volta (P0)

- Requisito: Separar desfecho humano do estado de entrega ao GenAKLmm.
- Aceite observável: Sem ack de admissão não mostrar persistida; indisponibilidade conserva pendência.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-08 — Classificar acessível (P0)

- Requisito: Expor reclassificação contextual com nível anterior/novo e justificativa.
- Aceite observável: Usuário de teclado encontra a ação e entende o resultado registrado.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


Todos estes RF vinculam PU-03, PU-09–14 nas jornadas e configuração; PU-01/02/04/05/08/15 em sua apresentação gráfica. PU-06 aplica a timestamps/agendas; PU-07 aplica a valores monetários. Ausência de função financeira torna PU-07 N/A neste recorte, exceto se um RF acima tratar custo/valor. Nenhum N/A dispensa a revisão de aplicabilidade.

## 6. Requisitos transversais

Autorização atual antes de ler/mutar; isolamento também em contagens, identificadores, caches, exportação e trilha. Registrar correlação, versão e instante seguros sem conteúdo privado. UI reutiliza tokens aprovados e testa teclado, foco, rótulo/erro, contraste, zoom/reflow e leitor de tela; teste automático isolado não prova WCAG 2.2 AA. Idiomas e metas são os contratados, com lacunas explícitas quando ausentes.

## 7. Aceite positivo, negativo e recuperação

| Cenário | RF | Resultado esperado e evidência necessária |
|---|---|---|
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-05 | Rejeição e reclassificação exigem justificativa conforme os requisitos do pacote. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-06 | Sem ack de admissão não mostrar persistida; indisponibilidade conserva pendência. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-08 | Usuário de teclado encontra a ação e entende o resultado registrado. Captura/trace e dados de entrada vinculados ao candidato. |
| Negativo de domínio | PRD-05, PRD-06, PRD-08 | Sem ACK de admissão não mostrar persistida. Recusa ou timeout mantém pendência reconciliável. DP-009 e contrato de reentrada conservam gates próprios. Verificar recusa/lacuna com evidência; nunca completar estado por plausibilidade. |
| Isolamento e expiração | Todos | Negar ator sem autorização sem revelar recurso; expirar sessão durante tarefa e descartar resposta do contexto anterior, incluindo duas abas. |
| Concorrência e falha parcial | RF com alteração/efeito | Duas edições da mesma versão não sobrescrevem silenciosamente; dependência indisponível não aparece como sucesso. Evidenciar versão e erro seguro. |
| Recuperação após timeout | RF com efeito | Consultar/reconciliar estado confirmado antes de repetir; não duplicar efeito nem apagar pendência. Quando contrato de reconciliação faltar, registrar bloqueio do recorte. |
| Experiência gráfica | Todos com apresentação | Executar a jornada da seção 4 em claro/escuro, idiomas entregues, teclado/leitor de tela, desktop e reflow. Registrar sucesso/tempo/erros com baseline. |

## 8. Dependências e integração

Core0 mantém identidade/tenant/autorização; GenCorpChat mantém apenas sua responsabilidade. Dependências específicas estão nos documentos pares e nas fontes abaixo. Usar versão/schema ratificado do produtor; nome de API não cria endpoint. Indisponibilidade conserva distinção de vazio/negado e bloqueia só o passo dependente. Aceite bilateral exige produtor e consumidor reais em candidato exato, incluindo negação e recuperação; FAKE não fecha integração.

## 9. Pendências, riscos e decisões

- Contratos e superfícies ainda não implementados continuam pendentes. Completar somente o recorte necessário antes da construção/aceite; não exigir todo roadmap para tarefa independente.
- Evidência histórica não foi reexecutada. Aprovação de conteúdo não prova implementação; revisão editorial não supera RETER nem muda proposta para aceita.
- Divergências do corpus ficam nas unidades abaixo com status original. Arquiteto/produtor resolve contrato; William decide produto; homologador verifica candidato.

## 10. Rastreabilidade e estado

COBERTURA.json liga RF originais, fontes com hash e unidades do legado a este PRD. O documento par mantém seus IDs/cenários, que não são renumerados. Testes/SHAs citados nas fontes são históricos; veredito desta conversão é somente **documentado, em revisão**. I/T/integração/homologação/operação não foram reavaliados.

### Fontes próprias e documentos pares adicionais

- [docs/decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md](../../docs/decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md) — decisao; SHA-256 `4ba4ac24b0d143028a5f443be3c399e4d03380f7bbce733a917d0d3bcc332d48`.
- [docs/decisoes/DP-009-ledger-hitl-proprio-do-projeto.md](../../docs/decisoes/DP-009-ledger-hitl-proprio-do-projeto.md) — decisao; SHA-256 `26dc34604877ade52052721b3be244aeb132d700d96eb700ee24fa33d90df2a5`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P04-v2.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P04-v2.md) — decisao; SHA-256 `fc8befcd4b33cc98add2ea6369d3dda9d5e6b71f92c19b8d6a14b9512261675e`.
- [docs/decisoes/DP-005-persistencia-ingest-govern-adiada-ate-rota-publica.md](../../docs/decisoes/DP-005-persistencia-ingest-govern-adiada-ate-rota-publica.md) — decisao; SHA-256 `e793a36f72a0b7844999ddd06a2ca523c6d709893835cfbcb64db1f657fbafd8`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P04-v3.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P04-v3.md) — decisao; SHA-256 `70b151f8b8b4d79a1144a0a7e1d23e480d68e7331b665d59414f3fec3f6cd6d8`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P04-v4.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P04-v4.md) — decisao; SHA-256 `55b8ed4dce3a0cf9561e53e8ebbc43e90abe733f39e2455202a09053de15af47`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P04.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P04.md) — decisao; SHA-256 `c281776727d7aef2b1322b460f48818b8835870b3beae9c76bbcecf5eb509a6f`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P04-v5.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P04-v5.md) — decisao; SHA-256 `3a23de359839e4decff94c483b8b38d90a7cd4febdb0e3e6a6a1e62b34171958`.
- [docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md](../../docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md) — especificacao_ou_contexto; SHA-256 `17b0539a0ad4f6a3bb0231a55cea24e0dfe4f0890b4beddba167bf8699aca9d1`.

### Unidades do legado com destino neste recorte


## 11. Obrigações do documento par neste recorte

IDs, conteúdo e estado da fonte são preservados. Comandos e resultados históricos não foram executados nesta revisão. Linhas de parecer e inventário ficam em `evidencias_historicas_indexadas` da COBERTURA, não são requisitos funcionais.

### docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md

- Linha 58:  GCC-P04-R01  ·  Rascunho com pelo menos uma claim candidata (de GCC-P01/GCC-P02 e, quando houver, de GCC-P03) gera uma decisão HITL pendente, com todas as claims, seus chunk_ids e a marca `is_external` de cada uma preservada sem perda  ·  válido → decisão pendente criada  ·  gate funcional: **PENDENTE** (sem código, não executável). Planejado para fase RED: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_draft_with_candidate_claims_creates_pending_hitl_decision`  ·  DP-001 
- Linha 59:  GCC-P04-R02  ·  Rascunho sem nenhuma claim candidata não oferece decisão HITL (não é erro — não há o que validar)  ·  vazio → nenhuma decisão oferecida, sem erro  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_draft_without_candidate_claims_offers_no_hitl_decision`  ·  DP-001 
- Linha 60:  GCC-P04-R03  ·  Decisão "Validar" (aprovar) registra aprovador, timestamp e escopo exato do que foi aprovado; decisão "Corrigir" cria uma nova versão da claim com trilha para a anterior, sem apagar o rascunho original; decisão "Rejeitar" registra o motivo e marca a claim para nunca ser reutilizada sem nova revisão; decisão "Classificar" registra a classificação humana de confidencialidade e ela vence a automática, com a justificativa — as quatro ações da tabela da seção 20 do documento-fonte (linha 722-728), sem fundir nenhum par  ·  válido → cada ação com o efeito distinto correspondente  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_each_hitl_action_produces_its_distinct_recorded_effect`  ·  DP-001 
- Linha 61:  GCC-P04-R04  ·  Claim aprovada monta o payload de proveniência completo (conversa como Fonte, chunk(s) validado(s), claim validada, validador humano como atributo) antes de ser entregue ao dono real de persistência; payload incompleto (faltando qualquer um desses quatro campos) nunca é entregue  ·  válido → payload completo; inválido → bloqueado antes da entrega  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_approved_claim_builds_complete_provenance_payload_or_blocks`  ·  DP-001 
- Linha 62:  GCC-P04-R05  ·  Enquanto o GenAKLmm não expuser rota pública de Ingest→Govern (dependência bloqueante, cabeçalho), toda claim com desfecho `validada`/`corrigida`/`classificada` fica com estado de entrega `aprovada-pendente` (vocabulário de R07) — nunca é descartada, nunca é falsamente marcada como `persistida`  ·  desfecho não-rejeitado + dependência externa indisponível → `aprovada-pendente`, nunca perdida nem fingida  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_approved_decision_without_downstream_route_stays_pending_never_discarded_never_faked`  ·  DP-005 
- Linha 63:  GCC-P04-R06  ·  Decisão "Rejeitar" bloqueia reutilização da claim rejeitada em qualquer resposta futura, até nova revisão humana explícita  ·  rejeitado → bloqueado para reutilização  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_rejected_claim_blocks_reuse_until_new_review`  ·  DP-001 
- Linha 64:  GCC-P04-R07  ·  Registro durável da decisão HITL vive em ledger próprio do projeto GenCorpChat (seção 3), nunca no GenAKLmm nem em fila do Event Fabric; cada registro distingue dois campos independentes — **achado de homologação rasa (rodada 3, 2026-11-23, canal Arquiteto Revisor): a revisão anterior confundia os dois num só enum de três valores, que não cobria `rejeitada` nem distinguia `corrigida`/`classificada`, corrigido aqui**: (a) **desfecho da decisão humana** (R03), exatamente um de `validada`/`corrigida`/`rejeitada`/`classificada`; (b) **estado de entrega ao GenAKLmm**, aplicável só quando o desfecho produz uma claim a persistir (`validada`, `corrigida` ou `classificada` — nunca `rejeitada`, que é terminal por R06 e não entra na entrega), exatamente um de `aprovada-pendente` (aguardando rota), `negada-pela-autorização` (PDP do GenCore0 nega a admissão, quando a rota existir) ou `persistida` (só após confirmação/ack do GenAKLmm, nunca inferido). Schema versionado (claim_id, desfecho, estado de entrega quando aplicável, ator, timestamp, escopo/versão exata da claim decidida). Duas decisões concorrentes sobre a mesma claim nunca produzem registros conflitantes silenciosos — a segunda é bloqueada ou exige reconciliação explícita  ·  válido → um registro consistente por claim, com os dois campos coerentes entre si (`rejeitada` nunca tem estado de entrega); concorrência → segunda decisão bloqueada/reconciliada, nunca sobrescrita silenciosa  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_ledger_separates_human_outcome_from_delivery_state_and_rejects_conflicting_concurrent_records`  ·  DP-009 

## 13. Prontidão para execução e lacunas do recorte

Os RF do consolidado foram transpostos com seus IDs. Requisitos das SDDs permanecem identificados na seção 11 e em `requisitos_fontes`/`requisitos_fontes_nao_transpostos_em_rf_prd` da COBERTURA; não foram convertidos artificialmente em uma segunda numeração. O contrato par governa campos, limites e estados técnicos.

A jornada e as regras específicas acima orientam a entrega; onde a fonte ainda não fixa schema, default, concorrência ou contrato de retorno, o passo correspondente permanece pendente antes da construção. Esses pontos não bloqueiam tarefas independentes já autorizadas. Para fechamento, ligar cada cenário a versão de contrato, código, evidência e candidato exato; o presente texto não declara os critérios executados.
