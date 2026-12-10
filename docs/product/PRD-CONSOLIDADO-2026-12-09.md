# PRD consolidado — Gen-MindChat — chat corporativo e conhecimento JIT

**Data:** 2026-12-09.
**Status:** consolidação documental para revisão de produto; não é homologação ou autorização de implementação.
**Baseline inspecionado:** `1c2375044d4b5fd78c66faa939699da20f9dfada`.
**Método:** leitura de fontes locais atuais e históricas, inventário de arquivos e estado Git; sem execução de testes, serviços ou fluxos reais.
**Precedência:** decisões aceitas e contratos específicos permanecem válidos; propostas deste PRD não os substituem.

## 1. Problema e resultado esperado

Pessoas repetem buscas para cada proposta, contrato ou atendimento; respostas genéricas perdem evidência e conhecimento novo não retorna de modo confiável à organização.

Entregar resposta e pacote de conhecimento pertinente à tarefa, com citações e autorização, permitindo revisão humana do conhecimento novo.

O resultado será avaliado pela conclusão das jornadas e pela qualidade da evidência; contagem de prompts ou presença de código não comprova valor entregue.

## 2. Pessoas e contexto de uso

- Colaborador: preparar proposta, reunião ou resposta usando evidência corporativa.
- Validador: validar, corrigir, rejeitar ou classificar conhecimento novo.
- Curador: receber conteúdo admitido e manter sua qualidade no GenAKLmm.
- Operador: distinguir falha de fonte, decisão pendente e entrega confirmada.

## 3. Escopo e limites

**Incluído:** Conversa com evidências, montagem JIT sob requisição, fontes novas previstas, revisão humana e entrega governada ao GenAKLmm.

**Fora do escopo:** Reimplementar memória ou PDP, disparar JIT automaticamente sem contrato, criar preço próprio, incluir MicroLLM Aluno ou UI mobile nesta fatia.

A priorização P0/P1 abaixo é uma proposta de leitura de produto: P0 sustenta a promessa ou impede dano concreto; P1 amplia utilidade. Não altera a ordem de ondas já autorizada.

## 4. Jornadas e falhas

### J01 — Responder com fonte

- Gatilho: Colaborador precisa responder uma dúvida contratual.
- Ação: Informa contexto; recebe resposta; abre as citações autorizadas.
- Resultado: Consegue conferir o conteúdo e suas limitações.
- Falha a tratar: Se a recuperação falha, a resposta não simula certeza nem ausência de documentos.
- Evidência de aceite: registro do cenário, ator/tenant, estado observado e referência à fonte, sem dados sensíveis.

### J02 — Preparar tarefa JIT

- Gatilho: Colaborador prepara uma proposta.
- Ação: Solicita pacote com tipo, descrição e entidades da tarefa.
- Resultado: Recebe precedentes, contrato, decisão passada, riscos e próximos passos.
- Falha a tratar: Cada busca negada ou indisponível permanece visível, inclusive buscas por entidade.
- Evidência de aceite: registro do cenário, ator/tenant, estado observado e referência à fonte, sem dados sensíveis.

### J03 — Criar e validar conhecimento

- Gatilho: Uma lacuna exige pesquisa externa.
- Ação: Autoriza busca prevista; revisa candidato; valida, corrige, rejeita ou classifica.
- Resultado: Conhecimento aprovado segue para admissão governada e seu ack é visível.
- Falha a tratar: Aprovação humana sem confirmação de entrega permanece aprovada-pendente.
- Evidência de aceite: registro do cenário, ator/tenant, estado observado e referência à fonte, sem dados sensíveis.

## 5. Requisitos de produto e rastreabilidade

Os IDs PRD não renumeram a SDD. A aceitação abaixo é comportamento esperado, não afirmação de teste executado.

### PRD-01 — Resposta com citações (P0)

- Requisito: Reutilizar a recuperação governada do GenAKLmm.
- Aceite observável: Resposta mostra citações rastreáveis; conteúdo proibido não é exposto.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P01-nucleo-retrieve-governado.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-02 — Pacote JIT explícito (P0)

- Requisito: Montar pacote ao receber contexto de tarefa válido.
- Aceite observável: Tipo inválido falha antes de buscar; cinco grupos preservam origem e estado.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-03 — Parcialidade visível (P0)

- Requisito: Preservar falhas individuais e estados das buscas por entidade.
- Aceite observável: Mistura de negado e indisponível não vira negado global nem sucesso silencioso.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-04 — Quatro fontes (P1)

- Requisito: Tratar Internet, modelos, Integration APIs e Agent Crawlers conforme autorização.
- Aceite observável: Candidato externo mantém procedência e não vira evidência validada automaticamente.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-05 — Revisão humana (P0)

- Requisito: Disponibilizar validar, corrigir, rejeitar e classificar com atribuição.
- Aceite observável: Rejeição e reclassificação exigem justificativa conforme os requisitos do pacote.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-06 — Persistência de volta (P0)

- Requisito: Separar desfecho humano do estado de entrega ao GenAKLmm.
- Aceite observável: Sem ack de admissão não mostrar persistida; indisponibilidade conserva pendência.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-07 — Jornada completa (P0)

- Requisito: Apresentar as nove telas e seis estados definidos em P05.
- Aceite observável: Fluxos de sucesso, falta de permissão, erro e degradação são verificáveis por tela.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-08 — Classificar acessível (P0)

- Requisito: Expor reclassificação contextual com nível anterior/novo e justificativa.
- Aceite observável: Usuário de teclado encontra a ação e entende o resultado registrado.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-09 — Sem bypass de modelo (P0)

- Requisito: Usar GenLLMGwy em toda chamada de modelo.
- Aceite observável: Falha ou negação do gateway não abre caminho direto a provedor.
- Rastreabilidade: [Fonte/SDD existente](../specs/gencorpchat.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

### PRD-10 — Trilha protegida (P0)

- Requisito: Exibir histórico apenas sob autorização vigente.
- Aceite observável: Acesso cruzado não revela existência de histórico de outro tenant.
- Rastreabilidade: [Fonte/SDD existente](../specs/packages/GCC-P05-ui-ux-completa.md).
- Estado de prova: consultar a matriz de capacidades; não há nova prova funcional produzida por este PRD.

## 6. Entregue, parcial e faltante

| Capacidade | Estado sustentado | Limite da evidência |
|---|---|---|
| GCC-P01 | Implementação em branch local; homologações registradas | main documental; não reproduzidos testes nesta consolidação |
| GCC-P02 | green reportado em spec, baseline 3720d07 | Branch local existe; a spec explicitamente retirou alegação de integrada |
| GCC-P03 | Spec presente | Não tratar texto do PRODUCT antigo não especificado como estado vigente |
| GCC-P04 | Homologação rasa no hash 4bc9a26b077f | Não é runtime; DP-009 e contratos externos permanecem gates próprios |
| GCC-P05 | Draft com correção textual de Classificar | Parecer RETER em hash 2f051f30dfb3 não homologa a revisão posterior |
| Produto comercial | Módulo incorporado aos pacotes existentes | DP-003: sem preço ou produto próprio; não lançar oferta separada |

Um parecer citado vale para seu objeto/hash e escopo. Testes reportados nas fontes não foram reproduzidos nesta consolidação. Artefatos locais não demonstram operação em cliente.

## 7. Dependências e ownership

- GenAKLmm: recuperação e admissão do conhecimento; não ler ou escrever seus bancos privados.
- GenCore: identidade, tenant e políticas pelos contratos aprovados; confirmar composição real na integração.
- GenLLMGwy: inferência e contabilização, sem provedor alternativo direto.
- GenDecisions: futuro fornecedor de Decision Memo exibido no chat; contrato ainda não desenhado.

## 8. Experiência, acesso e internacionalização

Jornadas essenciais e mandato UX vigente são P0. Melhorias opcionais podem ser P1; aprovação visual anterior permanece válida no seu escopo e não dispensa a acessibilidade aplicável.

- Tenant ativo e escopo de acesso devem estar compreensíveis em toda jornada; troca de tenant não pode reutilizar conteúdo autorizado do anterior.
- Mesa de Luz é a referência canônica. Adoção do sistema não equivale a conformidade visual ou funcional.
- Claro/escuro: apresentar estados equivalentes, contraste e foco em ambos; registrar preferência conforme o mandato aplicável.
- Idioma/locale: separar idioma da interface, idioma da fonte e formatação regional; não traduzir evidência de modo a perder o original.
- Datas: conservar instante/offset na trilha e mostrar timezone compreensível; prazo de negócio deve preservar a zona declarada.
- Moeda: valores devem exibir código monetário quando aplicável; não inferir conversão nem confundir moeda de custo com moeda de decisão.
- Acessibilidade: exigir evidência de WCAG 2.2 AA nas superfícies aplicáveis, incluindo teclado, foco, leitor de tela, contraste e mensagens de estado.
- Vazio, carregando, erro, degradado, sem permissão e sucesso precisam de linguagem distinta; falta de evidência não é sucesso.
- Critérios de UX ainda sem SDD local são propostas de detalhamento para a onda correspondente; não declarar conformidade nesta consolidação.

## 9. Métricas propostas e validação de valor

Metas quantitativas serão definidas após baseline e escolha do piloto pelo owner; nenhum valor medido é inventado aqui.

| Métrica proposta | Como observar | Responsabilidade |
|---|---|---|
| Jornada concluída com evidência | Cenário iniciado versus resultado verificável, com falhas separadas | Produto e consumidor |
| Utilidade da evidência | Revisão da pertinência, citação e origem no contexto da tarefa | Curadoria/negócio |
| Retrabalho evitado | Comparação documentada da tarefa com e sem capacidade | Responsável da tarefa |
| Falhas e recuperação | Estado, causa e retomada por operação, sem conteúdo privado em telemetria | Operação |
| Custo por resultado útil | Uso confirmado pelo gateway ligado à tarefa e moeda explícita | Produto/FinOps |
| Violação de acesso | Cenários negativos por tenant e papel; qualquer exposição investigada | Segurança/engenharia |

## 10. Roadmap orientado a resultado

1. Consolidar o baseline documental e preservar decisões já aceitas; reconciliar somente as divergências listadas.
2. Completar a menor fatia que fecha uma jornada principal, usando as SDDs e componentes existentes.
3. Produzir evidência de contrato e integração real separada dos testes unitários ou herméticos.
4. Validar jornada com usuário autorizado, incluindo falha, recuperação, isolamento e acessibilidade aplicável.
5. Autorizar operação e expansão por capacidade conforme evidência e decisões de produto; sem datas ou promessa de release inventadas.

Esta sequência é proposta de produto; não substitui o plano de ondas nem autoriza executar pendências de outros projetos.

## 11. Pendências e conflitos registrados

- PRODUCT de 19/11 está defasado: P02 já tem implementação reportada green e P03–P05 têm specs. Não repetir nada existe após P01.
- Composição canônica exige Event Fabric; AGENTS local o veta como dependência direta. Dívida já registrada na composição §7.6, sem solução unilateral aqui.
- P05 registra aceite visual de DP-006. Preservá-lo; não equivale a WCAG, cobertura das nove telas ou homologação funcional.
- P05 incorporou Classificar textualmente após RETER anterior. O mockup não foi alterado; revisão posterior do comportamento é distinta do aceite estético já concedido.
- DP-009 é proposta técnica com aceite final pendente; este PRD não aprova schema, retenção ou concorrência.
- JIT automático permanece adiado (DP-004); entrega sob requisição explícita não deve ser vendida como disparo por evento.

## 12. Legado MCE: manter, adaptar e descartar

- Manter: chat/KMS fundamentado, memória organizacional e controle de fonte da definição comercial MCE.
- Adaptar: experiência JIT completa em pacotes P01–P05, respeitando o adiamento do gatilho automático.
- Descartar como vigente: produto independente Gen-MindChat e preço próprio, superados por DP-003.
- Não importar runtime MCE, Redis/RabbitMQ ou acesso privado ao AKL a partir das fontes históricas.

O PRD-MVP antigo usava vault/Obsidian e Flywheel como fronteiras de memória. A composição moderna e ADR-0048 do AKL alteram essa distribuição. Preservar o problema de negócio e a procedência não obriga a preservar a topologia antiga.

## 13. Fontes e âncoras

Links abaixo apontam às fontes lidas; os hashes permitem detectar mudança posterior. Hash de documento não prova sua implementação.

- [PRODUCT.md](../../PRODUCT.md) — SHA-256 `f9727e13673ed4347fe100af2dc1a962d1ab92c63820b6d75dea3beedaa44ffe`.
- [docs/specs/gencorpchat.md](../../docs/specs/gencorpchat.md) — SHA-256 `7fdb52d4194f1d0f7cac6573b7974767d93d0a55d1d636c6f26b0338434631dc`.
- [docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md](../../docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md) — SHA-256 `a36397b2e259bf2063a7e648e60fea751bf4e0f387de28c2da1a0e2300d23473`.
- [docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md](../../docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md) — SHA-256 `a0b4883dc070c51a13d0c901f635d3fc008e5fd860559ff3679c48b8a2b4608e`.
- [docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md](../../docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md) — SHA-256 `5010bd03d0f10969b55f4a1469a6fe171a977841a3b10439dc2228f59868ff17`.
- [docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md](../../docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md) — SHA-256 `17b0539a0ad4f6a3bb0231a55cea24e0dfe4f0890b4beddba167bf8699aca9d1`.
- [docs/specs/packages/GCC-P05-ui-ux-completa.md](../../docs/specs/packages/GCC-P05-ui-ux-completa.md) — SHA-256 `6be908f5ef3e0aeaea06752139c1501fd34d9968b8ef527f37408b4f09b41403`.
- [docs/decisoes/DP-009-ledger-hitl-proprio-do-projeto.md](../../docs/decisoes/DP-009-ledger-hitl-proprio-do-projeto.md) — SHA-256 `26dc34604877ade52052721b3be244aeb132d700d96eb700ee24fa33d90df2a5`.
- [docs/HOMOLOGACAO_RASA_GCC_P04_R5_P05_R3_RESULTADO.md](../../docs/HOMOLOGACAO_RASA_GCC_P04_R5_P05_R3_RESULTADO.md) — SHA-256 `b8557dddadb521ec3a13df3e31c3e2f37bda5b2dd6e70cf7003f4d024825602e`.

- [Composição canônica](../../../GenMCE/COMPOSICAO-CANONICA.md), revisão 3: módulos, nomes, compras e fronteiras.
- [PRD-MVP histórico](<../../../GenAKLmm/docs/sources/mce-snapshot-2026-11-06/documents/Mind Cortex Ecosystem Design, Docs and Specifications/docs/mind-cortex/PRD-MVP.md>): objetivos, falhas e critérios da origem.
- [Definição comercial MCE](<../../../GenAKLmm/docs/sources/mce-snapshot-2026-11-06/documents/Mind Cortex Ecosystem Design, Docs and Specifications/docs/mind-cortex/mce-product-definition-commercial.md>): taxonomia, problema e públicos.

## 14. Critério de conclusão desta consolidação

- Problema, público, jornadas, escopo, requisitos, dependências e limitações estão explicitados.
- Existe separação entre capacidade pretendida, artefato presente, teste reportado, integração e operação.
- Aceites anteriores permanecem no seu escopo; pendências não foram fechadas por redação.
- Nenhum código, contrato compartilhado, arquitetura, deploy ou nova oferta comercial foi criado por este documento.

## Conferência exaustiva do legado MCE — 09/12/2026

O [anexo de rastreabilidade](PRD-CONSOLIDADO-2026-12-09-RASTREABILIDADE-LEGADO.md) confronta este PRD com o corpus histórico, por fonte e unidade material. Ele integra esta consolidação documental e registra complementos, regras substituídas e conflitos ainda não resolvidos. **Não equivale a aprovação de implementação nem amplia o escopo autorizado.**

## UX/UI — operação e configuração por requisito (09/12/2026)

**Baseline documental obrigatório:** [PU-01–PU-15](../../../GenMCE/design-system/CRITERIOS-PRD-UX-OPERACAO.md), que operacionaliza o mandato UX01–15. Não declara telas prontas nem PRD integralmente completo. Nenhum requisito funcional é homologado em UX apenas por citar o padrão: precisa das evidências aplicáveis.

| Dimensão | Aplicação neste produto |
|---|---|
| Personas de trabalho (hipóteses) | Usuário corporativo e revisor de conhecimento |
| Rastreabilidade funcional | PRD-01–PRD-10; manter IDs existentes e associar PU aplicáveis na spec/teste de cada requisito. |
| Superfície e ownership | Chat corporativo. |
| Configuração que precisa de inventário | Fontes autorizadas, contexto/JIT, preferências pessoais e classificação conforme permissões. Cada opção deve preencher os campos obrigatórios de configuração do baseline; limites/defaults vêm do contrato, nunca desta tabela. |
| Jornadas de operação prioritárias | Perguntar e abrir fonte; validar/corrigir/rejeitar/classificar; acompanhar persistência de volta. |
| Falhas e limites específicos | Decisão humana separada da entrega ao AKL; fonte negada/indisponível não desaparece como sucesso completo. |

### Aceite de experiência deste recorte

- **Operar:** concluir as jornadas acima graficamente, com contexto ativo, ação principal clara, detalhe avançado sob demanda e feedback real. Sem depender de CLI para tarefa humana essencial.
- **Configurar:** localizar configuração pelo objetivo, entender escopo e valor efetivo, editar só quando autorizado, validar, salvar e confirmar efeito. Demonstrar caso inválido, negação, conflito concorrente e recuperação aplicáveis. Quando depender de outro Gen*, identificar contrato, versão e dono; não inventar configuração local substituta.
- **Personalizar:** claro/escuro/sistema, idiomas declarados, fuso e locale independentes; moeda somente onde houver valor financeiro. Política obrigatória explicada; troca de preferência não perde rascunho autorizado.
- **Acessibilidade:** teclado/foco, rótulos e erros, leitor de tela, reflow/zoom, contraste e movimento reduzido nas jornadas efetivas. Componentes/tokens reutilizados exigem verificação renderizada.
- **Evidenciar:** por requisito, registrar jornada, PU aplicáveis, candidato/SHA, teste, capturas e limitações; FAKE, teste local, integração e homologação separados. Medir esforço/erros com tarefas reais; não inventar validação com personas.

### Trabalho documental e de implementação ainda aberto

A tabela acima é o recorte inicial, não inventário exaustivo de todos os campos/telas. Antes de declarar um requisito pronto para construção, sua spec deve completar o inventário de configuração, sequência da jornada e estados aplicáveis, com responsável. Antes de homologá-lo, apresentar a evidência de operação/recuperação. Funcionalidade ausente fica pendente, não N/A. Correção estética opcional não cria gate fora do mandato. Este adendo não libera novas ondas nem reabre aprovações anteriores sem evidência material.

## Adoção do modelo SGO-Argus — 09/12/2026

Este consolidado passa a servir como **visão geral e índice de capacidades (papel de PRD-00)**. O detalhamento deve seguir o [modelo por capacidade](../../../GenMCE/docs/product/MODELO-PRD-CAPACIDADE-GEN.md), baseado nos PRDs reais do SGO-Argus. Preservar os IDs de requisitos e sua rastreabilidade; agrupar por jornada/domínio, não dividir mecanicamente um arquivo por requisito. Cada capacidade terá regras, configuração/UI, cenários de aceite e documento SDD par.

**Estado da conversão:** ainda pendente. O anexo legado e os critérios UX permanecem fontes de cobertura; não substituem regras específicas nem provam integração. Nenhum recorte já autorizado é suspenso por esta organização documental; novos recortes precisam de especificação suficiente e autorização no escopo.


## Conjunto por capacidade — 09/12/2026

O detalhamento está em [PRD-00](../prd/PRD-00-visao-geral.md), com [cobertura](../prd/COBERTURA.json). A conversão editorial foi produzida; o conjunto permanece em revisão, com pendências explícitas de contratos/UX e sem nova prova de implementação. Este ponteiro atualiza o estado editorial anterior, sem modificar decisões ou pareceres.
