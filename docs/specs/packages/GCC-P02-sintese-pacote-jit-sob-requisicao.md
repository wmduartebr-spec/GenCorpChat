# SpecDD — GCC-P02 Síntese de pacote de conhecimento JIT sob requisição explícita

**Tipo:** Serviço
**Versão/estado:** draft
**Owner:** wduarte
**Data:** 2026-11-21
**SHA do baseline auditado:** não se aplica — nenhum código existe ainda para este pacote
**Origem:** DP-001, DP-002
**Dependências bloqueantes:** GCC-P01 (homologação rasa em andamento, hash `5d33ebfd2152`); este pacote não avança para RED enquanto GCC-P01 não tiver veredito HOMOLOGAR

## 1. Problema, contexto e objetivo

Quem precisa do resultado: a mesma pessoa usuária de GCC-P01, no momento em que abre uma tarefa (preparar proposta, responder cliente, revisar contrato) e precisaria hoje fazer várias buscas manuais no GenAKLmm para montar o contexto da tarefa. Problema observável: GCC-P01 só responde a uma pergunta por vez; não existe hoje nenhuma forma de pedir "monte o pacote de conhecimento desta tarefa" e receber de volta um conjunto estruturado (precedentes, contrato, decisão passada, risco, próximos passos), como descrito nas seções 15–20/26–31 do documento V3 (`docs/sources/genaklmm-corpchat-decisions-v3/document-high-res.md`, linha 653 e 1028).

Investigação feita antes de escrever esta spec (2026-11-21): busquei em todo o ecossistema Gen\* (GenWorkflow, GenCore0/1/2) por qualquer mecanismo real de evento "tarefa aberta"/"ticket criado". Não encontrei nenhum. O próprio documento V3 só descreve o gatilho em nível conceitual ("COMO: trigger por evento de abertura de tarefa"), sem apontar um sistema real — é consistente com o próprio documento se declarar "hipóteses iniciais, não definitivas" ([DP-001](../decisoes/DP-001-adocao-parcial-documento-v3.md)).

Por isso, este pacote cobre só a montagem do pacote dado um contexto de tarefa explícito, não o disparo automático. É uma fatia real e pedida pelo documento-fonte (seção 29: "entregar automaticamente pacote... sem busca manual" — automática aqui significa "sem o usuário montar manualmente as buscas", não "sem o usuário pedir"), mas menor que a visão completa do KMS JIT.

## 2. Escopo e não objetivos

**Escopo:** um serviço que recebe um contexto de tarefa estruturado (tipo de tarefa, descrição livre, entidades relevantes conhecidas), deriva um conjunto de buscas governadas a partir dele, chama o endpoint de GCC-P01 uma vez por busca (reaproveitando-o, nunca duplicando a recuperação governada), categoriza os resultados nos cinco grupos do documento-fonte (precedentes, contrato, decisão passada, risco, próximos passos) e devolve o pacote estruturado, com citações de cada item herdadas das respostas de GCC-P01.

**Não objetivos:** qualquer mecanismo de disparo automático por evento de abertura de tarefa (seção 13, dependência aberta, decisão do owner); as 4 fontes de informação nova (GCC-P03); HITL e persistência de volta (GCC-P04); formatação final por canal de entrega — e-mail, slide, checklist, "Passo 5" do documento-fonte, linha 669 (candidato a revisão futura); qualquer UI (GCC-P05).

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam, pela mesma razão de GCC-P01 (`AGENTS.md` deste repositório veta Event Fabric como dependência direta; pendência de reconciliação já registrada em `GenMCE/COMPOSICAO-CANONICA.md` §7.6, não resolvida aqui). Banco de dados: não se aplica — este pacote não tem estado próprio; cada chamada é independente.

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Recuperação governada de uma busca individual | GenAKLmm (via GCC-P01) | reaproveita o endpoint de GCC-P01 sem modificação; este pacote nunca chama `ContextBroker`/`build_mind_chat_endpoint` diretamente — herda o dono único já confirmado em GCC-P01 §3, evitando duplicar a mesma regra de negócio |
| Derivação de múltiplas buscas a partir de um contexto de tarefa | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| Categorização dos resultados nos cinco grupos do documento-fonte | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| Disparo automático por evento de abertura de tarefa | nenhum dono ainda | não existe no ecossistema Gen\* hoje (seção 13); não especificado, não inventado |

| Pronto para container | Atende | Justificativa |
|---|---|---|
| Stateless (estado em store externo) | sim | por desenho, cada chamada depende só do contexto de tarefa recebido na própria requisição; nenhum estado entre chamadas é previsto — não medido porque o código ainda não existe |
| Configuração por ambiente; segredos por referência | n/a | este pacote não terá segredo próprio; a composição do endpoint (GenCore/GenLLMGwy/GenAKLmm) continua sendo responsabilidade de GCC-P01, não deste pacote |
| Um processo por responsabilidade | sim | por desenho, uma responsabilidade (derivar buscas e categorizar respostas); não medido porque o código ainda não existe |
| Health e readiness, encerramento gracioso | não | não há rota de health/readiness prevista neste pacote; herdaria a mesma lacuna já registrada em GCC-P01 |
| Contrato versionado | não | nenhum campo de versão de contrato foi desenhado ainda para o payload de contexto de tarefa; gap a resolver na fase RED, não um "não se aplica" |
| Idempotência nas operações com efeito | n/a | este pacote só lê/consulta (monta pacote a partir de buscas); não há operação com efeito — persistência é GCC-P04 |
| Imagem mínima e versão pinada | não | não existe Dockerfile nem código para empacotar ainda |
| Sem dependência de host | sim | por desenho, este pacote só chama o endpoint de GCC-P01 (que já não tem dependência de host, confirmado); a verificar de novo quando o código existir |

## 4. Requisitos e aceite

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P02-R01 | Contexto de tarefa válido (`tipo` em enum fechado — proposta, contrato, reunião, suporte —, `descricao` não vazia, `entidades` opcional) gera pelo menos uma busca governada via GCC-P01 | válido → pacote com ≥1 item | a escrever na fase RED deste pacote (nenhum código existe ainda) | DP-001 |
| GCC-P02-R02 | Contexto de tarefa inválido (tipo fora do enum, descrição vazia) falha antes de qualquer busca | inválido → 422, nenhuma chamada a GCC-P01 | a escrever na fase RED deste pacote | DP-001 |
| GCC-P02-R03 | Cada busca derivada herda o mesmo contexto de autenticação/tenant da requisição original, sem elevar nem reduzir clearance | válido | a escrever na fase RED deste pacote | DP-001 |
| GCC-P02-R04 | Resultado de cada busca é categorizado em exatamente um dos cinco grupos (precedentes, contrato, decisão passada, risco, próximos passos) ou em "não categorizado" — nunca descartado em silêncio | desconhecido → grupo "não categorizado", nunca descartado | a escrever na fase RED deste pacote | DP-001 |
| GCC-P02-R05 | Falha de uma busca individual (GCC-P01 retorna 403/503) não derruba o pacote inteiro; o grupo correspondente vem marcado como indisponível, com os demais grupos entregues | indisponível (parcial) → 200 com grupo marcado, não 503 geral | a escrever na fase RED deste pacote | DP-001 |
| GCC-P02-R06 | Toda citação do pacote final é rastreável até a resposta original de GCC-P01 que a originou, sem nova síntese que perca a citação | válido | a escrever na fase RED deste pacote | DP-001 |

Nenhum requisito acima tem evidência GREEN ainda — este pacote está em especificação (estado draft), não em construção. "A escrever" significa: o teste e a implementação ainda não existem; este documento não antecipa resultado de teste que não foi rodado.

## 5. Estados e regras de falha

- ausente: contexto de tarefa sem o campo `descricao` (obrigatório) → 422, nenhuma busca disparada
- desconhecido: resultado de uma busca individual não se encaixa claramente em nenhum dos cinco grupos do documento-fonte → categorizado como "não categorizado", nunca descartado em silêncio (R04)
- inválido: `tipo` fora do enum fechado (proposta, contrato, reunião, suporte), ou `entidades` malformado (tipo errado, não lista) → 422, nenhuma busca disparada
- vazio: todas as buscas derivadas retornam zero resultado governado (não é erro, é ausência real de conhecimento) → pacote devolvido com todos os grupos vazios e marcados "sem conhecimento encontrado", nunca inflado com conteúdo não citável
- indisponível: uma ou mais buscas individuais falham (GCC-P01 responde 503) → pacote devolvido com os grupos disponíveis e os indisponíveis marcados explicitamente, nunca omitidos em silêncio
- negado: GCC-P01 nega por clearance em todas as buscas derivadas → pacote inteiro negado, mesmo código de erro repassado, sem inferir conteúdo do que foi negado
- zero: contexto de tarefa com `entidades: []` (lista vazia, não ausente) é válido — zero entidades conhecidas ainda gera a busca derivada do `tipo`/`descricao`, só sem filtro adicional por entidade

Concorrência: as N buscas derivadas de um único contexto de tarefa podem ser feitas em paralelo ou em série — decisão técnica a tomar na construção, sem efeito no contrato (seção 4); nenhuma delas pode compartilhar estado mutável entre si. Rollback: não se aplica — nenhum código existe para reverter.

## 6. Cenários RED → GREEN

Não aplicável neste estado (draft) — nenhum cenário tem evidência GREEN porque o pacote ainda não entrou em construção. Cenários previstos para quando este pacote avançar para a fase RED: contexto de tarefa completo com histórico real (cinco grupos preenchidos); uma das N buscas derivadas falhando (pacote parcial, não 503 geral); nenhuma entidade com histórico no GenAKLmm (pacote com grupos "sem conhecimento encontrado", nunca inventado). Serão detalhados com ID, dado e ação, e asserção no momento em que este pacote avançar de draft para a fase RED.

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Escopar este pacote só à montagem sob requisição explícita, sem o disparo automático por evento de abertura de tarefa | DP-002 | Investigação de 2026-11-21 (seção 1) não encontrou nenhum mecanismo de evento real no ecossistema Gen\*; especificar o disparo automático agora exigiria inventar um sistema inexistente, violando a regra de nunca apresentar arquitetura planejada como implementação comprovada |

## 8. Licenciamento, perfil e seat

Não se aplica: pela mesma razão de GCC-P01 — DP-003 decide que Gen-MindChat não tem modelo comercial próprio; perfil/seat é decidido antes da chamada chegar a este pacote.

## 9. Segurança, privacidade e tenancy

Threat model previsto, não medido (pacote ainda não construído): vazamento de clearance entre buscas derivadas — mitigação prevista é herdar o mesmo contexto de autenticação da requisição original para cada busca (R03), nunca elevar; inferência de conteúdo negado via agregação de múltiplas buscas parciais — a verificar na construção se o agrupamento em grupos pode, por si, revelar algo que uma busca individual negaria; registrado como risco a medir, não descartado aqui. Não medido: tudo — não há código.

## 10. UI/UX (obrigatório se Tipo = UI)

Não se aplica: Tipo = Serviço, sem UI prevista neste pacote — a UI real do GenCorpChat é GCC-P05, bloqueada por consulta a especialistas.

## 11. Rastreabilidade e evidência

Não aplicável neste estado (draft) — a matriz de rastreabilidade por lane (Spec/Código/RED/GREEN/Contrato/Integração/Deploy/Homologação) só é exigida a partir da fase RED; preenchê-la agora, sem código, seria inventar evidência. Os seis requisitos (GCC-P02-R01..R06) estão provados como especificação na seção 4; nenhum tem evidência de código, teste ou homologação ainda.

## 12. Rollback e critério de saída

Reversão: não se aplica — nenhum código existe para reverter. Definição de pronto para avançar este pacote de "draft" para a fase RED: homologação rasa desta spec com veredito HOMOLOGAR, e GCC-P01 já com veredito HOMOLOGAR (dependência bloqueante, cabeçalho).

## 13. Decisões abertas

- Mecanismo de disparo automático por evento de abertura de tarefa — não existe hoje em nenhum repositório Gen\* (GenWorkflow, GenCore). Decisão do owner: construir em GenWorkflow, expor como chamada explícita de um app externo (sem evento nenhum), ou esperar outro sistema. Enquanto não decidido, este pacote cobre só a chamada explícita (seções 1–2).
- Formato de entrega final por canal (e-mail, proposta, slide, checklist — "Passo 5" do documento-fonte) — fora de escopo deste pacote; candidato a revisão futura ou a GCC-P05 (UI/UX), a decidir.
- Risco de inferência por agregação entre grupos (seção 9) — não investigado; candidato a consulta ao especialista de segurança antes da construção.
- Pedido formal de homologação rasa desta spec — ainda não feito (esta spec acabou de ser escrita).
