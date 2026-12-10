# PRD-01 · Consulta citada e contexto JIT

| Campo | Conteúdo |
|---|---|
| Produto / dono | GenCorpChat; autoridades externas preservadas abaixo |
| Origem | Consolidado de 09/12/2026, fontes próprias e unidades históricas em COBERTURA.json |
| Documento par | [docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md](../../docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md) |
| Estado documental | Em revisão; detalhamento de capacidades, mantendo status normativo de cada fonte |
| Estado de entrega | Código/evidência existentes não reexecutados; integração, homologação e operação não inferidas |
| Revisão | 2026-12-09, conversão por capacidade solicitada por William |

## 1. Problema e contexto

Usuários precisam conhecimento pertinente no contexto da tarefa e precisam reconhecer informação omitida ou indisponível.

## 2. Objetivos e escopo

Concluir a jornada descrita na seção 4 com resultado rastreável, incluindo os erros materiais. Os RF originais da seção 5 definem o limite do recorte. Fontes históricas complementam análise; conflitos e propostas continuam sujeitos à decisão do responsável. Este PRD não libera onda, provedor, infraestrutura ou dependência nova.

## 3. Atores e regras

| Ator | Consulta / execução | Limite |
|---|---|---|
| Pessoa usuária/consumidor | Inicia tarefa e verifica resultado autorizado | Persona não concede papel nem acesso |
| Curador/analista/revisor | Avalia evidência e propõe/corrige conforme contrato | Não amplia audiência ou substitui autorização |
| Administrador | Configura valores de produto permitidos no seu escopo | Autoridade conferida no backend |
| Operador | Diagnostica e recupera operações permitidas | Não recebe acesso irrestrito ao conteúdo |

Pacote sob requisição não comprova KMS proativo. Copied/confirmed não prova pasted/injected; entrega externa exige confirmação própria.

## 4. Jornada, telas e configuração

Abrir tarefa e pedir pacote JIT explicitamente; validar tipo antes da busca; ler os cinco grupos com origem e estado e abrir citações. Uma entidade negada não deve ocultar falha de outra.

Configuração específica: Contexto/tipo de tarefa, entidades autorizadas e preferências de visualização. Rótulos dos cinco grupos e tipos seguem GCC-P02; não inventar gatilho proativo ou novo tipo.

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

### 4.1 Formulário e resposta JIT

Fonte: GCC-P02-R01/R02 e documento par. `tipo` é seletor fechado (`proposta`, `contrato`, `reunião`, `suporte`); `descricao` é obrigatória e não vazia; `entidades` é opcional e deve respeitar a estrutura do contrato. Não enviar busca com tipo inválido/não-string, descrição ausente/vazia ou entidades malformadas. O contrato atual é de biblioteca (`InvalidTaskContext`), não promessa de HTTP 422.

Aceite RF-PRD-02: preencher tipo `reunião` e descrição válida deve gerar ao menos uma busca governada; submeter descrição vazia ou tipo fora do enum não chama GCC-P01 e associa a correção ao campo. Aceite RF-PRD-03: resultados de entidades com negação e indisponibilidade mantêm os estados individuais; nem negação global nem sucesso ocultam a falha. Evidenciar chamadas/ausência de chamadas e renderização dos estados.

## 5. Requisitos funcionais e IDs preservados

### RF-PRD-01 — Resposta com citações (P0)

- Requisito: Reutilizar a recuperação governada do GenAKLmm.
- Aceite observável: Resposta mostra citações rastreáveis; conteúdo proibido não é exposto.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P01-nucleo-retrieve-governado.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-02 — Pacote JIT explícito (P0)

- Requisito: Montar pacote ao receber contexto de tarefa válido.
- Aceite observável: Tipo inválido falha antes de buscar; cinco grupos preservam origem e estado.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-03 — Parcialidade visível (P0)

- Requisito: Preservar falhas individuais e estados das buscas por entidade.
- Aceite observável: Mistura de negado e indisponível não vira negado global nem sucesso silencioso.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


Todos estes RF vinculam PU-03, PU-09–14 nas jornadas e configuração; PU-01/02/04/05/08/15 em sua apresentação gráfica. PU-06 aplica a timestamps/agendas; PU-07 aplica a valores monetários. Ausência de função financeira torna PU-07 N/A neste recorte, exceto se um RF acima tratar custo/valor. Nenhum N/A dispensa a revisão de aplicabilidade.

## 6. Requisitos transversais

Autorização atual antes de ler/mutar; isolamento também em contagens, identificadores, caches, exportação e trilha. Registrar correlação, versão e instante seguros sem conteúdo privado. UI reutiliza tokens aprovados e testa teclado, foco, rótulo/erro, contraste, zoom/reflow e leitor de tela; teste automático isolado não prova WCAG 2.2 AA. Idiomas e metas são os contratados, com lacunas explícitas quando ausentes.

## 7. Aceite positivo, negativo e recuperação

| Cenário | RF | Resultado esperado e evidência necessária |
|---|---|---|
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-01 | Resposta mostra citações rastreáveis; conteúdo proibido não é exposto. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-02 | Tipo inválido falha antes de buscar; cinco grupos preservam origem e estado. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-03 | Mistura de negado e indisponível não vira negado global nem sucesso silencioso. Captura/trace e dados de entrada vinculados ao candidato. |
| Negativo de domínio | PRD-01, PRD-02, PRD-03 | Pacote sob requisição não comprova KMS proativo. Copied/confirmed não prova pasted/injected; entrega externa exige confirmação própria. Verificar recusa/lacuna com evidência; nunca completar estado por plausibilidade. |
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

- [PRODUCT.md](../../PRODUCT.md) — especificacao_ou_contexto; SHA-256 `f9727e13673ed4347fe100af2dc1a962d1ab92c63820b6d75dea3beedaa44ffe`.
- [docs/architecture.md](../../docs/architecture.md) — especificacao_ou_contexto; SHA-256 `e6831679ef3b0c39d2c60f9a379de4ca51c1cfb38be04b16cfce81bf2f0c688a`.
- [docs/status_identificacao_mind_chat_canonico.md](../../docs/status_identificacao_mind_chat_canonico.md) — especificacao_ou_contexto; SHA-256 `b9b3fdda15ae2d8facff975c749217e3839a1fe109a4405fcd7073145e1ebf47`.
- [docs/decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md](../../docs/decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md) — decisao; SHA-256 `4ba4ac24b0d143028a5f443be3c399e4d03380f7bbce733a917d0d3bcc332d48`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01-v3.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01-v3.md) — decisao; SHA-256 `c91e2827b813d16a64a6fcf91ac6be4cf7c3d3cbd5fd101027fb1e8262abed9f`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01-v2.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01-v2.md) — decisao; SHA-256 `0e3f121b5311edc403a61394432d7b249a3a68bd7b511dbfb4525e81c0ddf090`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v8.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v8.md) — decisao; SHA-256 `b0fd732117c787ebfb2a5565d100d7cf18d72deb539fb6f4a50dce939a93b8c1`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01-v6.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01-v6.md) — decisao; SHA-256 `e44fa5f50b9a89d70288ad42361c29d47bb3c585871c8d269d24e0e2e25c91d8`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v7.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v7.md) — decisao; SHA-256 `0df713f51404f6c3c3feaa9cddcc802311b10d85196943eee23be2d1605e9e7b`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02.md) — decisao; SHA-256 `733f0dee8437806b0a839f9c0802feb625ef399118d84af1b116f24af71c17e6`.
- [docs/decisoes/DP-004-disparo-automatico-jit-adiado.md](../../docs/decisoes/DP-004-disparo-automatico-jit-adiado.md) — decisao; SHA-256 `688b88ff1430e2cacc0bf7344f4f004b1429859daf8c4215615e05b32a6af8e1`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v3.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v3.md) — decisao; SHA-256 `c96072596b7e66c04588cb19bb11416cdc3fa018af4b16b782b2dcfd93735f39`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v2.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v2.md) — decisao; SHA-256 `942383adba07e9cd1edca40a47bef09a9677486d43283a7ac4b62517a1ce83e9`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v6.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v6.md) — decisao; SHA-256 `7dcabc6abdf11711a3b6f883d90321b544f357a7f021f644b6ab6a7a27da3c16`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v5.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v5.md) — decisao; SHA-256 `6bfc95baa1870e4b1091c3fafd6758b3303140b52fb15a76eebaa158973603a4`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P02-v4.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P02-v4.md) — decisao; SHA-256 `1b69aa896d084fee96b09fa681d0ff7c6c0b0025a476e3225d816046d2fdb966`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01.md) — decisao; SHA-256 `de42d7707f97d0d448e04834e32c06b36c40c4c183c91bde97ead8d6356ab2bd`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01-v5.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01-v5.md) — decisao; SHA-256 `fd0dfc88e069ddab2de6a5f4eb456a971c7eaee2b546c0a84684128d153d49b1`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P01-v4.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P01-v4.md) — decisao; SHA-256 `89b09200d44266f1349e2ee6b7249ccb49f5e4045f596b69c2883b5864716414`.
- [docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md](../../docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md) — especificacao_ou_contexto; SHA-256 `a0b4883dc070c51a13d0c901f635d3fc008e5fd860559ff3679c48b8a2b4608e`.
- [docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md](../../docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md) — especificacao_ou_contexto; SHA-256 `a36397b2e259bf2063a7e648e60fea751bf4e0f387de28c2da1a0e2300d23473`.

### Unidades do legado com destino neste recorte

#### MCE-130-U06 — Contexto citado e limitado tratado como dado; copied/confirmed não prova pasted/injected, que exige evidência ou confirmação humana explícita.

Classificação original: **PARCIAL**. Conflito/superado/referência não constitui RF aceito.

Fonte: [docs/mind-cortex/desktop-bridge-design.md](<../../../GenMCE/docs/product/auditoria-legado-2026-12-09/fontes-legado/docs/mind-cortex/desktop-bridge-design.md>), linhas 647-712; 782-805; 1816-1827. SHA-256: `591aade4ba6fb587ccac1a3260fb3a7fcf0277b76ebaf1f20db4aca0d790fde2`.

Destino no PRD: PRD-01/02/03/06.

**Avaliação:** Chat cobre citação, estados e ack de persistência, mas não prova entrega manual do context pack a cliente externo. Limite do clipboard é relevante independente de topologia.

**Complemento documental proposto:** Preservar preparado/revisado/copied/entrega confirmada como estados distintos se existir exportação manual; nunca inferir paste pelo clipboard.

#### MCE-194-U02 — Chat/KMS com resposta autorizada, fonte, memória e ciclo de vida.

Classificação original: **COBERTO**. Conflito/superado/referência não constitui RF aceito.

Fonte: [docs/mind-cortex/mce-product-definition-commercial.md](<../../../GenMCE/docs/product/auditoria-legado-2026-12-09/fontes-legado/docs/mind-cortex/mce-product-definition-commercial.md>), linhas 44-48. SHA-256: `c913ca626a31d73286e420015b5cc6a607fbfe8b07b9089fb99b6d9ac18be230`.

Destino no PRD: ### PRD-01 — Resposta com citações (P0).

**Avaliação:** PRD Chat exige fonte autorizada viaAKL e retorno governado.


## 11. Obrigações do documento par neste recorte

IDs, conteúdo e estado da fonte são preservados. Comandos e resultados históricos não foram executados nesta revisão. Linhas de parecer e inventário ficam em `evidencias_historicas_indexadas` da COBERTURA, não são requisitos funcionais.

### docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md

- Linha 57:  GCC-P02-R01  ·  Contexto de tarefa válido (`tipo` em enum fechado — proposta, contrato, reunião, suporte —, `descricao` não vazia, `entidades` opcional) gera pelo menos uma busca governada via GCC-P01  ·  válido → pacote com ≥1 item  ·  passou; ref: `test_valid_task_context_generates_at_least_one_governed_search`, reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 58:  GCC-P02-R02  ·  Contexto de tarefa inválido (tipo fora do enum ou não-string, descrição vazia ou ausente, entidades malformadas) falha antes de qualquer busca, levantando `InvalidTaskContext` (contrato de biblioteca — ver nota acima; 422 é comportamento projetado para a futura borda HTTP, não implementado)  ·  inválido → `InvalidTaskContext`, nenhuma chamada a GCC-P01  ·  passou; ref: `test_invalid_task_context_fails_before_any_search` (4 casos parametrizados: tipo fora do enum, descrição vazia, descrição ausente, entidades não-lista) e `test_non_string_tipo_raises_invalid_task_context_not_typeerror` (achado ALTO/MÉDIO do parecer sobre `ed4ca36`, hash `1ad3f9d2abd5`: `tipo=[]` levantava `TypeError` cru em vez de `InvalidTaskContext` — corrigido em `3720d07`), reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 59:  GCC-P02-R03  ·  Cada busca derivada herda o mesmo contexto de autenticação/tenant da requisição original, sem elevar nem reduzir clearance  ·  válido  ·  passou; ref: `test_derived_searches_inherit_unmodified_auth_context`, reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 60:  GCC-P02-R04  ·  Resultado de cada busca — inclusive as derivadas de entidade (grupo não-fixo) — é categorizado em exatamente um dos cinco grupos do documento-fonte ou em "não categorizado", sempre com seu estado (ok/vazio/negado (parcial)/indisponível) visível — nunca descartado em silêncio  ·  desconhecido → grupo "não categorizado" com estado explícito, nunca descartado  ·  passou; ref: `test_uncategorizable_result_is_marked_not_discarded` e `test_entity_search_failure_is_visible_not_silently_discarded` (achado ALTO do parecer sobre `ed4ca36`, hash `1ad3f9d2abd5`: uma busca de entidade negada/indisponível desaparecia por completo — `uncategorized` ficava vazio, indistinguível de "nenhuma entidade adicional"; corrigido em `3720d07`, cada entrada de `uncategorized` agora carrega seu próprio `state`), reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 61:  GCC-P02-R05  ·  Falha de uma busca individual: se GCC-P01 retorna 403 (negado por clearance), o grupo/entrada correspondente vem marcado como "negado (parcial)"; se retorna 503 ou lança exceção (falha técnica), vem marcado como "indisponível". Em nenhum dos dois casos o pacote inteiro é derrubado — os demais grupos são entregues. A agregação para "negado" do pacote inteiro (seção 5) só dispara quando **todas** as buscas realizadas (fixas e de entidade) retornam negado — misturar negado com indisponível nunca produz esse estado global  ·  negado (parcial) [403] ou indisponível [503/exceção] → 200 com a entrada marcada conforme o caso, nunca 503 geral; `{"state": "negado", ...}` só quando 100% das buscas são negadas  ·  passou; ref: `test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel`, `test_endpoint_exception_marks_that_group_indisponivel_not_whole_package` e `test_mixed_denied_and_unavailable_does_not_yield_whole_package_denied` (achado MÉDIO do parecer sobre `ed4ca36`, hash `1ad3f9d2abd5`: 5 grupos fixos negados + 1 busca de entidade indisponível disparava incorretamente o estado global "negado", porque a checagem anterior só olhava os grupos fixos e a lista `uncategorized` vazia — corrigido em `3720d07`, a agregação agora olha o estado de toda busca realizada), reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 62:  GCC-P02-R06  ·  Toda citação do pacote final é rastreável até a resposta original de GCC-P01 que a originou, sem nova síntese que perca a citação  ·  válido  ·  passou; ref: `test_package_citations_trace_back_to_originating_gcc_p01_response`, reproduzido nesta sessão (17 passed)  ·  DP-001 
- Linha 125:  GCC-P02-R01  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::JITPackageBuilder.build`, `_derive_queries`  ·  passou; ref: `tests/test_gcc_p02_jit_sob_requisicao.py` reproduzido falhando (`ModuleNotFoundError: No module named 'gencorpchat.jit_package'`) antes do código existir, nesta sessão  ·  passou; ref: `test_valid_task_context_generates_at_least_one_governed_search`, reproduzido nesta sessão (17 passed)  ·  provado; ref: reaproveita `_Endpoint`/`_validated_result` de `gencorpchat/http.py` sem alteração  ·  não iniciado; referência: — (os 17 testes rodam contra `StubEndpoint`, dublê manual da interface `_Endpoint`; nenhuma composição real com o endpoint concreto de GenAKLmm em execução — mesma limitação estrutural já registrada em GCC-P01 para o GenCore)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
- Linha 126:  GCC-P02-R02  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::_validated_task_context`  ·  passou; ref: commit `ed4ca36` (caso original) + `3720d07` (caso `tipo` não-string, achado MÉDIO corrigido)  ·  passou; ref: `test_invalid_task_context_fails_before_any_search` e `test_non_string_tipo_raises_invalid_task_context_not_typeerror`, reproduzido nesta sessão (17 passed)  ·  provado; ref: `InvalidTaskContext(ValueError)`  ·  não iniciado; referência: — (mesma nota de limitação da linha GCC-P02-R01)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
- Linha 127:  GCC-P02-R03  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::build` (passa `request_context` sem cópia nem alteração a cada `_run_single_search`)  ·  passou; ref: commit `ed4ca36`  ·  passou; ref: `test_derived_searches_inherit_unmodified_auth_context`, reproduzido nesta sessão (17 passed)  ·  provado; ref: mesmo `request_context` em toda sub-chamada, verificado por igualdade no teste  ·  não iniciado; referência: — (mesma nota de limitação da linha GCC-P02-R01)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
- Linha 128:  GCC-P02-R04  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::_record_outcome` (grupo `None` → `uncategorized`, cada entrada com `state` próprio desde `3720d07`)  ·  passou; ref: commit `ed4ca36` (caso original) + `3720d07` (caso de falha de entidade antes silenciosa, achado ALTO corrigido)  ·  passou; ref: `test_uncategorizable_result_is_marked_not_discarded` e `test_entity_search_failure_is_visible_not_silently_discarded`, reproduzido nesta sessão (17 passed)  ·  provado; ref: nunca descarta, sempre categoriza ou marca não-categorizado com estado visível  ·  não iniciado; referência: — (mesma nota de limitação da linha GCC-P02-R01)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
- Linha 129:  GCC-P02-R05  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::_run_single_search`, `_merge_group_state`, agregação por `estados_das_buscas` em `build` (reescrita em `3720d07`)  ·  passou; ref: commit `ed4ca36` (caso original) + `3720d07` (caso de agregação incorreta "negado" com buscas mistas, achado MÉDIO corrigido)  ·  passou; ref: `test_individual_search_403_yields_negado_parcial_and_503_yields_indisponivel`, `test_endpoint_exception_marks_that_group_indisponivel_not_whole_package` e `test_mixed_denied_and_unavailable_does_not_yield_whole_package_denied`, reproduzido nesta sessão (17 passed)  ·  provado; ref: estados "negado (parcial)"/"indisponivel" isolados por grupo/entrada, agregação global só com 100% negado, seção 5  ·  não iniciado; referência: — (mesma nota de limitação da linha GCC-P02-R01)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
- Linha 130:  GCC-P02-R06  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/jit_package.py::_record_outcome` (citações copiadas de `body.get("citations")`)  ·  passou; ref: commit `ed4ca36`  ·  passou; ref: `test_package_citations_trace_back_to_originating_gcc_p01_response`, reproduzido nesta sessão (17 passed)  ·  provado; ref: citação nunca re-sintetizada  ·  não iniciado; referência: — (mesma nota de limitação da linha GCC-P02-R01)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec 
### docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md

- Linha 50:  GCC-P01-R01  ·  Requisição válida (`POST /api/mind-chat`, JSON, `Content-Type: application/json`, `X-Request-ID` válido, corpo ≤ 1 MiB) alcança o endpoint injetado com contexto de transporte normalizado  ·  válido → 200/403/422/503 conforme o endpoint decidir  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_valid_request_reaches_injected_endpoint_with_transport_context`  ·  DP-002 
- Linha 51:  GCC-P01-R02  ·  Headers `HTTP_*` de transporte ficam disponíveis na forma original e em alias minúsculo no contexto de autenticação, sem perda e sem sobrescrever chave existente  ·  válido  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_transport_headers_are_available_in_normalized_auth_context`  ·  DP-002 
- Linha 52:  GCC-P01-R03  ·  Método ou path incorretos falham antes de alcançar o endpoint  ·  inválido → 422 `MIND_CHAT_REQUEST_INVALID`  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_wrong_method_or_path_fails_before_endpoint`  ·  DP-002 
- Linha 53:  GCC-P01-R04  ·  JSON inválido ou corpo acima de 1 MiB falha antes de alcançar o endpoint  ·  inválido → 422  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_invalid_json_and_oversized_body_fail_before_endpoint`  ·  DP-002 
- Linha 54:  GCC-P01-R05  ·  Exceção do endpoint injetado é sanitizada, sem detalhe interno exposto  ·  indisponível → 503 `GENCORPCHAT_FAILED`  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_endpoint_exception_is_sanitized`  ·  DP-002 
- Linha 55:  GCC-P01-R06  ·  Resposta malformada do endpoint (campos fora do conjunto permitido) falha fechado, não é repassada ao cliente como sucesso  ·  desconhecido → exceção interna, resposta não é 200 malformado  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_malformed_endpoint_response_fails_closed`  ·  DP-002 
- Linha 56:  GCC-P01-R07  ·  Requisição sem `X-Request-ID` falha antes de alcançar o endpoint  ·  ausente → 422  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_missing_request_id_fails_before_endpoint`  ·  DP-002 
- Linha 57:  GCC-P01-R08  ·  Shell HTML em `GET /app/chat` é acessível localmente e não chama o endpoint diretamente  ·  válido → 200, HTML estático  ·  `python3 -m pytest -q tests/test_web_surface.py::test_chat_shell_is_local_accessible_and_does_not_call_endpoint`  ·  DP-002 
- Linha 58:  GCC-P01-R09  ·  Shell HTML só posta para a rota governada e renderiza estados (`ok`, `empty`, `unavailable`, `degraded`) só por `textContent`, nunca `innerHTML`  ·  válido  ·  `python3 -m pytest -q tests/test_web_surface.py::test_chat_shell_posts_only_to_governed_route_and_renders_safe_states`  ·  DP-002 
- Linha 59:  GCC-P01-R10  ·  `Content-Type` com qualquer parâmetro além do literal exato `application/json` (ex.: `; charset=utf-16`) falha com 422 antes do endpoint ser chamado  ·  inválido → 422 `MIND_CHAT_REQUEST_INVALID`  ·  `python3 -m pytest -q tests/test_runtime_contract.py::test_content_type_with_diverging_parameter_fails_before_endpoint`  ·  DP-002 
- Linha 149:  GCC-P01-R01  ·  provado; ref: seção 4 deste documento  ·  provado; ref: `gencorpchat/http.py` em `e1b1f62d...`  ·  passou; ref: sequência de commits `be80e3a4`→`b5e90e8`→`e1b1f62` (RED histórico não presenciado por este arquiteto; testes versionados junto do código)  ·  passou; ref: `test_valid_request_reaches_injected_endpoint_with_transport_context`, reproduzido nesta sessão  ·  provado; ref: assinatura `_Endpoint.handle(payload, request_context, request_id, now)` em `gencorpchat/http.py`  ·  passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 6 (composição real com ContextBroker+GenLLMGwyClient)  ·  não iniciado; referência: —  ·  HOMOLOGAR para o cenário coberto por este requisito (`Content-Type: application/json` exato); ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` (SHA `e1b1f62d...`, 2026-11-02). O vetor de parâmetro divergente (`charset=utf-16`), antes não coberto por R01, agora é GCC-P01-R10 (linha abaixo), corrigido e GREEN 
- Linha 150:  GCC-P01-R02  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::_transport_context`  ·  passou; ref: commit `e1b1f62` ("fix: normalize transport headers for GenCore resolver")  ·  passou; ref: `test_transport_headers_are_available_in_normalized_auth_context`, reproduzido nesta sessão  ·  provado; ref: contrato interno descrito na seção 3  ·  passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 4(d)  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 151:  GCC-P01-R03  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::GenCorpChatWSGI.__call__`  ·  passou; ref: `be80e3a4`  ·  passou; ref: `test_wrong_method_or_path_fails_before_endpoint`, reproduzido nesta sessão  ·  provado; ref: código HTTP 422/`MIND_CHAT_REQUEST_INVALID`  ·  passou; ref: suíte completa, reproduzida nesta sessão  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 152:  GCC-P01-R04  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::_read_body`  ·  passou; ref: `be80e3a4`  ·  passou; ref: `test_invalid_json_and_oversized_body_fail_before_endpoint`, reproduzido nesta sessão  ·  provado; ref: limite `_MAX_BODY_BYTES = 1024*1024`  ·  passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 5 (harness 1 MiB + 1 byte)  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 153:  GCC-P01-R05  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::__call__` (bloco `except Exception`)  ·  passou; ref: `be80e3a4`  ·  passou; ref: `test_endpoint_exception_is_sanitized`, reproduzido nesta sessão  ·  provado; ref: 503/`GENCORPCHAT_FAILED`  ·  passou; ref: suíte completa, reproduzida nesta sessão  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 154:  GCC-P01-R06  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::_validated_result`  ·  passou; ref: `be80e3a4`  ·  passou; ref: `test_malformed_endpoint_response_fails_closed`, reproduzido nesta sessão  ·  provado; ref: `_SUCCESS_FIELDS`/`_ERROR_CODES`  ·  passou; ref: suíte completa, reproduzida nesta sessão  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 155:  GCC-P01-R07  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::_valid_request_id`  ·  passou; ref: `be80e3a4`  ·  passou; ref: `test_missing_request_id_fails_before_endpoint`, reproduzido nesta sessão  ·  provado; ref: `_REQUEST_ID_CHARS`  ·  passou; ref: suíte completa, reproduzida nesta sessão  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 156:  GCC-P01-R08  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/http.py::_respond_html`, `gencorpchat/frontend.py::CHAT_HTML`  ·  passou; ref: `b5e90e8` ("feat: add local GenCorpChat chat surface")  ·  passou; ref: `test_chat_shell_is_local_accessible_and_does_not_call_endpoint`, reproduzido nesta sessão  ·  provado; ref: `GET /app/chat` → `200 text/html`  ·  passou; ref: suíte completa, reproduzida nesta sessão  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 157:  GCC-P01-R09  ·  provado; ref: seção 4  ·  provado; ref: `gencorpchat/frontend.py` (`answer.textContent`, `item.textContent`)  ·  passou; ref: `b5e90e8`  ·  passou; ref: `test_chat_shell_posts_only_to_governed_route_and_renders_safe_states`, reproduzido nesta sessão  ·  provado; ref: ausência de `innerHTML`/URL remota, confirmada por grep na homologação  ·  passou; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` item 5 (harness Node, `XSS_HARNESS_OK`)  ·  não iniciado; referência: —  ·  HOMOLOGAR; ref: `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md` 
- Linha 158:  GCC-P01-R10  ·  provado; ref: seção 4 (requisito novo, nasceu GREEN nesta revisão)  ·  provado; ref: `gencorpchat/http.py::_content_type`, commit `dc6b3fc`  ·  passou; ref: `test_content_type_with_diverging_parameter_fails_before_endpoint`, escrito e reproduzido falhando (RED) contra o baseline `e1b1f62d...` antes do fix, nesta sessão  ·  passou; ref: mesmo teste, reproduzido passando contra o baseline `dc6b3fc`, nesta sessão (11 passed)  ·  provado; ref: seção 5, bullet "desconhecido" — fail-closed para qualquer parâmetro divergente do literal `application/json`  ·  passou; ref: suíte completa, reproduzida nesta sessão (11 passed, baseline `dc6b3fc`)  ·  não iniciado; referência: —  ·  pendente nova rodada de homologação rasa para o hash corrente desta spec (histórico do achado: pareceres hash `5d33ebfd2152`/`f3b74842d628`/`b9c1a8c31271`, todos RETER sobre o bug antes do fix) 

## 13. Prontidão para execução e lacunas do recorte

Os RF do consolidado foram transpostos com seus IDs. Requisitos das SDDs permanecem identificados na seção 11 e em `requisitos_fontes`/`requisitos_fontes_nao_transpostos_em_rf_prd` da COBERTURA; não foram convertidos artificialmente em uma segunda numeração. O contrato par governa campos, limites e estados técnicos.

A jornada e as regras específicas acima orientam a entrega; onde a fonte ainda não fixa schema, default, concorrência ou contrato de retorno, o passo correspondente permanece pendente antes da construção. Esses pontos não bloqueiam tarefas independentes já autorizadas. Para fechamento, ligar cada cenário a versão de contrato, código, evidência e candidato exato; o presente texto não declara os critérios executados.
