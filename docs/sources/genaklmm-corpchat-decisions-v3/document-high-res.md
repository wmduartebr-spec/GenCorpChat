<!-- PAGE_START 1 -->
GenAKLmm  |  GenCorpChat  |  GenLLMGwy  |  GenDecisions

One Memory, One Chat, Better Decisions

Documento Final Completo de Especificação para o Arquiteto de IA

Do post inicial ao MicroLLM Aluno. Com O QUE, POR QUE e COMO, com modelos matemáticos iniciais para validação posterior por agentes específicos.

| <!-- rich cell -->             | <!-- rich cell -->                                                                                                                                              |
|--------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Versão                         | Final v3.0 - Substitui v1.0 e v2.0                                                                                                                              |
| Origem                         | Conversa iniciada a partir do reel de 9 algoritmos de ML, de regressão linear a LLM                                                                             |
| Produtos                       | GenAKLmm (One Memory) + GenCorpChat (KMS JIT) + GenLLMGwy (Gateway de Modelos) + GenDecisions (Decisão Científica) + MicroLLM Aluno                             |
| Público                        | Arquiteto de IA, engenharia de dados, plataforma, segurança, governança, ciência de dados                                                                       |
| Princípio                      | Nenhuma decisão sem evidência. Nenhuma evidência sem proveniência. Nenhuma resposta sem governança. Nenhum modelo sem gateway.                                  |
| Status dos modelos matemáticos | HIPÓTESES INICIAIS. Devem ser completadas, calibradas e validadas por agentes específicos antes da implementação. Nenhuma fórmula neste documento é definitiva. |

Campo

Valor

Como ler: Cada seção tem 4 partes: O QUE é, POR QUE importa, COMO fazer passo a passo, e MODELO MATEMÁTICO inicial. Onde está escrito AGENTE, é o agente especialista que deve validar, calibrar, testar e assinar aquele modelo antes de ir para produção.

### Sumário

Parte A - Origem e Visão

1. Origem: o post dos 9 algoritmos e a lição para a organização

2. Visão do ecossistema e fluxo de valor

3. Definições oficiais e fronteiras

Parte B - GenAKLmm: O QUE e COMO

4. Glossário e ontologia

5. Arquitetura do ecossistema

6. GenAKLmm: pipeline oficial Ingest até Govern, com COMO detalhado

7. Ingest: COMO capturar cada fonte

8. Normalize: COMO padronizar

9. Deduplicate: COMO deduplicar em 3 níveis, com matemática

10. Resolve: COMO fazer entity resolution e chunk resolution, com matemática

11. Classify: COMO classificar confidencialidade por chunk

12. Vectorize: COMO vetorizar texto, tabela, grafo e voz

13. Graph: COMO construir o grafo granular em 6 camadas, com matemática

14. Govern: COMO aplicar o motor de regras semântico nos 3 gates

Parte C - Confidencialidade, Governança e Modelos

15. Confidencialidade e RAG governado: COMO recuperar sem vazar

16. Motor de regras semântico: COMO escrever, executar e auditar regras

17. GenLLMGwy: COMO governar LLMs e MicroLLMs

Parte D - GenCorpChat: KMS JIT

18. GenCorpChat: O QUE, COMO e as 4 fontes de informação nova

19. Agent Crawlers e Integration APIs: COMO coletar e integrar

20. Human in the Loop e persistência de volta: COMO validar e reaprender

Parte E - GenDecisions: Decisão Científica

21. GenDecisions: O QUE e COMO calcular decisões

22. Modelos de Data Science: COMO prever, classificar, clusterizar e simular

23. Cálculo da decisão: valor esperado, utilidade, risco, valor da informação, Monte Carlo

Parte F - Destilação e MicroLLM Aluno

24. Destilação: COMO destilar sem perder granularidade

25. MicroLLM Aluno: COMO evoluir de RAG para aluno corporativo, com matemática

Parte G - Entrega

26. APIs, contratos e formatos

27. Segurança, LGPD, auditoria

28. Observabilidade, qualidade, avaliação e testes

29. Experiência: Chat JIT e Decision Memo

30. Roadmap, riscos, anti-padrões e critérios de aceite

31. Anexos: exemplos completos e checklist do arquiteto

32. Referências e modelos para validação por agentes

### Parte A - Origem e Visão

### 1. Origem: o post dos 9 algoritmos e a lição para a organização

A conversa começou com um reel de @datasciencebrain que mostra 9 algoritmos de ML como modificações sucessivas, do mais simples ao mais complexo.

|   <!-- rich cell --> | <!-- rich cell -->   | <!-- rich cell -->                          | <!-- rich cell -->                                     |
|----------------------|----------------------|---------------------------------------------|--------------------------------------------------------|
|                    1 | Regressão linear     | y = w x + b, prevê preço de casa            | Tudo começa com prever um número a partir de evidência |
|                    2 | Regressão logística  | p = sigmoid(w x + b), classifica sim ou não | A mesma evidência pode virar probabilidade de decisão  |
|                    3 | Árvore de decisão    | Divide por regras, usa Gini                 | Decisões precisam de regras explícitas e auditáveis    |
|                    4 | Random Forest        | Moda de 100 árvores                         | Voto entre muitas evidências reduz variância           |
|                    5 | Gradient Boosting    | F(m) = F(m-1) + eta h(m), corrige erro      | Aprender é corrigir o erro anterior, iterativamente    |
|                    6 | kNN                  | Moda dos k vizinhos mais próximos           | Precedente: o que fizemos em casos parecidos           |
|                    7 | k-Means              | mu_j = média do cluster                     | Segmentar para entender padrões                        |
|                    8 | Rede neural          | a = sigmoid(W x + b) em camadas             | Combinar sinais fracos em padrões fortes               |
|                    9 | LLM                  | P(proxima palavra) = softmax(W h)           | Síntese em linguagem, mas sem memória própria          |

Ordem

Algoritmo

Ideia central

Lição para o ecossistema

Lição: Não são 9 cérebros diferentes. É uma evolução. Da mesma forma, GenAKLmm, GenCorpChat e GenDecisions não são 3 produtos soltos. São uma evolução: memória, depois distribuição e criação de conhecimento, depois cálculo da decisão. O LLM é a última camada, de linguagem e síntese. Ele nunca é a memória e nunca decide sozinho.

O QUE a organização quer: Responder qualquer pergunta com base exclusivamente no que ela já sabe, já decidiu, já contratou e já aprendeu, com prova, com governança e com cálculo científico, não com intuição.

### 2. Visão do ecossistema e fluxo de valor

Problema: A mesma informação vive fragmentada em ERP, CRM, e-mail, PDF, Excel, PowerPoint, PBX, memo, chat de IA e busca na internet, sem conexão, sem dedup e sem governança. O resultado é duplicação, contradição invisível, alucinação, retrabalho e decisão sem trilha.

Visão: Um ciclo fechado de conhecimento.

GenAKLmm guarda o que a organização sabe. GenCorpChat distribui esse saber Just In Time e cria saber novo, validado por humanos. GenDecisions calcula a melhor decisão a partir desse saber governado. GenLLMGwy garante que nenhum modelo seja usado sem governança. O MicroLLM Aluno aprende o estilo e o vocabulário da empresa, mas sempre valida no GenAKLmm. O novo conhecimento volta para o GenAKLmm. O ciclo nunca para.

Fluxo de valor: Memória governada > Distribuição JIT e criação de conhecimento > Decisão calculada > Registro da decisão > Memória mais rica.

| <!-- rich cell -->   | <!-- rich cell -->                                                |
|----------------------|-------------------------------------------------------------------|
| Sem GenAKLmm         | Chat alucina, decisão não tem prova                               |
| Sem GenCorpChat      | Memória fica parada, conhecimento novo não é capturado            |
| Sem GenDecisions     | Decisão volta a ser intuição                                      |
| Sem GenLLMGwy        | Qualquer modelo pode vazar, custar demais ou decidir sem controle |
| Sem MicroLLM Aluno   | Tudo é lento, caro e genérico, sem língua da empresa              |

Sem este componente

O que acontece

### 3. Definições oficiais e fronteiras

#### 3.1 GenAKLmm (One Memory)

GenAKLmm = Ingest > Normalize > Deduplicate > Resolve > Classify > Vectorize > Graph > Govern

Fronteira: É a única memória. Nada pode ser recuperado sem passar por Govern. Nada pode ser contado duas vezes sem Dedup. Nada pode ser usado sem Classificação e Proveniência. O GenAKLmm não decide. Ele guarda, resolve, classifica e serve evidência governada.

#### 3.2 GenCorpChat

GenCorpChat = Retrieve Governed Info do GenAKLmm (funções de KMS) + Automaticamente e/ou HITL, Search / Find / Produce New Info de 4 fontes + Human in the Loop > New and Much Better Specific Info > Support Human and AI Agents > Persist back in GenAKLmm

Fronteira: Não é só um chat. É um KMS orientado por IA que distribui informação governada JIT e cria informação nova, melhor e mais específica, validada por humanos. Ele não persiste nada sem HITL e Govern. Ele não usa modelo fora do GenLLMGwy.

#### 3.3 GenLLMGwy

GenLLMGwy é o único caminho para chamar qualquer LLM, MicroLLM ou modelo especializado. Fronteira: Nenhum produto, agente ou crawler chama modelo diretamente. Todo chamado passa pelo gateway, com roteamento, política, custo, segurança, avaliação e log.

#### 3.4 GenDecisions

GenDecisions é o processo em que, de forma científica e sistemática, se usa Advanced Data Science para conduzir decisões específicas, com base em informação proprietária e governada do GenAKLmm, produzindo previsões, projeções e, por fim, decisões melhores, governadas, compliant e em nível de ML.

Fronteira: Ele nunca acessa dado bruto sem motor de regras. Ele nunca usa informação externa sem rótulo e validação. Ele nunca decide sem Objeto de Decisão, alternativas, evidência e Memo.

#### 3.5 MicroLLM Aluno

MicroLLM Aluno é o modelo pequeno, rápido e barato, destilado a partir do conhecimento validado do GenAKLmm, limitado ao vocabulário, processos e estilo daquela empresa, mas sempre com RAG de volta no GenAKLmm para verdade e prova. Fronteira: Pesos são para velocidade e estilo. Grafo é para verdade e prova. O aluno nunca substitui a memória.

### Parte B - GenAKLmm: O QUE e COMO

### 4. Glossário e ontologia

| <!-- rich cell -->   | <!-- rich cell -->                                                                                        |
|----------------------|-----------------------------------------------------------------------------------------------------------|
| Fonte                | Sistema de origem: ERP, CRM, e-mail, PBX, drive, chat, API, crawler, etc.                                 |
| Chunk                | Unidade mínima recuperável: parágrafo, slide, linha, segmento de voz, passo de agente, mensagem validada. |
| Claim / Fato         | Afirmação atômica extraída de um chunk. Ex: Acme renovou por R$ 240 mil em 12 jan.                        |
| Entidade             | Pessoa, Empresa, Produto, Contrato, Projeto, Decisão, Risco, Fatura, Ticket, Oportunidade.                |
| Entidade canônica    | Versão única resolvida de uma entidade real, após entity resolution.                                      |
| Evento               | Encontro de entidades no tempo: reunião, aprovação, decisão, lançamento, incidente.                       |
| KMS                  | Knowledge Management System: capturar, organizar, distribuir e reutilizar conhecimento.                   |
| JIT                  | Just In Time: entregar o conhecimento exato no momento da tarefa.                                         |
| HITL                 | Human In The Loop: humano valida, corrige, aprova ou rejeita antes de persistir ou decidir.               |
| Objeto de Decisão    | Objetivo, restrições, alternativas, incógnitas, prazo, responsável, critério de sucesso.                  |
| Decision Memo        | Saída formal do GenDecisions com recomendação, alternativas, evidências e trilha.                         |
| Regra semântica      | Política executável sobre a ontologia, aplicada em ingestão, recuperação e geração.                       |
| Distilled Node       | Nó derivado que resume chunks originais, com arestas distilled-from para cada original.                   |
| MicroLLM Aluno       | Modelo pequeno destilado do conhecimento validado de uma empresa, com adaptador LoRA.                     |

Termo

Definição nesta especificação

COMO construir a ontologia: Passo 1, listar tipos de entidades e relações com donos de negócio. Passo 2, definir atributos obrigatórios, tipos, cardinalidade e regras de sobrevivência para conflitos. Passo 3, versionar a ontologia. Qualquer mudança gera nova versão e plano de migração. Passo 4, publicar dicionário de dados com exemplos. AGENTE: Agente de Ontologia deve validar cobertura, ambiguidade e completude.

### 5. Arquitetura do ecossistema

O arquiteto deve desenhar 6 planos separados, com fronteiras claras e sem atalhos.

Plano de Memória:

GenAKLmm: ingestão, grafo, vetor, resolução, classificação, governança.

Plano de Modelos:

GenLLMGwy: roteamento, políticas, custo, segurança, avaliação.

Plano de Conhecimento em Uso:

GenCorpChat: recuperação governada, criação de conhecimento novo, KMS, JIT, HITL.

Plano de Decisão:

GenDecisions: Objeto de Decisão, precedentes, modelos, simulação, ranking.

Plano de Governança Transversal:

Motor de regras, confidencialidade, auditoria, retenção, consentimento, em todos os produtos.

Plano de Experiência:

Chat, busca, grafo, Memo, APIs, integrações, feedback loop.

Componentes mínimos: Object Storage com hash e imutabilidade, fila de ingestão idempotente, banco de grafo, banco vetorial particionado por confidencialidade, lakehouse ou relacional para espelho estruturado e auditoria, motor de regras determinístico, gateway de modelos, serviço de decisão com modelos versionados, serviço de auditoria append-only, serviço de crawlers e conectores de APIs, feature store.

COMO garantir fronteiras: Toda leitura de chunk passa pelo Gate de Recuperação. Toda chamada de modelo passa pelo GenLLMGwy. Toda saída passa pelo Gate de Geração. Toda escrita passa pelo Gate de Ingestão. Nenhum serviço pode acessar o banco de grafo ou vetorial diretamente sem passar por esses gates. Implementar com API Gateway interno, mTLS e políticas de rede.

### 6. GenAKLmm: pipeline oficial Ingest até Govern, com COMO detalhado

Ordem obrigatória. Nenhuma etapa pode ser pulada ou reordenada sem aprovação de arquitetura.

1. Ingest: capturar da fonte, gerar source_id, hash, timestamp, dono, sistema de origem. Ver Seção 7.

2. Normalize: converter para formato canônico, extrair texto, tabelas, metadados, idioma, participantes. Ver Seção 8.

3. Deduplicate: dedup exato, near-duplicate e de entidade/evento. Ver Seção 9.

4. Resolve: entity resolution e chunk resolution. Ver Seção 10.

5. Classify: classificação por chunk, entidade, atributo e relação. Ver Seção 11.

6. Vectorize: embedding de chunk, claim e descrição de linha estruturada. Ver Seção 12.

7. Graph: criar nós e arestas nas 6 camadas, com proveniência e validade. Ver Seção 13.

8. Govern: aplicar motor de regras, retenção, consentimento, máscaras, bloqueios e auditoria. Ver Seção 14.

COMO operar o pipeline: Cada item que entra vira um job com job_id, source_id, etapa atual, tentativas, erro e custo. Fila com prioridade: estruturado crítico primeiro, voz e arquivos grandes assíncronos. Retry com backoff. Dead-letter para falhas. Idempotência: reingerir mesmo hash não cria duplicata, apenas atualiza last_seen. Observabilidade por etapa: taxa de sucesso, latência, custo, taxa de dedup, taxa de resolução, taxa de classificação incerta.

### 7. Ingest: COMO capturar cada fonte

#### 7.1 Dados estruturados - Application Data Based

O QUE: ERP, CRM, HRIS, Financeiro, Procurement, Suporte, Projetos, BI, Marketing, Vendas, Logística.

COMO:

- Para cada sistema, criar conector declarativo em YAML ou JSON: sistema, endpoint, autenticação via vault, query ou tabela, campo de watermark para CDC, frequência, dono do dado, campos sensíveis, retenção.

- Usar CDC quando disponível, senão watermark por updated_at, senão batch completo com hash de linha para detectar mudança.

- Para cada linha, gerar row_id = hash(sistema + tabela + chave primária + versão), valid_from = timestamp da captura, valid_to = null até ser substituída, source_id, hash da linha.

- Nunca sobrescrever. Criar nova versão com valid_from novo e fechar a anterior com valid_to. Manter histórico para auditoria e para séries temporais.

- Registrar qualidade: completude, unicidade de chave, frescor, valores nulos, valores fora de faixa. Marcar flag de qualidade, não corrigir silenciosamente.

NOTA PARA AGENTE ESPECÍFICO: Agente de Dados Estruturados deve validar mapeamento tabela para entidade, CDC, watermark e qualidade por sistema.

#### 7.2 Dados não estruturados

COMO:

- E-mail: usar API do provedor, capturar cabeçalho, corpo, anexos, thread_id, participantes. Cada anexo vira fonte própria ligada ao e-mail por aresta attached_to.

- PDF, Word, PowerPoint, Excel: extrair texto, tabelas, metadados, autor, data. Slide individual vira chunk. Tabela de Excel vira chunks de linha mais claims numéricas.

- Memos e transcrições: capturar autor, data, contexto de reunião, participantes, local.

- Drive e arquivos: monitorar por webhook ou polling, com hash para detectar mudança, versão e permissão original.

#### 7.3 Voz - PBX e gravações

COMO passo a passo:

- Capturar áudio com metadados: call_id, participantes, número, duração, data, gravação hash.

- Transcrever com ASR com modelo aprovado pelo GenLLMGwy, com confiança por palavra.

- Diarizar: separar locutores, mapear locutor para Pessoa quando possível, com confiança. Se não for possível, manter como Speaker_1, Speaker_2.

- Segmentar em chunks de 20 a 40 segundos por turno, com timestamp de início e fim, para citação exata.

- Detectar idioma, pontuação, entidades e claims, com confiança menor que texto escrito, para ponderar no cálculo de decisão.

- Preservar áudio original com acesso mais restritivo que a transcrição. Transcrição herda confidencialidade do áudio ou superior.

#### 7.4 Trabalho de IA, buscas e chat

COMO:

- Chat de IA: registrar prompt, contexto recuperado com chunk_ids, ferramentas, raciocínio resumido, resposta final, feedback, aceite ou rejeição, custo, latência.

- Agentes: registrar plano, passos, ferramentas, entradas, saídas, erros, custo, decisão. Criar aresta used -> Chunk para saber quais evidências influenciaram.

- Buscas na internet: registrar query, resultados, cliques, trechos usados, quem buscou, para qual decisão. Guardar o que foi usado, não apenas o retornado.

- GenCorpChat: registrar sessão, tarefa, conhecimento entregue JIT, conhecimento novo criado, validador humano.

### 8. Normalize: COMO padronizar

O QUE: Converter tudo para formato canônico antes de qualquer análise.

COMO:

- Texto: normalizar encoding para UTF-8, remover controles, preservar quebras de parágrafo e tabelas. OCR para imagens e PDFs escaneados, com confiança de OCR.

- Datas: converter para ISO 8601 com fuso. Exemplo: 12/01/2026 no Brasil vira 2026-01-12. Manter formato original em metadado.

- Valores: converter para número decimal com moeda e unidade. Exemplo: R$ 240 mil vira 240000, moeda BRL, unidade original R$ 240 mil. Manter original para citação.

- Nomes: normalizar caixa, acentos para busca, mas preservar original para exibição. Criar campo de busca normalizado e campo original.

- Idioma: detectar por chunk, não por documento, pois um documento pode misturar português e inglês.

- Participantes: normalizar e-mail para minúsculo, telefone para E.164, nome para forma canônica provisória, antes da resolução final.

Exemplo de normalização: valor_texto = 'R$ 240 mil'  ->  valor_num = 240000, moeda = BRL, texto_original = 'R$ 240 mil'

NOTA PARA AGENTE ESPECÍFICO: Agente de Normalização deve validar regras de data, moeda, unidade e idioma por país e por sistema.

### 9. Deduplicate: COMO deduplicar em 3 níveis, com matemática

O QUE: Garantir que o mesmo fato não conte duas vezes. Corroboração só conta com fontes independentes após dedup.

#### 9.1 Nível 1 - Exato

COMO: Calcular SHA-256 do arquivo e do chunk normalizado. Se hash já existe, não criar novo fato. Apenas adicionar aresta de fonte ao fato existente e atualizar last_seen e contagem de fontes.

se hash(chunk_a) == hash(chunk_b)  então  chunk_a é duplicata exata de chunk_b

#### 9.2 Nível 2 - Near-duplicate

COMO: Para cada novo chunk, calcular MinHash e embedding. Comparar com candidatos por blocking, por exemplo mesmo autor e janela de tempo, ou mesmo assunto. Se similaridade acima do limiar, marcar como near-duplicate e enviar para revisão se confiança for média.

Modelos iniciais para validação:

Similaridade de Jaccard: J(A,B) = |A interseção B| / |A união B|, onde A e B são conjuntos de shingles de palavras do chunk

Similaridade de cosseno: cos(a,b) = (a . b) / (||a|| * ||b||), onde a e b são embeddings dos chunks

Regra inicial: se J > 0.85 ou cos > 0.92, então candidato a near-duplicate. Limiares devem ser calibrados por tipo de fonte.

NOTA PARA AGENTE ESPECÍFICO: Agente de Deduplicação deve calibrar limiares por fonte, medir precisão e recall, e definir quando enviar para HITL. Referência conceitual: MinHash e Jaccard para near-duplicate detection.

#### 9.3 Nível 3 - Entidade e evento

COMO: Mesmo evento pode aparecer como convite, PBX, e-mail de ata e memo. Para dedup de evento, comparar participantes resolvidos, janela temporal, assunto e local. Se participantes e janela e assunto coincidem, fundir em um único Evento com 4 fontes, não criar 4 eventos.

Regra de corroborração: Fontes que são cópias entre si contam como 1. Corroboração exige independência: autores diferentes, sistemas diferentes ou momentos diferentes, sem relação de cópia. Implementar como contagem de fontes independentes após dedup.

Corroboração(chunk) = número de source_ids independentes após dedup, não número de cópias

### 10. Resolve: COMO fazer entity resolution e chunk resolution, com matemática

#### 10.1 Entity Resolution - modelo Fellegi-Sunter

O QUE: Transformar menções em entidades canônicas. Exemplo: W. Duarte, William, wmduarte@empresa.com e ID 1042 viram uma Pessoa.

COMO passo a passo:

- Blocking: gerar candidatos por chave, como e-mail, telefone, nome normalizado mais empresa, ou CPF/CNPJ. Blocking evita comparar todos contra todos.

- Comparação por campo: para cada par candidato, comparar nome, e-mail, telefone, empresa, cargo, data. Cada campo gera um vetor de comparação gamma.

- Pontuação probabilística: calcular peso por campo com modelo Fellegi-Sunter, somar pesos, converter em probabilidade de match.

- Decisão por limiares: acima do limiar superior vira match automático. Abaixo do limiar inferior vira não-match. Entre os dois, vai para fila de revisão humana, HITL.

- Clustering: agrupar pares match em cluster transitivo, com resolução de conflitos. Se A casa com B e B casa com C, mas A não casa com C, enviar para revisão.

- Mesclagem: criar entidade canônica com IDs de origem, aliases, atributos mesclados e regra de sobrevivência. Registrar como a mesclagem foi decidida, para desfazer.

- Desfazer: se houver erro, criar nova entidade e reatribuir arestas com justificativa, sem apagar histórico.

Modelo matemático inicial, para validação por agente específico. Base conceitual: Fellegi e Sunter, 1969, A Theory for Record Linkage.

Para cada campo i, peso de concordância: w_i_concorda = log( m_i / u_i )

Para cada campo i, peso de discordância: w_i_discorda = log( (1 - m_i) / (1 - u_i) )

Peso total do par: W = soma_i w_i, onde m_i = P(concorda | match verdadeiro), u_i = P(concorda | não-match)

Decisão: se W > T_superior, match. Se W < T_inferior, não-match. Se entre, revisão humana.

Exemplo intuitivo: Concordar em e-mail corporativo raro vale muito, pois u é muito baixo. Concordar em nome João vale pouco, pois u é alto. O modelo aprende m e u por EM, sem rótulos, ou com rótulos quando houver revisão humana.

NOTA PARA AGENTE ESPECÍFICO: Agente de Entity Resolution deve estimar m e u por EM, calibrar limiares, medir precisão e recall, e definir blocking. Referência: Fellegi-Sunter, 1969.

#### 10.2 Chunk Resolution

COMO: Cada chunk tem contrato fixo:

- chunk_id, source_id, hash, embedding_id, texto, idioma, autor, timestamp, valid_from, valid_to, confidencialidade, entidades mencionadas, claims extraídas, confiança de extração, status de revisão.

- Relações entre chunks: mesmo-assunto, cópia-de, continuação-de, resposta-a, supersede, contradiz. Essas relações são essenciais para não contar o mesmo assunto várias vezes e para detectar contradições.

- Chunking: dividir por parágrafo, slide, linha, turno de voz. Usar overlap controlado de 10 a 20 porcento para não perder contexto. Nunca cortar tabela ou slide no meio. Preservar título e contexto anterior no metadado.

Chunk ideal: tamanho que preserva 1 ideia completa. Se chunk tem mais de 1 claim contraditória, dividir. Se chunk tem 0 claim, pode ser ruído ou contexto, manter como contexto, não como fato.

### 11. Classify: COMO classificar confidencialidade por chunk

O QUE: Classificação é por chunk, entidade, atributo e relação. Um mesmo documento pode ter chunks em níveis diferentes.

| <!-- rich cell -->   | <!-- rich cell -->                                      | <!-- rich cell -->                                                 |
|----------------------|---------------------------------------------------------|--------------------------------------------------------------------|
| 0 Público            | Site, deck público                                      | Qualquer usuário autenticado                                       |
| 1 Interno            | Status de projeto, memo interno                         | Funcionários, para propósito de trabalho                           |
| 2 Confidencial       | Termos de contrato, roadmap, margem                     | Papel mais necessidade, com registro                               |
| 3 Restrito           | Salário, dado pessoal, estratégia jurídica              | Clearance nominal mais propósito explícito                         |
| 4 Regulado           | Dado de saúde, dado financeiro reportável, PII sob LGPD | Apenas com aprovação de regra, log e possível agregação ou redação |

Nível

Exemplos

Quem pode recuperar

COMO:

- Regras determinísticas primeiro: padrão de CPF, CNPJ, e-mail pessoal, termos de contrato, palavras de saúde, dados financeiros. Se regra dispara, classificar no nível mais alto e registrar qual regra.

- Modelo de classificação: modelo treinado com exemplos rotulados, que prevê nível e confiança. Se confiança baixa, enviar para revisão humana.

- Herança e propagação: se chunk menciona entidade Restrita, chunk herda Restrito. Se relação liga projeto Interno a atributo Restrito, relação é Restrita. Se resumo destilado usa input Restrito, resumo é Restrito.

- Revisão humana: classificador humano pode subir ou descer nível, com justificativa. Decisão humana vence automática, com registro.

- Reclassificação: quando entidade muda de nível, reclassificar todos os chunks que a mencionam, com reindexação de vetores.

Nível(chunk) = max( nível por regra, nível por modelo, nível herdado de entidades mencionadas )

NOTA PARA AGENTE ESPECÍFICO: Agente de Classificação deve calibrar modelo, medir precisão por nível, e definir quando subir para revisão humana. Erro de sub-classificar Restrito como Interno é mais grave que o contrário.

### 12. Vectorize: COMO vetorizar texto, tabela, grafo e voz

O QUE: Todo conteúdo vira vetor para busca semântica, mas vetor nunca substitui grafo para verdade.

COMO:

- Texto: embedding do chunk com modelo aprovado pelo GenLLMGwy. Armazenar embedding_id, modelo, versão, dimensão, timestamp. Particionar índice por confidencialidade.

- Linha estruturada: gerar descrição em linguagem natural por template versionado. Exemplo: Oportunidade Expansão Acme, valor R$ 240 mil, estágio Negociação, dono Maria Silva, fechamento 15 mar, cliente Acme Ltda. Embedding dessa descrição permite busca semântica sobre dados estruturados sem expor a linha inteira.

- Grafo: embedding de entidade por GNN ou por agregação de vizinhos, para busca por similaridade de entidades e para precedentes. Ver Seção 13.

- Voz: embedding do chunk de transcrição, com metadado de confiança de ASR. Se confiança de ASR for baixa, reduzir peso do chunk na recuperação.

- Atualização: quando chunk é corrigido, reclassificado ou superseded, atualizar ou inativar vetor. Nunca manter vetor órfão.

Busca vetorial inicial: score_vetor(chunk, query) = cos(embedding_chunk, embedding_query)

Para voz: score_ajustado = score_vetor * confiança_ASR, onde confiança_ASR em [0,1]

NOTA PARA AGENTE ESPECÍFICO: Agente de Vetorização deve escolher modelo de embedding, dimensão, partição por confidencialidade e estratégia de reindexação.

### 13. Graph: COMO construir o grafo granular em 6 camadas, com matemática

| <!-- rich cell -->   | <!-- rich cell -->                                               | <!-- rich cell -->                        |
|----------------------|------------------------------------------------------------------|-------------------------------------------|
| L0 Fonte             | Source: Email, ERP Table, PBX Call, Doc, Chat, API, Crawler      | contém -> Chunk                           |
| L1 Chunk             | Chunk de texto, slide, linha, segmento de voz, mensagem validada | extrai -> Claim, menciona -> Entidade     |
| L2 Claim             | Fato atômico com confiança e validade                            | sobre -> Entidade, contradiz -> Claim     |
| L3 Entidade          | Pessoa, Empresa, Contrato, Projeto, Produto, Decisão             | trabalha-para, é-dono-de, refere-se-a     |
| L4 Evento            | Reunião, Aprovação, Decisão, Lançamento, Chat Session            | participou, decidiu, produziu             |
| L5 Regra             | Política, Lei, Regra de compliance                               | aplica-se-a -> Entidade, bloqueia -> Ação |

Camada

Nós

Relações de exemplo

COMO construir:

- Criar nós de Fonte e Chunk primeiro, com IDs, timestamps, proveniência.

- Extrair claims com modelo de extração via GenLLMGwy, com confiança, modelo e chunk de origem. Claims de baixa confiança vão para fila de revisão.

- Resolver entidades e criar ou ligar a entidade canônica. Criar arestas menciona e sobre.

- Criar Evento quando chunks compartilham participantes, tempo e assunto. Ligar chunks ao Evento.

- Criar arestas de contradição, supersede e cópia entre chunks e claims, com detector de contradição.

- Aplicar regras da Camada L5 como nós, ligadas às entidades que governam.

Modelos matemáticos iniciais para o grafo:

Message Passing em GNN: m_v^(k) = AGGREGATE( { MSG(h_v^(k-1), h_u^(k-1), e_uv) para u em vizinhos(v) } )

Atualização: h_v^(k) = UPDATE( h_v^(k-1), m_v^(k) )

GCN simplificado: H^(l) = sigma( D^(-1/2) A D^(-1/2) H^(l-1) W^(l) ), onde A é adjacência, D é grau, W é peso aprendido

TransE para relações: para tripla (head, relação, tail), objetivo é h + r ≈ t, com score = -|| h + r - t ||

Intuição: Após L camadas de message passing, o embedding de um nó resume sua vizinhança de L saltos. Isso permite encontrar precedentes, entidades similares e riscos conectados, mesmo sem texto igual.

NOTA PARA AGENTE ESPECÍFICO: Agente de Grafo e GNN deve validar qual modelo usar: GCN, GAT ou TransE, calibrar L, agregação e avaliação por link prediction e por precisão de precedentes.

### 14. Govern: COMO aplicar o motor de regras semântico nos 3 gates

O QUE: Govern é a última etapa do GenAKLmm, mas o motor de regras atua em 3 gates em todo o ecossistema. Ver Seção 16 para detalhes completos. Aqui o resumo do COMO no GenAKLmm:

- Gate 1 Ingestão: classificar, aplicar retenção, consentimento, máscara, bloquear dado proibido. Se regra de bloqueio dispara, chunk não é publicado, vai para quarentena com motivo.

- Gate 2 Recuperação: calcular subgrafo visível, clearance, propósito, inferência, separação de funções. Ver Seção 15.

- Gate 3 Geração: verificar citações, redigir PII, remover entidades não permitidas, validar que nenhuma afirmação está sem fonte permitida.

COMO implementar Govern no pipeline: Cada chunk só muda status para available após passar por Govern com sucesso. O log de Govern registra regra, decisão, timestamp e versão da regra. Se regra muda, re-executar Govern para chunks afetados, com reindexação.

### Parte C - Confidencialidade, Governança e Modelos

### 15. Confidencialidade e RAG governado: COMO recuperar sem vazar

O QUE: RAG governado é recuperação com filtro prévio por papel, clearance, propósito e confidencialidade. Nunca filtrar após a geração.

COMO passo a passo:

- Autenticar usuário, papel, clearance, propósito declarado da consulta. Propósito é obrigatório, não opcional.

- Calcular subgrafo visível: apenas nós e arestas permitidos para esse usuário e propósito. Usar controle de acesso por atributo, não apenas por papel.

- Executar 4 braços de recuperação em paralelo, apenas dentro do subgrafo visível: vetorial, BM25 por palavra-chave, travessia de grafo e temporal/estruturado.

- Fundir com Reciprocal Rank Fusion, RRF, e re-ranquear com cross-encoder, com filtro de orçamento de tokens.

- Se a resposta precisa de dado acima do clearance, não vazar. Retornar: dado insuficiente por clearance, o que falta e como solicitar acesso.

- Aplicar redação e agregação: PII mascarado, médias agregadas só se regra permitir e se houver número mínimo de indivíduos, por exemplo N >= 10.

- Registrar auditoria: quem, quando, propósito, quais chunks foram vistos, quais foram bloqueados, qual regra disparou.

Modelos matemáticos iniciais:

BM25: score_BM25(d,q) = soma_idf * ( tf * (k1+1) / (tf + k1*(1-b+b*len(d)/avg_len)) ), com k1 e b calibráveis, tipicamente k1=1.2, b=0.75

RRF: RRF(d) = soma_c 1 / (k + rank_c(d)), onde c é cada braço de recuperação, rank_c é a posição de d naquele braço, k tipicamente 60

Score final híbrido inicial: Score(d) = w_vetor * RRF_vetor(d) + w_bm25 * RRF_bm25(d) + w_grafo * RRF_grafo(d) + w_temporal * RRF_temporal(d), com soma de w = 1, calibrável por agente

Para voz: multiplicar score por confiança_ASR. Para estruturado: priorizar agregação exata quando pergunta pede número.

NOTA PARA AGENTE ESPECÍFICO: Agente de Recuperação deve calibrar pesos w, k do RRF, limiar de cross-encoder e orçamento de tokens, e medir precisão, recall e taxa de vazamento zero. Referência conceitual: Cormack, Clarke e Buettcher, 2009, RRF.

Controle de inferência: Proibir combinar peças permitidas para inferir dado Restrito. Exemplo: combinar cargo mais departamento mais faixa salarial mais bônus para identificar salário individual deve ser bloqueado, mesmo que cada peça sozinha seja Interna. Implementar como regra de grafo que detecta padrão de inferência e bloqueia.

### 16. Motor de regras semântico: COMO escrever, executar e auditar regras

O QUE: Motor determinístico, versionado e auditável. Não é um prompt. É código mais ontologia mais regras declarativas.

COMO escrever uma regra: Cada regra tem ID, nome, descrição, ontologia afetada, condição em lógica sobre o grafo, ação, severidade, dono, versão, vigência. Exemplo:

REG-004 Consentimento. Se Entidade tipo Pessoa tem consentimento = falso, então excluir todos os atributos com classificação Regulado dessa Pessoa de qualquer recuperação, em qualquer Gate. Ação: Bloqueio. Severidade: Alta. Dono: DPO.

COMO executar:

- Gate 1 Ingestão: avaliar regras sobre novo chunk e linha. Se bloqueio, quarentena. Se máscara, aplicar máscara e registrar.

- Gate 2 Recuperação: avaliar regras sobre usuário, propósito e subgrafo. Se regra de inferência dispara, bloquear combinação e registrar.

- Gate 3 Geração: avaliar regras sobre resposta gerada. Verificar cada afirmação tem citação para chunk permitido. Se não tem, remover afirmação ou marcar como desconhecido. Verificar PII, entidades não permitidas, contradições não exibidas.

COMO auditar: Cada decisão do motor registra regra_id, condição, ação, timestamp, usuário, propósito, versão da regra. Log append-only, imutável. Possível refazer decisão a partir do log com mesmas fontes e mesmas regras versionadas.

| <!-- rich cell -->     | <!-- rich cell -->                                                               | <!-- rich cell -->                           |
|------------------------|----------------------------------------------------------------------------------|----------------------------------------------|
| Separação de funções   | Pessoa A solicitou pagamento e Pessoa A é aprovador do mesmo Evento              | Bloquear, exigir outro aprovador             |
| Compliance financeiro  | Resposta financeira com menos de 2 fontes independentes ou sem fonte estruturada | Bloquear, exigir mais evidência              |
| Limitação de propósito | Dado de HR usado para pergunta de targeting de vendas                            | Bloquear                                     |
| Consentimento LGPD     | Consentimento falso para Pessoa, atributo Regulado                               | Excluir atributo de todo RAG                 |
| Retenção               | PBX com idade maior que política                                                 | Arquivar ou excluir, marcar nó expirado      |
| Contradição            | Dois claims contradizem sobre mesmo fato                                         | Exibir ambos, nunca escolher silenciosamente |
| Proibição de treino    | Dado Restrito ou Regulado em treino sem aprovação                                | Bloquear treino                              |

Regra

Condição

Ação

NOTA PARA AGENTE ESPECÍFICO: Agente de Governança deve validar cada regra com testes de unidade, testes de integração e testes de adversário, como tentativa de inferência e prompt injection via documento.

### 17. GenLLMGwy: COMO governar LLMs e MicroLLMs

O QUE: Único caminho para chamar qualquer modelo. Nenhum produto chama modelo diretamente.

COMO:

- Catálogo: registrar cada modelo com capacidades, custo por token, latência, idioma, janela, nível de segurança, avaliação de qualidade e alucinação. Incluir LLMs gerais, especializados e MicroLLMs.

- Roteamento: escolher menor modelo capaz de resolver a tarefa com qualidade exigida. Exemplo: classificação e extração vão para MicroLLM. Síntese complexa e decisão vão para LLM maior. Domínio jurídico ou financeiro vai para modelo especializado. Implementar como função de roteamento com regras e score.

- Políticas: por usuário, papel, propósito, confidencialidade e custo. Exemplo: dado Restrito nunca vai para modelo externo. Dado Regulado só vai para modelo aprovado e com log. Implementar como tabela de políticas avaliadas antes de cada chamada.

- Segurança: redigir PII antes de enviar, bloquear prompt injection vindo de documento, filtrar saída, verificar citações. Se filtro dispara, bloquear e logar.

- Custo e quota: orçamento por usuário, equipe e projeto, com alerta e bloqueio. Registrar tokens, custo e latência por chamada.

- Avaliação: cada modelo tem score contínuo. Modelo abaixo do limiar é desabilitado automaticamente. Avaliação por conjunto de teste com gabarito e por feedback humano.

- Fallback: se modelo falha, tentar próximo modelo aprovado, com registro da troca.

- Auditoria: cada chamada registra modelo, versão, prompt redigido, contexto usado com chunk_ids, saída, custo, latência e decisão do usuário.

Roteamento inicial: escolher modelo m que minimiza Custo(m) sujeito a Qualidade_estimada(m, tarefa) >= Qualidade_mínima e Segurança(m, nível) = permitido

Custo total: Custo = tokens_entrada * preço_entrada + tokens_saída * preço_saída, somado por chamada e por projeto

NOTA PARA AGENTE ESPECÍFICO: Agente de Gateway deve calibrar roteamento, limiares de qualidade, políticas de segurança e orçamentos.

### Parte D - GenCorpChat: KMS JIT

### 18. GenCorpChat: O QUE, COMO e as 4 fontes de informação nova

O QUE: KMS orientado por IA, não só chat. Capturar, organizar, distribuir JIT, reutilizar e aprender.

Funções de KMS, com COMO:

- Capturar: transformar conversa, decisão, correção e aprendizado em conhecimento estruturado, com chunk, claim e entidade. COMO: ao final da sessão, extrair claims validadas, com chunk_ids e validador humano, e enviar para pipeline do GenAKLmm.

- Organizar: classificar, deduplicar, resolver entidades e ligar ao grafo. COMO: usar pipeline Ingest até Govern, sem atalho.

- Distribuir JIT: entregar conhecimento exato no momento da tarefa. COMO: ao abrir ticket, contrato ou reunião, o sistema dispara busca governada com contexto da tarefa e entrega pacote: precedentes, contrato, decisão passada, risco, próximos passos.

- Reutilizar: sugerir conhecimento existente antes de criar novo. COMO: se resposta já existe no GenAKLmm com alta confiança e citação, reutilizar com citação, não regenerar. Medir taxa de reutilização.

- Aprender: registrar o que foi útil, corrigido e rejeitado. COMO: feedback vira sinal para melhorar recuperação, extração e roteamento.

Fluxo de uma sessão, com COMO:

Passo 1 - Entender a tarefa: usuário descreve tarefa, não apenas pergunta. Exemplo: preparar proposta, responder cliente, analisar contrato. O chat formaliza tarefa com objetivo, prazo e contexto.

Passo 2 - Recuperar governado: buscar no GenAKLmm apenas subgrafo visível. Incluir precedentes, contratos, decisões e riscos. Usar RRF da Seção 15.

Passo 3 - Identificar lacuna: verificar o que falta. Se memória não tem, acionar 4 fontes de informação nova, com aprovação do usuário quando necessário.

Passo 4 - Produzir com HITL: gerar rascunho com citações. Humano valida, corrige ou rejeita. Nenhuma informação nova de alto impacto persiste sem validação.

Passo 5 - Entregar JIT: entregar no formato da tarefa: e-mail, proposta, resumo, checklist, tabela, slide, com trilha.

Passo 6 - Persistir: se aprovado, persistir novo conhecimento no GenAKLmm via pipeline Ingest até Govern, com proveniência da conversa, fontes externas e validador.

Passo 7 - Distribuir: novo conhecimento fica disponível para outros usuários com clearance, para agentes e para GenDecisions.

Modos: Automático para baixo risco e alta confiança, com revisão posterior. HITL Obrigatório para decisões, contratos, finanças, dados Regulados e persistência. Agente para orquestração com plano visível e aprovação por passo crítico.

#### As 4 fontes de informação nova, com COMO

| <!-- rich cell -->                   | <!-- rich cell -->                                                      | <!-- rich cell -->                                                                                                                                                                                                                      |
|--------------------------------------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1. Internet                          | Busca web, documentos públicos, notícias, normas, preços, concorrentes  | Registrar query, fontes, data, o que foi usado. Marcar como externa, is_external = true, source_url, data de coleta, validador. Nunca misturar externa com proprietária sem rótulo. Validar com HITL. Revalidar se fonte externa mudar. |
| 2. LLMs e MicroLLMs via GenLLMGwy    | Síntese, extração, tradução, análise                                    | Roteamento pelo GenLLMGwy. Redação de PII. Proibido enviar Restrito para modelo externo. Registrar modelo, versão, custo, saída.                                                                                                        |
| 3. Integration APIs e fontes diretas | APIs de sistemas, parceiros, governo, bancos externos, webhooks         | Conectores com autenticação via vault, quota, cache, contrato de dados, mapeamento para ontologia, classificação da fonte. Escritas exigem HITL.                                                                                        |
| 4. Agent Crawlers                    | Agentes que navegam, coletam, monitoram e extraem de fontes autorizadas | Lista de permissão, respeito a robots e termos, limite de frequência, log de URLs, hash de conteúdo, dedup. Nunca burlar login ou paywall, nunca coletar dado pessoal sem base legal.                                                   |

Fonte

O QUE faz

COMO fazer, governado

Regra de proveniência: Informação externa nunca vira fato proprietário sem validação humana e sem marca de origem. No grafo, nós externos têm flag is_external, source_url, data de coleta e validador. Sem fonte, é rascunho, não conhecimento. Só vira conhecimento após HITL e Govern.

### 19. Agent Crawlers e Integration APIs: COMO coletar e integrar

#### 19.1 Agent Crawlers

COMO:

- Definir para cada crawler: objetivo, lista de fontes permitidas, frequência, seletores, regras de extração, política de respeito a termos, dono responsável.

- Cada coleta gera source_id, URL, hash, timestamp e conteúdo bruto. Conteúdo passa pelo pipeline do GenAKLmm, com dedup e classificação, antes de ser usado.

- Monitoramento: concorrente, norma, preço, documento público, verificação de fato. Cada tipo tem template de extração e avaliação.

- Limites: frequência máxima, timeout, retry, respeito a robots.txt, bloqueio automático se fonte retornar erro repetido.

#### 19.2 Integration APIs

COMO:

- Conectores bidirecionais: ler e, quando aprovado, escrever de volta, como criar ticket, atualizar CRM, enviar proposta.

- Cada integração tem contrato: endpoint, autenticação, campos, mapeamento para ontologia, frequência, tratamento de erro, retenção.

- Escritas externas exigem HITL e registro de quem aprovou, o que foi enviado e qual foi a resposta da API.

- Cache: respostas de API com TTL, invalidação por webhook ou por tempo, e marca de frescor no grafo.

### 20. Human in the Loop e persistência de volta: COMO validar e reaprender

| <!-- rich cell -->   | <!-- rich cell -->                                                | <!-- rich cell -->                                           |
|----------------------|-------------------------------------------------------------------|--------------------------------------------------------------|
| Validar              | Informação nova de alto impacto, contrato, finança, dado Regulado | Sem validação, não persiste como conhecimento                |
| Corrigir             | Resposta com erro, contradição ou fonte fraca                     | Correção cria nova versão, com trilha, e melhora extração    |
| Aprovar              | Persistência, envio externo, decisão de alto risco                | Aprovação registra aprovador, timestamp e escopo             |
| Rejeitar             | Informação errada, proibida ou sem fonte                          | Rejeição registra motivo e bloqueia reutilização sem revisão |
| Classificar          | Chunk com confidencialidade incerta                               | Classificação humana vence automática, com justificativa     |

Ação humana

Quando é obrigatória

Efeito

COMO persistir de volta: Após aprovação, novo conhecimento passa por Ingest até Govern. A conversa que o gerou vira Fonte. Chunks validados viram nós. Claims validadas viram fatos. Validador humano vira atributo de proveniência. A partir daí, fica disponível para outros usuários, agentes e GenDecisions, sempre respeitando clearance.

COMO reaprender: O que foi corrigido alimenta melhoria de recuperação, extração e roteamento. O que foi rejeitado alimenta lista de negação e alertas. Medir taxa de correção por fonte, por modelo e por agente, para priorizar melhorias.

### Parte E - GenDecisions: Decisão Científica

### 21. GenDecisions: O QUE e COMO calcular decisões

O QUE: Processo científico e sistemático para conduzir decisões específicas, com base em informação proprietária e governada do GenAKLmm, produzindo previsões, projeções e decisões melhores, governadas e compliant.

COMO passo a passo, do início ao fim:

Passo 1 - Formalizar: Transformar pergunta em Objeto de Decisão. Objetivo mensurável, restrições duras e moles, alternativas iniciais, incógnitas, prazo, responsável, critério de sucesso. Incluir restrições de governança do motor de regras. Validar Objeto com usuário antes de calcular.

Passo 2 - Recuperar evidência governada: Buscar no GenAKLmm apenas subgrafo visível. Incluir estruturado para números e não estruturado para contexto. Registrar queries e chunk_ids.

Passo 3 - Pontuar evidência: Para cada chunk e claim, calcular peso por corroborração após dedup, recência, autoridade da fonte, confiança de extração e qualidade. Marcar contradições explicitamente.

Passo 4 - Encontrar precedentes: kNN sobre decisões passadas no grafo. O que foi feito, por quem, com que evidência, e qual foi o resultado real. Ver Seção 22.

Passo 5 - Gerar alternativas: Alternativas viáveis, incluindo status quo, piloto, adiamento e cancelamento. Eliminar alternativas que violam regras semânticas.

Passo 6 - Prever e simular: Para cada alternativa, prever resultado com modelos. Gerar distribuição, não apenas ponto. Simular cenários e sensibilidade. Ver Seção 23.

Passo 7 - Calcular valor esperado: Valor Esperado = soma de Probabilidade x Valor - Custo. Ajustar por risco, reversibilidade e aderência estratégica. Calcular confiança a partir de cobertura e acordo das evidências.

Passo 8 - Produzir Memo: Recomendação, alternativas, evidências com citações, contradições, dados bloqueados, incertezas, próximos passos e o que mudaria a recomendação.

Passo 9 - Registrar e aprender: Gravar decisão e resultado esperado como Evento de Decisão no GenAKLmm. Quando resultado real chegar, comparar previsto versus real e atualizar aprendizado.

Regra de ouro: Se evidência é insuficiente, dizer que é insuficiente, indicar o que falta e estimar custo de decidir sem ela, em vez de inventar confiança.

### 22. Modelos de Data Science: COMO prever, classificar, clusterizar e simular

| <!-- rich cell -->              | <!-- rich cell -->                                   | <!-- rich cell -->                         | <!-- rich cell -->                                                                                   |
|---------------------------------|------------------------------------------------------|--------------------------------------------|------------------------------------------------------------------------------------------------------|
| Regressão linear e regularizada | Previsão de receita, custo, prazo, churn             | Séries estruturadas mais features de grafo | Minimizar erro quadrático com regularização L1/L2, validar fora da amostra                           |
| Regressão logística             | Probabilidade de sucesso, aprovação, inadimplência   | Features estruturadas mais claims          | p = sigmoid(w x + b), calibrar probabilidade                                                         |
| Árvore de decisão               | Regras explícitas e explicáveis                      | Features de decisões passadas              | Dividir por ganho de informação ou Gini, podar para evitar overfitting                               |
| Random Forest                   | Voto robusto, redução de variância                   | Muitas features, precedentes               | Treinar muitas árvores com bootstrap, prever por moda ou média                                       |
| Gradient Boosting               | Correção iterativa de erro, alta precisão em tabular | Dados estruturados mais erro passado       | F(m) = F(m-1) + eta h(m), onde h corrige resíduo, eta é taxa de aprendizado                          |
| kNN                             | Precedentes mais similares                           | Embeddings de decisões mais grafo          | Encontrar k vizinhos por cosseno, prever por moda ou média ponderada                                 |
| k-Means                         | Segmentação de clientes, riscos, projetos            | Embeddings de entidades                    | Iterar: atribuir cada ponto ao centroide mais próximo, atualizar centroide como média, até convergir |
| Séries temporais                | Previsão de demanda, sazonalidade, tendência         | Séries estruturadas com validade temporal  | Decompor tendência, sazonalidade e resíduo, validar com backtest                                     |
| Redes neurais                   | Padrões em texto e multimodal                        | Chunks mais embeddings                     | a = sigmoid(W x + b) em camadas, com dropout e validação                                             |
| LLM com RAG governado           | Síntese, decomposição, alternativas, Memo            | Apenas subgrafo permitido, com citações    | Via GenLLMGwy, com Gate 3 exigindo citação                                                           |
| Simulação Monte Carlo           | Distribuição e sensibilidade                         | Distribuições de parâmetros                | Amostrar N cenários, calcular resultado para cada, estimar distribuição                              |

Família

Uso no GenDecisions

Entrada do GenAKLmm

COMO inicial

Modelos matemáticos iniciais para validação:

Gini: G = 1 - soma_k p_k^2, onde p_k é proporção da classe k no nó

Regressão: y_chapeu = w x + b, com perda MSE = (1/n) soma (y - y_chapeu)^2

Logística: p = 1 / (1 + exp(-(w x + b)))

Gradient Boosting: F_m(x) = F_{m-1}(x) + eta * h_m(x), onde h_m minimiza perda sobre resíduos

kNN: previsão = moda ou média dos k vizinhos mais próximos por cos ou euclidiana

k-Means: mu_j = média dos pontos no cluster j, repetir até convergir

Rede neural: a = sigma(W x + b), com sigma como sigmoid ou ReLU, em camadas

NOTA PARA AGENTE ESPECÍFICO: Agente de Data Science deve escolher modelo por tipo de dado, calibrar hiperparâmetros, validar fora da amostra, medir calibração e explicar modelo para decisão de alto risco.

### 23. Cálculo da decisão: valor esperado, utilidade, risco, valor da informação, Monte Carlo

O QUE: Decisão não é escolher a opção com maior previsão pontual. É escolher a opção com maior utilidade esperada, sob incerteza, risco e governança.

Modelo 1 - Valor esperado e utilidade esperada:

Valor Esperado: EV(d) = soma_i P(resultado_i | d) * Valor(resultado_i) - Custo(d)

Utilidade Esperada: EU(d) = soma_i P(resultado_i | d, evidência) * U(resultado_i, d), onde U é utilidade, que pode incluir aversão a risco

Decisão ótima: d* = argmax_d EU(d), sujeito a restrições de governança e compliance

COMO: Para cada alternativa, listar resultados possíveis, estimar probabilidade com modelos do GenDecisions, atribuir valor e utilidade com dono de negócio, calcular EV e EU, ordenar. Registrar probabilidades, valores e fontes. Se utilidade não for linear, como aversão a perda, usar função de utilidade côncava, calibrada com negócio.

Modelo 2 - Atualização Bayesiana:

Posterior: P(theta | dados) = P(dados | theta) * P(theta) / P(dados), onde theta é parâmetro incerto, como demanda, e dados são evidência do GenAKLmm

COMO: Começar com prior a partir de precedentes. Atualizar com nova evidência, como novo contrato ou nova chamada de PBX. Recalcular EV com posterior. Registrar prior, likelihood e posterior para auditoria.

Modelo 3 - Valor da informação:

Valor da Informação Perfeita: VPI = E[ max_d EU(d | informação perfeita) ] - max_d EU(d | evidência atual)

Valor da Informação Amostral: EVSI = E[ max_d EU(d | nova amostra) ] - max_d EU(d | evidência atual)

COMO: Se VPI é alto, vale a pena coletar mais dado antes de decidir. Se VPI é baixo, decidir agora. O GenDecisions deve recomendar: decidir agora, coletar dado X, ou fazer piloto. O custo de coletar dado deve ser comparado com VPI. AGENTE: Agente de Decisão deve validar cálculo de VPI e EVSI por caso.

Modelo 4 - Risco e reversibilidade:

Risco ajustado inicial: Score(d) = EU(d) - lambda * Risco(d) + mu * Reversibilidade(d), onde lambda é aversão a risco e mu é valor da reversibilidade, calibráveis

Exemplo de risco: Risco(d) = P(pior resultado) * Perda(pior resultado), ou desvio padrão da distribuição de resultados

COMO: Alternativa irreversível com alto downside deve ser penalizada, mesmo com EV alto. Alternativa reversível, como piloto, ganha bônus. Registrar lambda e mu usados.

Modelo 5 - Monte Carlo e sensibilidade:

Monte Carlo: para s = 1 até N, amostrar theta_s de P(theta), calcular resultado_s = Modelo(d, theta_s), estimar distribuição de resultado_s

Sensibilidade: variar um parâmetro por vez, medir mudança em EV(d), identificar qual parâmetro mais muda a decisão

COMO: Amostrar N = 1000 ou mais cenários, com seed fixa para reprodutibilidade. Gerar distribuição, intervalo de confiança, probabilidade de atingir meta, pior caso. Fazer análise de sensibilidade para as 3 variáveis mais importantes. Registrar seed, N, distribuições e resultados. AGENTE: Agente de Simulação deve validar distribuições, N e reprodutibilidade.

Modelo 6 - Confiança da decisão:

Confiança inicial: Conf(d) = w1 * Cobertura + w2 * Acordo + w3 * Corroboração + w4 * Frescor, onde cada termo em [0,1] e soma de w = 1

Cobertura = fração de incógnitas cobertas por evidência. Acordo = 1 - taxa de contradição. Corroboração = fração de claims com >=2 fontes independentes. Frescor = fração de evidência dentro da validade.

COMO: Se confiança é baixa, o Memo deve dizer que é baixa, indicar o que falta e estimar custo de decidir sem essa evidência. Nunca inflar confiança com texto confiante.

### Parte F - Destilação e MicroLLM Aluno

### 24. Destilação: COMO destilar sem perder granularidade

Pergunta original: GenAKLmm deve ser distilled? Resposta: Não destile a memória base. Destile as visões derivadas dela.

O QUE: Destilação de conteúdo é resumir. Destilação de modelo é professor treinar aluno. Destilação de grafo é fundir nós e podar arestas para acelerar. O tipo 2 é ótimo. Os tipos 1 e 3 são perigosos se substituírem o original.

COMO destilar sem perder granularidade:

- Manter Raw imutável: fonte, chunk, claim e entidade canônica nunca são apagados ou substituídos por resumo. São a verdade auditável.

- Criar Distilled Node: resumo de entidade, resumo de projeto, resumo de decisão, embedding comprimido, supernó. Cada nó destilado tem arestas distilled-from para todos os chunks originais que o geraram.

- Versionar destilado: cada destilado tem versão, modelo usado, timestamp, chunk_ids de origem e validador humano, se houver. Re-gerar quando chunk novo chega.

- Herança de confidencialidade: destilado herda nível mais alto dos inputs. Se um input é Restrito, destilado é Restrito.

- Nunca destilar fato: número financeiro, data, cláusula, valor de decisão, dado Regulado. Fato não se resume, se preserva.

- Nunca destilar contradição: se duas fontes discordam, destilado preserva as duas, não resolve.

- Usar destilado para acesso, não para armazenamento: GenCorpChat distribui destilado JIT, mas com link para granular. GenDecisions calcula no granular e apresenta destilado no Memo, com citações para granular.

Modelo matemático inicial para destilação de conteúdo:

Destilado = Função_resumo( chunks_originais ), com restrição: cada afirmação no Destilado deve ter pelo menos 1 chunk_original que a sustenta, e cada chunk_original contraditório deve ser preservado como contradição

Perda de informação inicial: Perda = 1 - (número de claims preservadas no destilado / número total de claims nos originais), medir e registrar. Se Perda > limiar, não usar destilado para decisão de alto risco.

NOTA PARA AGENTE ESPECÍFICO: Agente de Destilação deve validar função de resumo, medir perda de informação, e definir limiares por tipo de decisão.

### 25. MicroLLM Aluno: COMO evoluir de RAG para aluno corporativo, com matemática

Pergunta original: Com o tempo, GenAKLmm deve se tornar um MicroLLM aluno limitado somente ao conhecimento corporativo? Resposta: Não virar, mas gerar. GenAKLmm continua sendo fonte da verdade. MicroLLM Aluno é interface rápida e destilada dessa verdade.

O QUE: MicroLLM Aluno é modelo pequeno, rápido, barato, que conhece profundamente aquela empresa: vocabulário, processos, clientes, produtos, estilo. Mas sempre com RAG de volta no GenAKLmm para verdade e prova.

COMO evoluir em 3 fases:

#### Fase 1 - RAG puro

COMO: Modelo geral responde usando apenas o que recupera do GenAKLmm. Nada está nos pesos. Lento, mas 100 porcento auditável. É o ponto de partida.

#### Fase 2 - Fine-tuning leve com conhecimento validado

COMO: Treinar adaptador LoRA apenas com conhecimento já validado por HITL no GenCorpChat e com decisões registradas no GenDecisions. Não treinar com lixo, e-mail bruto ou chunk não validado. Treinar só com o que já virou conhecimento. Registrar conjunto de treino com chunk_ids, validadores e nível de confidencialidade.

Modelo matemático inicial: LoRA, Hu et al., 2021.

Peso adaptado: W = W0 + (alfa / r) * B * A, onde W0 é peso pré-treinado congelado, B é d x r, A é r x k, r é rank pequeno, tipicamente 8 a 64, alfa é escala

Forward: h = W0 x + (alfa / r) * B A x

Parâmetros treináveis: r * (d + k), muito menor que d * k original. Exemplo: rank 8 reduz até 99 porcento dos parâmetros treináveis em muitos casos.

COMO calibrar: Escolher r, alfa, camadas alvo, taxa de aprendizado, épocas. Avaliar em conjunto de teste com gabarito corporativo. Medir alucinação, aderência a regras e qualidade. Se modelo piora, descartar adaptador e manter versão anterior. Versionar adaptador com snapshot do GenAKLmm usado no treino.

NOTA PARA AGENTE ESPECÍFICO: Agente de Fine-tuning deve validar LoRA, calibrar r e alfa, medir catastrophic forgetting e alucinação, e assinar versão do adaptador.

#### Fase 3 - MicroLLM Aluno por empresa e por área

COMO: Cada empresa tem seu MicroLLM Aluno, com adaptador próprio, que roda até offline, dentro da empresa, sem mandar dado Restrito para modelo externo. Ele nunca responde sozinho. Fluxo: 1) Aluno entende rápido a pergunta e formula busca. 2) Busca no GenAKLmm subgrafo permitido. 3) Gera resposta grounded nessa evidência, com citações. 4) Gate 3 verifica citações e bloqueia se não houver fonte.

Modelo matemático inicial: Knowledge Distillation, Hinton, Vinyals e Dean, 2015.

Softmax com temperatura: p_i(T) = exp(z_i / T) / soma_j exp(z_j / T), onde z é logit, T > 1 achata distribuição e revela dark knowledge

Perda de destilação: L_KD = T^2 * KL( p_professor(T) || p_aluno(T) ), onde KL é divergência de Kullback-Leibler

Perda total: L = alfa * CE(y, q_aluno) + (1 - alfa) * T^2 * KL(p_professor(T) || p_aluno(T)), onde CE é cross-entropy com rótulo verdadeiro y, alfa em [0,1]

COMO destilar: Professor é LLM grande via GenLLMGwy. Aluno é MicroLLM. Treinar aluno com perda total, usando dados validados do GenAKLmm como y e saídas do professor como soft labels. Medir qualidade do aluno versus professor em tarefas corporativas. Se aluno atinge limiar, promover. Se não, manter professor para aquela tarefa.

NOTA PARA AGENTE ESPECÍFICO: Agente de Destilação de Modelos deve calibrar T e alfa, medir dark knowledge preservado, e validar que aluno não vaza dado Restrito nos pesos.

Por que não limitar somente ao corporativo: Aluno precisa de conhecimento geral, linguagem, raciocínio, matemática, código, mais conhecimento corporativo. Fórmula: Modelo base geral + Adaptador corporativo + RAG no GenAKLmm. Se treinar só com corporativo, modelo esquece como raciocinar, catastrophic forgetting.

Riscos e COMO mitigar:

- Alucinação com cara de verdade corporativa: mitigar exigindo citação do GenAKLmm no Gate 3, sempre.

- Vazamento por pesos: mitigar treinando só até nível Confidencial, nunca Restrito ou Regulado sem aprovação explícita. Testar vazamento por completamento de frase.

- Conhecimento congelado: mitigar com re-treino contínuo, versionamento, e RAG sempre trazendo dado fresco, mesmo com pesos antigos. Cada versão do aluno aponta para snapshot do GenAKLmm usado.

- Perda de contradição: mitigar nunca usando aluno como única fonte para decisão de alto risco. Decisão de alto risco sempre valida no grafo granular.

Arquitetura final:

GenAKLmm (Fonte da verdade) > Conhecimento validado por HITL > GenLLMGwy (Treina e governa) > LoRA / Destilação > MicroLLM Aluno > Na pergunta, busca de volta no GenAKLmm (RAG Governado) > Resposta com citação

Regra de ouro: Pesos são para velocidade e estilo. Grafo é para verdade e prova. Nunca tome decisão de alto valor, financeira, jurídica ou estratégica, apenas com base no que o MicroLLM aluno lembra. Sempre valide no GenAKLmm.

### Parte G - Entrega

### 26. APIs, contratos e formatos

- GenAKLmm Search API: entrada query, user_id, papel, clearance, propósito, filtros. Saída chunks com chunk_id, texto, score, confidencialidade, source_id, entity_ids, citações.

- GenCorpChat Ask API: entrada tarefa, contexto, modo HITL. Saída resposta com citações, fontes novas, lacunas, proposta de persistência, validador necessário.

- GenCorpChat Persist API: entrada conteúdo validado, fontes, validador. Saída chunk_ids criados e status de Govern.

- GenLLMGwy Call API: entrada tarefa, modelo preferido, confidencialidade, orçamento. Saída modelo usado, resposta, custo, latência, avaliação.

- GenDecisions Ask API: entrada pergunta, objetivo, restrições, prazo. Saída Objeto de Decisão, alternativas, previsões, ranking, Memo.

- GenDecisions Record API: entrada decisão escolhida, justificativa. Saída decision_id e arestas criadas.

- Governança API: avaliação de regra, solicitação de acesso, log de auditoria.

COMO especificar: Contratos OpenAPI, com exemplos, erros, paginação, idempotência, versionamento. Formatos: Objeto de Decisão com decision_id, question, objective, constraints, alternatives, unknowns, deadline, owner, success_criteria, evidence_ids, governance_context. Decision Memo com recomendação, alternativas, evidências, contradições, dados bloqueados, incertezas, próximos passos, o que mudaria a recomendação, trilha de auditoria.

### 27. Segurança, LGPD, auditoria

Autenticação:

SSO, MFA, papéis, clearance, propósito. Acesso por atributo, não apenas por papel. COMO: implementar com provedor de identidade, tokens de curta duração, escopo por propósito.

Criptografia:

Em repouso e em trânsito. Chaves gerenciadas. Regulado com criptografia adicional e segregação. COMO: usar KMS, rotação de chaves, segregação por nível.

LGPD e GDPR:

Base legal, finalidade, minimização, consentimento, acesso, correção e eliminação. COMO: eliminar deve propagar para grafo, vetor e logs, com registro da eliminação, sem manter o dado. Implementar job de eliminação com verificação.

Mascaramento:

PII mascarado por padrão em logs, prompts e saídas, salvo quando regra permite e clearance exige. COMO: mascarar por padrão, desmascarar apenas com aprovação e log.

Retenção:

Política por tipo de fonte e nível. Expiração automática com marcação no grafo. COMO: job de retenção com regra versionada.

Auditoria:

Log imutável append-only: quem, quando, propósito, o que foi visto, o que foi bloqueado, qual regra disparou, qual modelo foi usado, qual decisão foi tomada. COMO: usar store append-only com hash encadeado.

Segregação:

Nunca misturar dados de clientes diferentes sem isolamento lógico, se multi-tenant. COMO: tenant_id em todos os nós, vetores e logs, com filtro obrigatório.

Testes obrigatórios: vazamento por inferência, prompt injection via documento, acesso cruzado entre níveis, recuperação de embedding Restrito por usuário sem clearance, vazamento via modelo externo. Todos devem bloquear e logar.

### 28. Observabilidade, qualidade, avaliação e testes

COMO medir:

- GenAKLmm: cobertura por fonte, frescor, taxa de dedup, precisão de entity resolution, precisão de extração, precisão de classificação, precisão e recall de recuperação, taxa de citação correta, taxa de vazamento zero.

- GenCorpChat: taxa de reutilização, taxa de persistência aprovada, tempo para encontrar conhecimento, taxa de correção humana, satisfação por tarefa, taxa de conhecimento novo útil após 30 dias.

- GenLLMGwy: custo por chamada, latência, qualidade por modelo, taxa de fallback, taxa de bloqueio por política.

- GenDecisions: acurácia versus real, calibração de probabilidade, erro de previsão, tempo para decisão, taxa de adoção, arrependimento após resultado real.

- MicroLLM Aluno: qualidade versus professor, alucinação, aderência a regras, custo, latência, vazamento por pesos.

COMO avaliar: Conjunto de teste com gabarito para recuperação, extração, classificação e decisão. Avaliação humana por amostragem para Memo e para conhecimento novo. Monitoramento de drift para modelos e para dados. Dashboards por fonte, nível, regra e modelo. Feedback loop: toda decisão registrada deve ter acompanhamento de resultado real.

### 29. Experiência: Chat JIT e Decision Memo

Chat do GenCorpChat: conversa com contexto da tarefa, citações clicáveis, sugestão de conhecimento existente, proposta de persistência, modo HITL visível, histórico com trilha.

KMS JIT: ao abrir ticket, contrato, proposta ou reunião, o sistema entrega automaticamente pacote: precedentes, contrato, decisão passada, risco, próximos passos. Sem busca manual. COMO: trigger por evento de abertura de tarefa, com busca governada e pacote pré-montado.

Decision Memo: estrutura obrigatória:

1. Pergunta e Objeto de Decisão

2. Recomendação em uma frase, com confiança e valor esperado

3. Alternativas em tabela: valor esperado, custo, risco, reversibilidade, aderência a regras

4. Evidências com citações clicáveis

5. Contradições e como foram tratadas

6. Dados bloqueados por confidencialidade e por que

7. Incertezas e o que falta

8. Cenários base, otimista, pessimista, com sensibilidade

9. Próximos passos e responsável

10. O que mudaria a recomendação

11. Trilha de auditoria

Regra de UX: Nunca mostrar chunk Restrito ou Regulado para usuário sem clearance, mesmo como preview ou snippet. Nunca mostrar contagem que permita inferência de dado restrito.

### 30. Roadmap, riscos, anti-padrões e critérios de aceite

| <!-- rich cell -->            | <!-- rich cell -->                                                            | <!-- rich cell -->                                           |
|-------------------------------|-------------------------------------------------------------------------------|--------------------------------------------------------------|
| Fase 0 - Fundação             | Ontologia, grafo, contratos, motor de regras v1, auditoria, GenLLMGwy v1      | Ontologia aprovada, regras nos 3 gates, gateway roteando     |
| Fase 1 - GenAKLmm Core        | Ingestão de 3 fontes, dedup, chunking, grafo, busca híbrida                   | Busca com citações, sem vazamento                            |
| Fase 2 - Governança           | Classificação por chunk, RAG com clearance, motor semântico completo          | Testes de vazamento e inferência passando                    |
| Fase 3 - Estruturado mais Voz | ERP e CRM, PBX com ASR                                                        | Números via estruturado, voz com timestamps                  |
| Fase 4 - GenCorpChat v1       | KMS, JIT, HITL, 4 fontes, persistência de volta                               | Conhecimento novo persistido com validação e trilha          |
| Fase 5 - GenDecisions v1      | Objeto de Decisão, precedentes, previsão tabular, Memo                        | Memo completo com valor esperado e citações                  |
| Fase 6 - Destilação e Aluno   | Distilled Nodes, LoRA, MicroLLM Aluno v1                                      | Aluno com qualidade acima do limiar, sem vazamento por pesos |
| Fase 7 - Avançado             | Monte Carlo, séries temporais, crawlers em escala, feedback de resultado real | Previsão versus real monitorado                              |
| Fase 8 - Escala               | Multi-tenant, otimização de custo, curadoria em escala                        | SLA, custo por decisão e qualidade estáveis                  |

Fase

Entrega

Critério de saída

Riscos e anti-padrões, com COMO evitar:

Anti-padrão 1:

Tratar LLM como memória. Correto: LLM é síntese, memória é grafo mais vetor governado.

Anti-padrão 2:

Filtrar confidencialidade após a geração. Correto: filtrar antes da recuperação.

Anti-padrão 3:

Contar duplicata como corroboração. Correto: dedup antes de contar.

Anti-padrão 4:

Classificar documento inteiro. Correto: classificar por chunk, atributo e relação.

Anti-padrão 5:

Regra apenas em prompt. Correto: regra executável e auditável.

Anti-padrão 6:

Chat sem persistência. Correto: conhecimento novo validado volta para GenAKLmm.

Anti-padrão 7:

Chamar modelo direto, sem gateway. Correto: todo modelo passa pelo GenLLMGwy.

Anti-padrão 8:

Destilar memória base e apagar granular. Correto: destilar como camada, com distilled-from.

Anti-padrão 9:

MicroLLM aluno como única fonte. Correto: aluno mais RAG no GenAKLmm, sempre.

Anti-padrão 10:

Previsão sem intervalo. Correto: sempre distribuição, cenários e sensibilidade.

Critérios de aceite: O sistema só está pronto quando todos passam:

- Toda pergunta retorna citações válidas para chunks permitidos, sem alucinação em auditoria humana.

- Usuário sem clearance não consegue recuperar, inferir ou ver snippet de chunk Restrito.

- Mesmo fato em 3 fontes conta como 1, com 3 fontes ligadas.

- Número financeiro vem de agregação reproduzível, não de estimativa.

- Duas fontes contraditórias são exibidas, não ocultadas.

- Regras de separação de funções, consentimento e propósito bloqueiam e logam.

- GenCorpChat: conhecimento novo só persiste após HITL e Govern, com proveniência externa marcada.

- GenLLMGwy: nenhuma chamada de modelo ocorre fora do gateway, com custo e modelo registrados.

- Memo contém recomendação, alternativas, valor esperado, risco, evidências e trilha.

- Cada decisão pode ser refeita a partir do log, com mesmas fontes e regras versionadas.

- Eliminação de dado pessoal propaga para grafo, vetor e logs, com registro da eliminação.

- MicroLLM Aluno: qualidade acima do limiar, sem vazamento por pesos, com versão e snapshot registrados.

- Busca híbrida governada responde dentro do SLA, com custo por decisão monitorado.

### 31. Anexos: exemplos completos e checklist do arquiteto

#### Anexo A - Exemplo de ciclo completo

1. GenAKLmm tem contrato Acme, decisão passada de renovação e ticket de suporte. 2. Usuário abre GenCorpChat para preparar proposta. O chat entrega JIT: contrato, decisão passada, risco de suporte 24h. 3. Falta preço de concorrente. O chat usa Internet e Agent Crawler para buscar preço público, com fonte externa marcada. Usa GenLLMGwy para sintetizar com MicroLLM especializado. Humano valida. 4. Novo conhecimento, preço de concorrente validado, persiste no GenAKLmm. 5. Usuário pergunta no GenDecisions: devemos propor renovação com suporte 24h? O sistema formaliza, recupera evidência, encontra precedentes, simula cenários, calcula valor esperado com EV e EU, e entrega Memo com recomendação. 6. Decisão registrada volta para GenAKLmm. 7. Com o tempo, MicroLLM Aluno aprende esse padrão e responde mais rápido na próxima proposta, mas sempre validando no GenAKLmm.

#### Anexo B - Exemplo de evidência granular

Fonte: PBX Call 8821, 12 jan, 14:02, Maria e João. Chunk 4, 14:10 a 14:40: João diz que Acme sinalizou renovação de R$ 240 mil, com condição de suporte em 24h. Claim: Acme, condição, suporte 24h, confiança 0.82. Entidades: Acme, Maria, João, Contrato 104. Confidencialidade: Confidencial. Relações: Evento Call 8821, participou Maria, participou João, sobre Contrato 104. Combinada com linha do CRM Oportunidade 881, valor R$ 240 mil, estágio Negociação, corrobora o valor, mas adiciona condição que altera custo e valor esperado. Cálculo: EV com suporte 24h = P(sucesso) * Valor - Custo_suporte. Sem suporte, EV é maior, mas P(sucesso) cai. O GenDecisions deve mostrar os dois cenários.

#### Anexo C - Exemplo de regra formal

REG-004 Consentimento. Se Entidade tipo Pessoa tem consentimento = falso, então excluir todos os atributos com classificação Regulado dessa Pessoa de qualquer recuperação, em qualquer Gate. Ação: Bloqueio. Severidade: Alta. Dono: DPO. Log obrigatório.

#### Anexo D - Exemplo de cálculo de decisão com números

Alternativa A: Lançar agora. P(sucesso) = 0.60, Valor se sucesso = R$ 1.000.000, P(falha) = 0.40, Valor se falha = -R$ 200.000, Custo = R$ 100.000. EV(A) = 0.60*1.000.000 + 0.40*(-200.000) - 100.000 = R$ 420.000.

Alternativa B: Piloto com 20 clientes. P(sucesso) = 0.70, Valor se sucesso = R$ 500.000, P(falha) = 0.30, Valor se falha = -R$ 50.000, Custo = R$ 50.000. EV(B) = 0.70*500.000 + 0.30*(-50.000) - 50.000 = R$ 285.000.

EV(A) maior que EV(B), mas A é irreversível e tem downside maior. Se aversão a risco lambda é alta, B pode vencer no Score ajustado. O Memo deve mostrar EV, distribuição, risco e reversibilidade, não apenas EV. E deve mostrar que, se coletarmos dado sobre demanda, VPI pode justificar adiar e fazer piloto primeiro.

#### Anexo E - Checklist para o arquiteto

- Desenhar diagrama do ecossistema com GenAKLmm, GenCorpChat, GenDecisions, GenLLMGwy e MicroLLM Aluno, com os 3 gates.

- Definir ontologia, dicionário de entidades e relações, e esquema do grafo granular.

- Definir esquema do índice vetorial particionado por confidencialidade.

- Definir mapeamento de cada sistema estruturado para o grafo, com CDC e qualidade.

- Definir pipeline Ingest até Govern, chunking, dedup e resolução, com métricas e modelos matemáticos calibrados.

- Definir taxonomia de confidencialidade e regras de herança.

- Definir motor de regras com formato, versionamento e logs.

- Definir GenLLMGwy: catálogo, roteamento, políticas, custo, avaliação, fallback.

- Definir GenCorpChat: fluxos KMS, JIT, HITL, 4 fontes, persistência de volta.

- Definir GenDecisions: Objeto de Decisão, modelos, simulação, Memo, feedback de resultado real, com fórmulas de EV, EU, VPI, Monte Carlo.

- Definir Destilação: Distilled Nodes, perda de informação, herança de confidencialidade.

- Definir MicroLLM Aluno: LoRA, Knowledge Distillation, versionamento, testes de vazamento e avaliação versus professor.

- Definir APIs OpenAPI para os 4 produtos mais Aluno.

- Definir avaliação, observabilidade e plano de testes de segurança.

- Definir roadmap, SLA, custo e rollout por fases.

### 32. Referências e modelos para validação por agentes

As fórmulas neste documento são hipóteses iniciais. Cada uma deve ser completada, calibrada e validada por um agente específico, com testes e assinatura, antes de ir para produção.

| <!-- rich cell -->                             | <!-- rich cell -->                                                         | <!-- rich cell -->              |
|------------------------------------------------|----------------------------------------------------------------------------|---------------------------------|
| Fellegi-Sunter para Entity Resolution          | Fellegi e Sunter, 1969, A Theory for Record Linkage                        | Agente de Entity Resolution     |
| Jaccard e MinHash para near-duplicate          | Near-duplicate detection por shingles e MinHash                            | Agente de Deduplicação          |
| BM25 e RRF para recuperação híbrida            | Cormack, Clarke e Buettcher, 2009, RRF                                     | Agente de Recuperação           |
| GNN Message Passing, GCN, TransE               | Gilmer et al., Message Passing Neural Networks; TransE para grafos         | Agente de Grafo e GNN           |
| Knowledge Distillation com temperatura e KL    | Hinton, Vinyals e Dean, 2015, Distilling the Knowledge in a Neural Network | Agente de Destilação de Modelos |
| LoRA                                           | Hu et al., 2021, Low-Rank Adaptation                                       | Agente de Fine-tuning           |
| Utilidade esperada, Bayes, Valor da Informação | Savage, 1954; Raiffa e Schlaiffer; teoria de decisão Bayesiana             | Agente de Decisão               |
| Monte Carlo e sensibilidade                    | Simulação Monte Carlo, análise de sensibilidade                            | Agente de Simulação             |
| Regressão, classificação, boosting, clustering | Modelos clássicos de ML, de regressão linear a gradient boosting           | Agente de Data Science          |
| LGPD e GDPR                                    | Lei Geral de Proteção de Dados, GDPR                                       | Agente de Governança e DPO      |

Modelo

Referência conceitual

Agente que deve validar

Fim do documento final v3.0. Manter versionado. Qualquer mudança em ontologia, regra, modelo ou fórmula deve gerar nova versão, com migração, reindexação, re-treino e revalidação planejados.
<!-- PAGE_END 1 -->