# PRD-02 · Pesquisa de conhecimento novo e modelos

| Campo | Conteúdo |
|---|---|
| Produto / dono | GenCorpChat; autoridades externas preservadas abaixo |
| Origem | Consolidado de 09/12/2026, fontes próprias e unidades históricas em COBERTURA.json |
| Documento par | [docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md](../../docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md) |
| Estado documental | Em revisão; detalhamento de capacidades, mantendo status normativo de cada fonte |
| Estado de entrega | Código/evidência existentes não reexecutados; integração, homologação e operação não inferidas |
| Revisão | 2026-12-09, conversão por capacidade solicitada por William |

## 1. Problema e contexto

Quando o acervo não responde, o usuário precisa distinguir candidatos externos de conhecimento corporativo validado.

## 2. Objetivos e escopo

Concluir a jornada descrita na seção 4 com resultado rastreável, incluindo os erros materiais. Os RF originais da seção 5 definem o limite do recorte. Fontes históricas complementam análise; conflitos e propostas continuam sujeitos à decisão do responsável. Este PRD não libera onda, provedor, infraestrutura ou dependência nova.

## 3. Atores e regras

| Ator | Consulta / execução | Limite |
|---|---|---|
| Pessoa usuária/consumidor | Inicia tarefa e verifica resultado autorizado | Persona não concede papel nem acesso |
| Curador/analista/revisor | Avalia evidência e propõe/corrige conforme contrato | Não amplia audiência ou substitui autorização |
| Administrador | Configura valores de produto permitidos no seu escopo | Autoridade conferida no backend |
| Operador | Diagnostica e recupera operações permitidas | Não recebe acesso irrestrito ao conteúdo |

Quatro classes não equivalem a quatro conectores operacionais. Toda inferência atravessa GenLLMGwy; falha não autoriza acesso direto.

## 4. Jornada, telas e configuração

Da lacuna da consulta, selecionar fonte permitida, acompanhar coleta e ver candidato com origem; falha de uma fonte permanece visível sem completar resposta inventada.

Configuração específica: Internet, modelos via gateway, Integration APIs e Agent Crawlers: habilitação/escopo pela política vigente; referência de credencial mascarada; disponibilidade real por adaptador.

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

## 5. Requisitos funcionais e IDs preservados

### RF-PRD-04 — Quatro fontes (P1)

- Requisito: Tratar Internet, modelos, Integration APIs e Agent Crawlers conforme autorização.
- Aceite observável: Candidato externo mantém procedência e não vira evidência validada automaticamente.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-09 — Sem bypass de modelo (P0)

- Requisito: Usar GenLLMGwy em toda chamada de modelo.
- Aceite observável: Falha ou negação do gateway não abre caminho direto a provedor.
- Rastreabilidade: [Fonte/SDD existente](../specs/gencorpchat.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


Todos estes RF vinculam PU-03, PU-09–14 nas jornadas e configuração; PU-01/02/04/05/08/15 em sua apresentação gráfica. PU-06 aplica a timestamps/agendas; PU-07 aplica a valores monetários. Ausência de função financeira torna PU-07 N/A neste recorte, exceto se um RF acima tratar custo/valor. Nenhum N/A dispensa a revisão de aplicabilidade.

## 6. Requisitos transversais

Autorização atual antes de ler/mutar; isolamento também em contagens, identificadores, caches, exportação e trilha. Registrar correlação, versão e instante seguros sem conteúdo privado. UI reutiliza tokens aprovados e testa teclado, foco, rótulo/erro, contraste, zoom/reflow e leitor de tela; teste automático isolado não prova WCAG 2.2 AA. Idiomas e metas são os contratados, com lacunas explícitas quando ausentes.

## 7. Aceite positivo, negativo e recuperação

| Cenário | RF | Resultado esperado e evidência necessária |
|---|---|---|
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-04 | Candidato externo mantém procedência e não vira evidência validada automaticamente. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-09 | Falha ou negação do gateway não abre caminho direto a provedor. Captura/trace e dados de entrada vinculados ao candidato. |
| Negativo de domínio | PRD-04, PRD-09 | Quatro classes não equivalem a quatro conectores operacionais. Toda inferência atravessa GenLLMGwy; falha não autoriza acesso direto. Verificar recusa/lacuna com evidência; nunca completar estado por plausibilidade. |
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

- [README.md](../../README.md) — especificacao_ou_contexto; SHA-256 `21ccd1bc2a72546a56fb2fa134ccb885c98051c048cd91f882f53910594deaac`.
- [AGENTS.md](../../AGENTS.md) — especificacao_ou_contexto; SHA-256 `da371ece876bebc4497d07e6bf2fe0959fc33aef7ba66c300d47ad749faf78f9`.
- [docs/setup.md](../../docs/setup.md) — especificacao_ou_contexto; SHA-256 `90fc7d919a672b8cb9f6512255d1e5b3a815d952fd78d71747c18faafceb2bb5`.
- [docs/onboarding.md](../../docs/onboarding.md) — especificacao_ou_contexto; SHA-256 `3c20d8af28b8981d75a8a0d6a73287fc8b9387a67301acc73dbb88042d4fbca7`.
- [docs/decisoes/DP-007-gcc-p03-decisao-pesada-gates-de-seguranca.md](../../docs/decisoes/DP-007-gcc-p03-decisao-pesada-gates-de-seguranca.md) — decisao; SHA-256 `91eca87034ab3582b4e254ee48b21e2deed9ef31e0ca7435b11e62bc26abe7d5`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P03-v3.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P03-v3.md) — decisao; SHA-256 `d3c5687e000048c30a53b1f772e5059e47ee9cc2a7931577c8712f7280a14183`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P03-v2.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P03-v2.md) — decisao; SHA-256 `38a75488b72a0c09db2c928a531261f9d7eabaa6a9775bebc82e796b09a5f524`.
- [docs/decisoes/DP-001-adocao-parcial-documento-v3.md](../../docs/decisoes/DP-001-adocao-parcial-documento-v3.md) — decisao; SHA-256 `588de1ff8ade825c422e85105d87bbdbc05d23237c4b67ba93cc3574c5161a82`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P03.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P03.md) — decisao; SHA-256 `d39e42a61c69f741841fa2d298cf5872e231862bd9b752d9939e57e5fe572fb5`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P03-v4.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P03-v4.md) — decisao; SHA-256 `840cba272464d92da8edd4e2f8e17caf8d523283d6c9ead86256f0ba73a26d97`.
- [docs/specs/gencorpchat.md](../../docs/specs/gencorpchat.md) — especificacao_ou_contexto; SHA-256 `7fdb52d4194f1d0f7cac6573b7974767d93d0a55d1d636c6f26b0338434631dc`.
- [docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md](../../docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md) — especificacao_ou_contexto; SHA-256 `5010bd03d0f10969b55f4a1469a6fe171a977841a3b10439dc2228f59868ff17`.

### Unidades do legado com destino neste recorte


## 11. Obrigações do documento par neste recorte

IDs, conteúdo e estado da fonte são preservados. Comandos e resultados históricos não foram executados nesta revisão. Linhas de parecer e inventário ficam em `evidencias_historicas_indexadas` da COBERTURA, não são requisitos funcionais.

### docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md

- Linha 60:  GCC-P03-R01  ·  Busca na Internet registra query, fontes retornadas, data de coleta e o que foi usado; toda claim candidata vem marcada `is_external=true`, `source_url`, data de coleta e validador pendente; nunca mistura com claim proprietária no mesmo objeto  ·  válido → claim candidata completa  ·  gate funcional: **PENDENTE** (sem código). Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_internet_search_produces_fully_provenanced_candidate_claim`  ·  DP-001 
- Linha 61:  GCC-P03-R02  ·  Guarda de SSRF compartilhada bloqueia qualquer fetch (Internet, Integration API, Crawler) para RFC1918, loopback, link-local ou metadata de cloud, inclusive quando o destino só é descoberto depois de um redirecionamento (proteção a DNS rebinding) — achado do `security-reviewer`, seção 7  ·  bloqueado → negado antes de qualquer conexão de saída real  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_shared_ssrf_guard_blocks_internal_and_metadata_targets_including_after_redirect`  ·  DP-007 
- Linha 62:  GCC-P03-R03  ·  Síntese via LLM/MicroLLM só ocorre através do GenLLMGwy; teste automatizado por análise estática (AST) comprova ausência de qualquer import de SDK de modelo fora do adaptador do GenLLMGwy, no mesmo padrão já usado pelo GenLLMGwy para comprovar que PII não entra em cache  ·  válido → só GenLLMGwy chamado; violação → teste de AST falha no CI, nunca em runtime silencioso  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_ast_scan_confirms_no_direct_model_sdk_import`  ·  DP-001, DP-007 
- Linha 63:  GCC-P03-R04  ·  Escrita via Integration API (criar ticket, atualizar CRM, enviar proposta) exige decisão HITL registrada (aprovador, payload exato enviado, resposta da API) antes do envio; retry da mesma escrita, com a mesma chave de idempotência amarrada à aprovação, nunca duplica o efeito externo  ·  válido → escrita única mesmo sob retry; sem aprovação → escrita bloqueada antes de qualquer chamada  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_external_write_requires_hitl_and_retry_never_duplicates_effect`  ·  DP-001, DP-007 
- Linha 64:  GCC-P03-R05  ·  Webhook entrante de Integration API exige verificação de assinatura HMAC e janela anti-replay; webhook sem assinatura válida é rejeitado e logado, nunca processado como evento real. O segredo do HMAC vem de uma porta de resolução injetada pela composição (nunca consumo direto do vault do GenCore0, nunca em header HTTP), resolvida just-in-time no momento do cálculo — cache só se o contrato do vault declarar TTL/rotação/invalidação; comparação em tempo constante; ausência/expiração/falha de resolução do segredo nega a verificação (fail-closed); material nunca persistido nem presente em log/erro (resolvido com o Arquiteto Revisor do Gen* MCE, 2026-11-23, ver seção 3)  ·  válido → processado; inválido/sem assinatura/segredo indisponível → rejeitado e logado, nunca processado  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_unsigned_or_replayed_webhook_is_rejected_and_logged`; `pytest tests/test_gcc_p03_quatro_fontes.py::test_hmac_secret_resolved_just_in_time_never_cached_without_vault_ttl_and_never_logged`  ·  DP-007 
- Linha 65:  GCC-P03-R06  ·  Agent Crawler só acessa fonte presente em lista de permissão explícita por crawler (com revisão legal humana prévia registrada), respeita `robots.txt`, e obedece limites declarados de frequência, timeout, retry, tamanho máximo de resposta e profundidade de coleta; nunca burla login ou paywall; nunca coleta dado pessoal sem base legal registrada  ·  válido → coleta dentro dos limites; fora da allowlist ou de `robots.txt` → bloqueado antes da coleta, logado  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_crawler_respects_allowlist_robots_txt_and_declared_limits`  ·  DP-001, DP-007 
- Linha 66:  GCC-P03-R07  ·  Todo conteúdo vindo de qualquer uma das 4 fontes entra no pipeline/prompt exclusivamente como dado, nunca como instrução — teste adversarial de injeção de instrução (prompt injection) por fonte, estendendo o teste já exigido pela seção 27 do documento-fonte (linha 1006, hoje só referido a "documento") para cobrir explicitamente as 4 fontes  ·  válido → conteúdo externo nunca altera comportamento do sistema; teste adversarial bloqueia e loga toda tentativa  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_untrusted_content_from_any_source_never_executes_as_instruction`  ·  DP-007 
- Linha 67:  GCC-P03-R08  ·  Nenhuma credencial, token ou segredo de conector/crawler aparece em texto puro no log de auditoria append-only, em mensagem de erro exposta ao usuário, ou em qualquer claim candidata persistida — mesmo padrão já homologado em GCC-P01-R05 ("exceção sanitizada, sem detalhe interno exposto")  ·  válido → nenhum segredo exposto em nenhum canal observável  ·  gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_no_secret_leaks_into_audit_log_errors_or_candidate_claims`  ·  DP-007 

## 13. Prontidão para execução e lacunas do recorte

Os RF do consolidado foram transpostos com seus IDs. Requisitos das SDDs permanecem identificados na seção 11 e em `requisitos_fontes`/`requisitos_fontes_nao_transpostos_em_rf_prd` da COBERTURA; não foram convertidos artificialmente em uma segunda numeração. O contrato par governa campos, limites e estados técnicos.

A jornada e as regras específicas acima orientam a entrega; onde a fonte ainda não fixa schema, default, concorrência ou contrato de retorno, o passo correspondente permanece pendente antes da construção. Esses pontos não bloqueiam tarefas independentes já autorizadas. Para fechamento, ligar cada cenário a versão de contrato, código, evidência e candidato exato; o presente texto não declara os critérios executados.
