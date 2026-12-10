# PRD-04 · Jornada gráfica e histórico protegido

| Campo | Conteúdo |
|---|---|
| Produto / dono | GenCorpChat; autoridades externas preservadas abaixo |
| Origem | Consolidado de 09/12/2026, fontes próprias e unidades históricas em COBERTURA.json |
| Documento par | [docs/specs/packages/GCC-P05-ui-ux-completa.md](../../docs/specs/packages/GCC-P05-ui-ux-completa.md) |
| Estado documental | Em revisão; detalhamento de capacidades, mantendo status normativo de cada fonte |
| Estado de entrega | Código/evidência existentes não reexecutados; integração, homologação e operação não inferidas |
| Revisão | 2026-12-09, conversão por capacidade solicitada por William |

## 1. Problema e contexto

Usuários precisam concluir consulta, revisão e acompanhamento com teclado e entender o próximo passo em cada estado.

## 2. Objetivos e escopo

Concluir a jornada descrita na seção 4 com resultado rastreável, incluindo os erros materiais. Os RF originais da seção 5 definem o limite do recorte. Fontes históricas complementam análise; conflitos e propostas continuam sujeitos à decisão do responsável. Este PRD não libera onda, provedor, infraestrutura ou dependência nova.

## 3. Atores e regras

| Ator | Consulta / execução | Limite |
|---|---|---|
| Pessoa usuária/consumidor | Inicia tarefa e verifica resultado autorizado | Persona não concede papel nem acesso |
| Curador/analista/revisor | Avalia evidência e propõe/corrige conforme contrato | Não amplia audiência ou substitui autorização |
| Administrador | Configura valores de produto permitidos no seu escopo | Autoridade conferida no backend |
| Operador | Diagnostica e recupera operações permitidas | Não recebe acesso irrestrito ao conteúdo |

P05 permanece draft e parecer antigo RETER não aprova revisão posterior. Módulo incorporado, sem preço/produto próprio (DP-003). GenDecisions não vira dependência direta por este PRD.

## 4. Jornada, telas e configuração

Navegar pelas nove telas e seis estados de GCC-P05; alcançar Classificar por teclado, abrir histórico autorizado e retomar formulário após expiração sem restaurar dados de outro tenant.

Configuração específica: Tema, idioma, locale/fuso e preferências do usuário; matriz de idiomas efetivamente entregues deve ser publicada. Política obrigatória precede preferência.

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

### RF-PRD-07 — Jornada completa (P0)

- Requisito: Apresentar as nove telas e seis estados definidos em P05.
- Aceite observável: Fluxos de sucesso, falta de permissão, erro e degradação são verificáveis por tela.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


### RF-PRD-10 — Trilha protegida (P0)

- Requisito: Exibir histórico apenas sob autorização vigente.
- Aceite observável: Acesso cruzado não revela existência de histórico de outro tenant.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.


Todos estes RF vinculam PU-03, PU-09–14 nas jornadas e configuração; PU-01/02/04/05/08/15 em sua apresentação gráfica. PU-06 aplica a timestamps/agendas; PU-07 aplica a valores monetários. Ausência de função financeira torna PU-07 N/A neste recorte, exceto se um RF acima tratar custo/valor. Nenhum N/A dispensa a revisão de aplicabilidade.

## 6. Requisitos transversais

Autorização atual antes de ler/mutar; isolamento também em contagens, identificadores, caches, exportação e trilha. Registrar correlação, versão e instante seguros sem conteúdo privado. UI reutiliza tokens aprovados e testa teclado, foco, rótulo/erro, contraste, zoom/reflow e leitor de tela; teste automático isolado não prova WCAG 2.2 AA. Idiomas e metas são os contratados, com lacunas explícitas quando ausentes.

## 7. Aceite positivo, negativo e recuperação

| Cenário | RF | Resultado esperado e evidência necessária |
|---|---|---|
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-07 | Fluxos de sucesso, falta de permissão, erro e degradação são verificáveis por tela. Captura/trace e dados de entrada vinculados ao candidato. |
| Positivo: ator autorizado executa o RF com entradas válidas | PRD-10 | Acesso cruzado não revela existência de histórico de outro tenant. Captura/trace e dados de entrada vinculados ao candidato. |
| Negativo de domínio | PRD-07, PRD-10 | P05 permanece draft e parecer antigo RETER não aprova revisão posterior. Módulo incorporado, sem preço/produto próprio (DP-003). GenDecisions não vira dependência direta por este PRD. Verificar recusa/lacuna com evidência; nunca completar estado por plausibilidade. |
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
- [docs/status_identificacao_mind_chat_canonico.md](../../docs/status_identificacao_mind_chat_canonico.md) — especificacao_ou_contexto; SHA-256 `b9b3fdda15ae2d8facff975c749217e3839a1fe109a4405fcd7073145e1ebf47`.
- [docs/quality.md](../../docs/quality.md) — especificacao_ou_contexto; SHA-256 `74c83acfc746a17740abbfd8db15d8a4a5d6a20395badffea8c28560bfc05848`.
- [docs/design.md](../../docs/design.md) — especificacao_ou_contexto; SHA-256 `90976ebc0046e6c15a1a7624523d74e592cae327a3c84e63cd7377d656a35fd6`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P05-v2.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P05-v2.md) — decisao; SHA-256 `666dc975e868c8b52f6e8d4bb7d613fed97d68476a223e071c7af252ffddde77`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P05-v3.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P05-v3.md) — decisao; SHA-256 `c4a2432008af64e7e435d560dd8aeecc41bed5ca599a0ab32180536b32893d39`.
- [docs/decisoes/DP-006-mockup-gcc-p05-aguarda-aprovacao-do-owner.md](../../docs/decisoes/DP-006-mockup-gcc-p05-aguarda-aprovacao-do-owner.md) — decisao; SHA-256 `3872844035a43df98af325fb5c3da8463b9b7713f31781e3aa4e84aee5c65853`.
- [docs/decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md](../../docs/decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md) — decisao; SHA-256 `b0b783de3363cba43c40723de0632161de855a34852ad2bb22f2aa9e06990e41`.
- [docs/decisoes/DP-008-gcc-p05-decisoes-de-design-dos-especialistas.md](../../docs/decisoes/DP-008-gcc-p05-decisoes-de-design-dos-especialistas.md) — decisao; SHA-256 `3b05566bf48ece3d022e34b973ce0f58db21dee7ae19ea697b464f8f21122433`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P05.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P05.md) — decisao; SHA-256 `44e4189586b2e688791420ce9c57bebbfeb74ecb18bf6e5c92a578d7845d5ed5`.
- [docs/decisoes/pedido-homologacao-rasa-GCC-P05-v4.md](../../docs/decisoes/pedido-homologacao-rasa-GCC-P05-v4.md) — decisao; SHA-256 `5380b35e05c9c99152a2a3953133a1fe24b4eaf867c2bcb4fe21aebda365b2fe`.
- [docs/specs/packages/GCC-P05-ui-ux-completa.md](../../docs/specs/packages/GCC-P05-ui-ux-completa.md) — especificacao_ou_contexto; SHA-256 `6be908f5ef3e0aeaea06752139c1501fd34d9968b8ef527f37408b4f09b41403`.
- [docs/adrs/ADR-PRD-UX-0001-operacao-configuracao-por-requisito.md](../../docs/adrs/ADR-PRD-UX-0001-operacao-configuracao-por-requisito.md) — decisao; SHA-256 `6c3582c849271cfde888477a5863e365aed0ac8d567017cfff71a1f63f779eff`.
- [docs/superpowers/specs/2026-11-02-gencorpchat-design.md](../../docs/superpowers/specs/2026-11-02-gencorpchat-design.md) — especificacao_ou_contexto; SHA-256 `10294c52e1f0ab5c2ba44b6d345b119019787aa1acb71f575ea30e34afa76778`.

### Unidades do legado com destino neste recorte


## 11. Obrigações do documento par neste recorte

IDs, conteúdo e estado da fonte são preservados. Comandos e resultados históricos não foram executados nesta revisão. Linhas de parecer e inventário ficam em `evidencias_historicas_indexadas` da COBERTURA, não são requisitos funcionais.

### docs/specs/packages/GCC-P05-ui-ux-completa.md

- Linha 49:  GCC-P05-R01  ·  As nove telas existem e cada uma cobre os 6 estados obrigatórios (vazio, carregando, erro, degradado, sem permissão, sucesso), com degradado nunca apresentado como spinner mudo nem como resultado ausente  ·  cada tela × 6 estados → todos cobertos, nenhum omitido  ·  gate funcional: **PENDENTE** (sem código). Planejado: auditoria `ui-auditor`/`gsd-ui-auditor` + capturas reais `browser-qa-agent`/`visual-diff` por tela × estado  ·  DP-008 
- Linha 50:  GCC-P05-R02  ·  Ação "Aprovar e persistir" (efeito irreversível) sempre exige modal de confirmação com resumo do que será gravado, escopo de visibilidade e hash de ação visível, idêntico ao validado no servidor; nunca executa direto no primeiro clique  ·  válido → modal antes do efeito; confirmado → botão trava, nunca clicável de novo  ·  gate funcional: **PENDENTE**. Planejado: teste de interação `browser-qa-agent` simulando duplo clique, confirmando efeito único  ·  DP-008 
- Linha 51:  GCC-P05-R03  ·  Indicador `is_external`, estado "pendente de validação" e estado "degradado" nunca dependem só de cor — sempre texto/rótulo acessível + ícone com forma distinta, com contraste mínimo 3:1 (não-texto) e 4.5:1 (texto)  ·  válido → codificação redundante presente em todos os três indicadores  ·  gate funcional: **PENDENTE**. Planejado: auditoria automatizada de contraste (axe-core ou equivalente) + inspeção manual de forma de ícone  ·  DP-008 
- Linha 52:  GCC-P05-R04  ·  Tela de Revisão Humana (HITL): foco visível em cada elemento interativo (2.4.7), ordem de leitura por teclado/leitor de tela espelhando a ordem visual trecho-fonte → citação → fato candidato → ações (2.4.3), foco nunca obscurecido por barra de ação fixa ou toast (2.4.11), e timeout de sessão nunca descarta uma correção em andamento sem aviso e extensão (2.2.1)  ·  válido → os quatro critérios verificados nesta tela especificamente  ·  gate funcional: **PENDENTE**. Planejado: auditoria `a11y-architect`/teste automatizado por critério WCAG 2.2, item por item  ·  DP-008 
- Linha 53:  GCC-P05-R05  ·  Ação "Rejeitar" exige motivo obrigatório antes de confirmar (não submete sem motivo) e o microtexto distingue explicitamente "bloqueado para reuso" de "apagado" — a trilha nunca é apresentada como exclusão  ·  válido → motivo obrigatório, microtexto correto; sem motivo → bloqueado, não submete  ·  gate funcional: **PENDENTE**. Planejado: teste de interação cobrindo o caminho "tentar rejeitar sem motivo"  ·  DP-001, DP-008 
- Linha 54:  GCC-P05-R06  ·  Toda tela cobre critério de "Target Size" (2.5.8, ≥24×24px CSS) nos botões de ação e "Redundant Entry" (3.3.7) em qualquer fluxo multi-etapa de correção — texto já digitado nunca precisa ser redigitado após erro de validação  ·  válido → tamanho mínimo e não-redigitação verificados  ·  gate funcional: **PENDENTE**. Planejado: auditoria automatizada + teste de interação no fluxo de correção multi-etapa  ·  DP-008 
- Linha 55:  GCC-P05-R07  ·  Chat/formulário "Descrever Tarefa": streaming de resposta e indicador "digitando" nunca roubam foco do campo de entrada (3.2.1/3.2.2), e todo status de carregamento/conclusão é anunciado uma única vez via `role="status"`/`aria-live="polite"` (4.1.3), nunca por token individual (evita "chatter" para leitor de tela)  ·  válido → anúncio único por transição de status, sem roubo de foco  ·  gate funcional: **PENDENTE**. Planejado: teste com leitor de tela simulado (ex. NVDA/VoiceOver scripted) sobre o fluxo de streaming  ·  DP-008 
- Linha 56:  GCC-P05-R08  ·  Tentativa de acessar trilha/histórico de outro usuário ou tenant é indistinguível de recurso inexistente (nunca revela que existe mas está bloqueado)  ·  negado por autorização → mesma resposta de "não encontrado"  ·  gate funcional: **PENDENTE**. Planejado: teste de interação tentando acesso cruzado de tenant  ·  DP-008 
- Linha 57:  GCC-P05-R09  ·  Ação "Classificar" (GCC-P04-R03: classificação humana de confidencialidade vence a automática, com justificativa) tem caminho acessível e rastreável na tela de Revisão Humana — **achado de homologação rasa (rodada 3, 2026-11-26): a captura aprovada do mockup só mostra Validar/Corrigir/Rejeitar; esta spec nunca especificava onde "Classificar" aparece, divergência real entre spec e UI, corrigida aqui**. Não é um quarto botão na barra primária — é ação contextual anexada ao selo de confidencialidade de cada trecho/citação (ex.: clicar no selo "Restrito, regra REG-012" abre "Reclassificar confidencialidade": seletor do novo nível + justificativa obrigatória, mesmo padrão de "motivo obrigatório" de R05); evento registra ator, nível anterior/novo e justificativa na trilha, nunca aplicado sem justificativa  ·  válido → reclassificação registrada com justificativa; sem justificativa → bloqueado, não submete  ·  gate funcional: **PENDENTE**. Planejado: teste de interação cobrindo "reclassificar sem justificativa" (bloqueado) e "reclassificar com justificativa" (registrado na trilha)  ·  DP-008 

## 13. Prontidão para execução e lacunas do recorte

Os RF do consolidado foram transpostos com seus IDs. Requisitos das SDDs permanecem identificados na seção 11 e em `requisitos_fontes`/`requisitos_fontes_nao_transpostos_em_rf_prd` da COBERTURA; não foram convertidos artificialmente em uma segunda numeração. O contrato par governa campos, limites e estados técnicos.

A jornada e as regras específicas acima orientam a entrega; onde a fonte ainda não fixa schema, default, concorrência ou contrato de retorno, o passo correspondente permanece pendente antes da construção. Esses pontos não bloqueiam tarefas independentes já autorizadas. Para fechamento, ligar cada cenário a versão de contrato, código, evidência e candidato exato; o presente texto não declara os critérios executados.
