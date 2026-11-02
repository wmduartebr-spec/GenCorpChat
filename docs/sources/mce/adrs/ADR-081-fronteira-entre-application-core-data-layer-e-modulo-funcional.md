# ADR-081 — A fronteira entre Application Core, Data Layer e módulo funcional

**Status:** aceita
**Data:** 2026-09-08
**Decisor:** operador (William Duarte)
**Substitui parcialmente:** as listas de capacidades do Core espalhadas por
`mind-core-three-principles-conformance.md`, `mind-core-completion-plan.md`,
`mind-cortex-core-v3-design.md` §6 e `mind-cortex-core-v4-product-architecture.md` §4.1
**Relacionada:** ADR-076 (3 princípios), ADR-080 (RBAC como fonte única), ADR-068
(degradação graciosa)
**Prevalece sobre:** ADR-020 e ADR-021 no ponto específico da §5.1 — o motor de
aprendizado não é capacidade do Application Core

---

## 1. Por que esta ADR existe

Ela nasce de um erro concreto, cometido duas vezes em 24 horas, e o registro do
erro é parte da decisão — porque o mecanismo que o produziu continua ativo se
nada mudar.

### 1.1 O erro, com data e hora

Em 2026-09-07, montei o quadro de conformidade em `b81458c` (00:11) listando
**"Mind Tooling Fabric (capacidades ELO Stack B)"** e **"AI KMS"** como
capacidades do Application Core.

Vinte e cinco minutos depois, em `cff329c` (00:36), o operador corrigiu o
primeiro ponto, e registrei a correção em `mind-core-completion-plan.md`:

> *"Correção de escopo (operador): o Tooling Fabric **não serve só ao ELO**."*

**Não voltei ao quadro que eu tinha escrito 25 minutos antes.** A correção ficou
num arquivo e a afirmação errada em outro. Em 2026-09-08 li o arquivo errado e
repeti ao operador exatamente a informação que ele já havia desmentido.

O AI KMS nunca foi corrigido, e por isso durou mais: eu o tratei como capacidade
do Core até o operador apontar que ele pertence ao módulo **AI Corporate
Memory**, ainda não desenvolvido.

### 1.2 Por que nenhuma das duas foi pega

Nos dois casos **a documentação canônica já dizia o certo**, e eu não cruzei:

| O que eu afirmei | O que já estava escrito |
|---|---|
| Tooling Fabric = capacidades do ELO | v3 §6.3: *"o sistema operacional lógico para ferramentas de agentes, chats e workflows"*, com Office e PDF citados nominalmente. O ELO é **um consumidor**, o primeiro a existir. |
| AI KMS = capacidade do Core | v4 §659 o classifica como **módulo de domínio** que consome as fabrics; v3 §302 o lista com suas dependências no Core. |

O erro é do mesmo tipo nos dois: **confundir quem usa com o que é**. E ele se
propaga porque a lista de capacidades do Core está repetida em pelo menos
quatro documentos, sem nenhum deles ser declarado a fonte.

### 1.3 A causa raiz, e o que esta ADR muda

A causa não é desatenção; é **ausência de fonte única**. Vinte documentos
mencionam o AI KMS e oito mencionam o Tooling Fabric. Corrigir prosa em vinte
arquivos produziria a próxima divergência em vez de evitá-la — foi literalmente
o que aconteceu entre `b81458c` e `cff329c`.

Esta ADR é a fonte. A §7 exige a guarda que a torna verificável, pelo mesmo
precedente da ADR-080 §6: *sem guarda, a ADR é norma escrita, não verificável.*

---

## 2. A decisão: três camadas, e dois testes que decidem

O MCE tem três lugares onde uma capacidade pode morar. Não há quarto lugar, e
não há capacidade em dois lugares ao mesmo tempo.

| Camada | O que faz | Regra |
|---|---|---|
| **Application Core** | governa: decide, autoriza, audita, roteia | **não gera valor sozinho**; sempre precisa de um módulo funcional |
| **MCE Data Layer** | executa e guarda: bancos, filas, runtimes | **nunca é autoridade de policy**; é parte do Core, não camada externa |
| **Módulo funcional** | entrega resultado de negócio ao cliente | consome o Core; **o Core nunca depende dele** |

### 2.1 Teste do valor — separa Core de módulo funcional

> Entregue sozinha a um cliente, esta capacidade produz resultado de negócio?

- **Sim** → módulo funcional. O AI KMS entregue sozinho já responde perguntas
  sobre documentos; o ELO entregue sozinho já produz software.
- **Não** → candidata a Core. O PDP sozinho não faz nada; o Ledger sozinho não
  faz nada. Eles só valem quando um módulo os usa.

Este é o teste que o operador enunciou: *"o core em si não gera qualquer valor
sozinho, sempre precisará de um módulo funcional"*.

### 2.2 Teste da dependência — confirma o do valor, e é objetivo

> A seta pode apontar do Core para esta capacidade?

O Core **nunca** importa módulo funcional. Se importar, ou a capacidade é do
Core, ou a dependência está invertida — e dependência invertida é o começo da
circularidade que o plano de conclusão proíbe.

Este teste é mecânico e foi o que classificou o ELO sem precisar de opinião:
nenhum módulo do Core importa `mind_cortex.elo`; a única ocorrência fora do
pacote é o README dele se auto-referenciando.

**Corolário que vale registrar:** ser módulo funcional significa que ele
*deveria* depender do Core (identidade, PDP, Tooling Fabric). O ELO hoje quase
não depende de nada do Core (§5.2, medido por AST). Isso não é virtude, é a
mesma lacuna dos "zero consumidores do Core Identity", e é dívida do ELO.

### 2.3 Teste da governança — separa Core de Data Layer

> Esta capacidade **decide** alguma coisa, ou apenas **executa**?

- **Decide, autoriza, audita, roteia** → Core.
- **Guarda, processa, responde** → Data Layer.

É por isso que o Postgres, o Ollama e o RabbitMQ estão no Data Layer apesar de
transversais: **transversalidade não é critério de Core**. O Postgres é
transversal e não governa nada.

E é por isso que o **Storage Gateway subiu** do Data Layer para o Core: ele
controla acesso, versão, integridade, autenticação e rota de todas as apps do
MCE para storage externo. Ele governa; quem executa são os storages.

---

## 3. A lista canônica — Application Core

Dezoito capacidades, em quatro grupos. **Esta é a lista.** Qualquer documento
que enumere capacidades do Core deve referenciar esta ADR em vez de manter uma
cópia (ver §7).

### 3.1 Identidade, acesso e política

| Capacidade | Estado |
|---|---|
| **Core Identity & Tenancy** — entities, user, roles, grants, multitenancy com RLS, envelope atestado EdDSA/JWKS | schema real, RLS provada, backend de produção entregue; módulos de OAuth/revogação/delegação ainda em memória |
| **Política & Autorização (PDP)** — fonte única de permissão, `role_scopes` configurável por tenant (ADR-080) | entregue 2026-09-08 |
| **Segurança & Compliance** — classificação, perfis de compliance, base para implantação de módulo | parcial |
| **Secret Broker** — credencial por referência, nunca exposta a prompt ou agente (ADR-025) | real; OpenBao pendente (SB-002) |

### 3.2 Governança de execução

| Capacidade | Estado |
|---|---|
| **Mind Tooling Fabric** — Office, PDF, vídeo, áudio, relatórios, Outlook, Teams, Slack; manifesto, classificação de efeito, sandbox, receipt | especificado (v3 §6.3); **não** é "capacidades do ELO" |
| **External Integration Fabric** — MCP servers, REST, SOAP, GraphQL, DB direto, webhooks, ETL/CDC, SFTP, RPA, legado | especificado (v3 §6.4), não construído |
| **Event & Execution Fabric** — barramento, filas, scheduler, idempotência, replay, dead-letter; **governa Redis e RabbitMQ** | especificado (v3 §6.5), não construído |
| **Mind LLM Gateway** — catálogo de modelos, rota, fallback, LLMs locais ou externas | real (`llm-proxy`) |

### 3.3 Contexto, continuidade e saída

| Capacidade | Estado |
|---|---|
| **Context Broker** — contexto governado por escopo, separa instrução de conteúdo | real |
| **Continuity Worker** — checkpoint, retomada, entrega, continuidade de trabalho | real |
| **API Gateway & SDK** — barramento de APIs, contrato de acoplamento e conformance de módulo | especificado (v3 §6.8, v4 §13), não construído |
| **Storage Gateway + Egress & DLP** — acesso, versão, integridade, autenticação e rota para storage externo | real; Egress/DLP não construído |

### 3.4 Operação e negócio

| Capacidade | Estado |
|---|---|
| **Delivery Ledger** — receipts, auditoria, proveniência | real (`ledger.sqlite`) |
| **Observabilidade & Assurance** — Syslog, health model, SLO, canários, backup e DR | Syslog real; o resto especificado (v3 §6.7) |
| **MCE Licensing System** — entitlement por plano | especificado (v4 §15) |
| **Controle de Billing** — medição e cobrança | não construído |
| **FinOps** — orçamento, quota e custo por tenant | parcial |
| **Lifecycle de Tenant** — provisionar, suspender, exportar, encerrar | especificado (v4 §7), não construído |

### 3.5 Regras que decorrem da lista

**O Delivery Ledger é separado do Billing.** Auditoria não pode ser subproduto
de cobrança: um plano que não cobra ainda precisa de receipt. O v4 §15 já fixa
que *"não existe plano que desabilite tenancy, policy, audit ou recibos
terminais"*.

**O Egress & DLP é caixa única, dentro do Storage Gateway.** Três
implementações de controle de saída — uma por gateway — é o oposto de saída
controlada.

**As regras do LLM Gateway são configuráveis apenas nele.** O lado cliente tem o
endpoint hard-coded e não configura política. Cliente que configura roteamento
é um segundo ponto de decisão, pelo mesmo motivo que a ADR-080 proíbe para
permissão.

---

## 4. A lista canônica — MCE Data Layer

Parte do Core, nunca autoridade de policy.

| Substrato | Papel |
|---|---|
| **Postgres** | Core Identity, policy, receipts, dados transversais |
| **MinIO** | objetos internos ao MCE |
| **Vector DB (Qdrant)** | embeddings |
| **Neo4j** | grafo |
| **Redis** | cache e estado efêmero — governado pelo Event & Execution Fabric |
| **RabbitMQ** | filas e eventos — governado pelo Event & Execution Fabric |
| **Ollama (SaaS)** | inferência local do lado SaaS — destino de rota do LLM Gateway |

### 4.1 A fronteira de saída

**Tudo que deixa o MCE atravessa o Storage Gateway (dados) ou o LLM Gateway
(modelos).** Vale inclusive para o Data Plane on-prem.

O que é **interno** ao MCE é relacionamento direto, pelas regras de negócio de
cada app e módulo — não passa por gateway. Uma app que lê o próprio MinIO não
atravessa o Storage Gateway; uma app que escreve no OneDrive do cliente,
atravessa.

Storages de terceiros e LLMs externas **não são Data Layer**: são destino, fora
do MCE.

---

## 5. O que NÃO é Core

| Capacidade | Onde vai | Por quê |
|---|---|---|
| **AI KMS** — AKL, Obsidian, Flywheel KMS | módulo **AI Corporate Memory** | entregue sozinho já responde perguntas sobre documentos: passa no teste do valor |
| **Flywheel** — motor de aprendizado | depois do AI Corporate Memory | **depende** do módulo de memória; o Core nunca depende de módulo funcional (§5.1) |
| ~~**ELO / ELO2**~~ | ~~módulo funcional~~ | **SUPERADO em 2026-09-11 — ver §5.2** |
| **Mind Workflow** (runtime; `ELO2` em código) | **Application Core** | runtime durável a serviço dos módulos; sem valor próprio entregável desde que a Software Factory saiu do MCE |
| **MiroFish** | app do módulo **Digital Organizations** | módulo ainda não iniciado |
| **Workforce Studio, Chat, Cowork, BI** | módulos funcionais | idem |

### 5.2 O Mind Workflow é Core — correção de 2026-09-11

**Decisão do operador**, registrada no diagrama de arquitetura de referência
(`mce-arquitetura-tres-planos-design.md`), onde o Mind Workflow aparece na faixa
do **CORE 1**, na mesma fileira das demais portas de efeito.

**A premissa do teste de valor deixou de existir.** A classificação original dizia
*"entregue sozinho já produz software"* — e isso era o valor da **Software
Factory**, que em 2026-09-11 saiu do MCE e virou produto próprio. O que permanece é
runtime durável com ledger, a serviço dos módulos do MCE, sem entrega própria. Isso
é capacidade do Core pelo teste da §2.2.

**Sobre a segunda metade do teste** — *"nenhum módulo do Core importa
`mind_cortex.elo`"* — ela mede o **código de hoje**, não a arquitetura-alvo. O
operador já corrigiu esta ADR nesse ponto em outra ocasião: *"estamos falando de
produto que será desenvolvido e não do que existe hoje"*. Medição de estado atual
descreve dívida; não classifica alvo.

**Consequências vinculantes:**

- a oitava porta de efeito da [ADR-087](ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md) §2.2
  — o `invoke` de nó — **está no CORE 1**, e "Core fechado" a inclui;
- o Coordinator (CORE 2) despacha para o Mind Workflow **dentro do Core**, não
  atravessando fronteira de módulo;
- o nome em diagrama e material de cliente é **Mind Workflow**; `ELO2` fica em
  código e commit ([ADR-089](ADR-089-vocabulario-do-elo-nome-proprio-loop-engineering-como-disciplina-mind-workflow-como-produto.md));
- a `033` e a `034`, que protegeram as 12 tabelas `engineering_*`, deixam de ser
  exceção a esta ADR e passam a ser consequência direta dela.

**Registro honesto:** em 2026-09-11 eu tratei o diagrama como erro por contradizer
a tabela acima, e escrevi uma "correção de fronteira" no documento de arquitetura
dizendo que o Mind Workflow deveria sair do Core. Era o inverso — a tabela é que
estava desatualizada, porque sua premissa tinha sido removida no mesmo dia. A
correção equivocada foi revertida.

### 5.1 O Flywheel não é Core

**Decisão do operador (2026-09-08):** *"o Flywheel é o motor de aprendizado,
depende do módulo de memória que faremos somente depois de concluir o Core."*

Isso resolve pelo teste da §2.2, e resolve **contra** a recomendação que eu
havia dado. Eu propus separar um "Flywheel Fabric" que ficaria no Core, com o
argumento de que ele governa promoção de conhecimento em vez de guardá-lo. O
argumento é irrelevante diante do fato: **o Flywheel depende do AI Corporate
Memory**, e o Core nunca depende de módulo funcional. Uma capacidade que precisa
de um módulo para existir está abaixo dele, não acima.

Ordem que decorre: **Core → AI Corporate Memory → Flywheel.**

#### Tensão com ADRs anteriores, declarada e não escondida

A ADR-020 introduziu o "Flywheel Fabric" e a ADR-021 declarou a Intelligence
Fabric *"fully transversal core"*. Esta ADR **prevalece sobre as duas neste
ponto específico**: o motor de aprendizado não é capacidade do Application Core.

O que sobrevive daquelas ADRs é a regra de governança que elas fixaram — o
Flywheel *"produz candidatos, nunca enforcement direto"*, e a promoção passa
por aprovação. Essa regra continua valendo; ela só não faz do Flywheel um
componente do Core, do mesmo modo que ter regra de efeito não faz uma
ferramenta ser o Tooling Fabric.

**Dívida registrada, medida por AST: duas.**

| Módulo do Core | Importa |
|---|---|
| `context_broker.py` | `obsidian_rag` |
| `runtime.py` | `continuity_akl`, `continuity_obsidian` |

Pelo teste da §2.2 isso é dependência invertida — o Core apoiado em módulo
funcional — e precisa ser desfeita quando o AI Corporate Memory for construído.
Nenhum módulo do Core importa o ELO.

**Nota de método, porque o número mudou durante a redação desta ADR.** A
primeira versão dizia **doze**, contado por `grep` de texto. Estava errado: o
grep casava `elo` dentro de `env`**`elo`**`pe`, e contava menção em comentário
como dependência. A contagem por AST — imports reais — dá **duas**.

Isto repete a lição de `audit_sql_tables_exist.py`, cuja primeira versão
reportou quarenta tabelas inexistentes porque lia prosa de docstring como SQL:
**estimativa por texto não serve para afirmar dependência**, e uma ADR que
dependa dela nasce com número inventado. A guarda da §7 usa AST pelo mesmo
motivo.

**Pendência declarada:** a classificação arquivo-a-arquivo do que, dentro de
`src/mind_cortex/`, pertence ao AI Corporate Memory ainda não foi feita.
Módulos como `lexical.py`, `index_sync.py`, `qdrant_backend.py`, `enrichment.py`
e `distillation.py` são candidatos plausíveis e não foram decididos. A lista da
guarda cresce conforme forem classificados, e o número de dependências
invertidas pode subir junto — o valor **2** vale para a lista conhecida hoje,
não é a medida final.

### 5.2 O ELO sai do MCE — medição da separação

**Decisão do operador (2026-09-08):** *"separe o ELO1 para um projeto apartado
do MCE... vou excluir esta funcionalidade do MCE, que tem outro propósito e não
o de construir software neste momento."*

Medido por AST, não por estimativa:

| Direção | Resultado |
|---|---|
| ELO → Core | **nenhum import.** Zero. |
| Core → ELO | **nenhum import.** |

O ELO é independente do Core em código. Uma medição anterior por texto sugeriu
que ele importava `llm_proxy_token`; por AST não importa — era menção, não
import.

**O que de fato o segura no repositório**, e é o custo real da separação:

| Amarra | Volume |
|---|---|
| `src/mind_cortex/elo/` | 58 módulos |
| Suítes `tests/test_elo_*` | 89 arquivos |
| Scripts em `ops/` | 9 |
| `ui/elo1_cards.py` | 1 |
| LaunchAgents | 3 (`elo1-mission-control`, `mind-elo-core-identity-reconcile`, e um terceiro) |

**Uma amarra de dado, e ela é a única que não é mecânica:**
`continuity_source_snapshot`, em `src/mind_cortex/ledger.py` — o Delivery Ledger
do **Core** lê `engineering_receipts`, que é tabela do **ELO**:

```sql
FROM engineering_receipts WHERE receipt_id=?
```

Isso é dependência invertida de dados, invisível para a guarda da §7, que só vê
imports. O Core não pode ler tabela de módulo funcional. Precisa ser desfeito
antes ou durante a separação — senão o Core quebra quando o ELO sair, e quebra
em runtime, não em import.

> **Correção de 2026-09-10, medida antes de agir.** Esta seção dizia que "essa
> linha é um resquício" e a referenciava por número de linha (`ledger.py:240`).
> As duas coisas estavam erradas, e a segunda envelheceu sozinha — a leitura hoje
> está na linha 310, e vai mudar de novo. Referência por NOME DE FUNÇÃO, que
> sobrevive a edição.
>
> Sobre "resquício": medido no PostgreSQL de produção, **1.094 citações de
> continuidade resolvem SOMENTE por essa tabela** — o `receipt_id` existe em
> `engineering_receipts` e não em `receipts`. Apagar a leitura hoje não elimina a
> dependência; apaga a proveniência desses 1.094 registros, em silêncio, porque a
> função devolve `None` tanto para "não achei" quanto para "não existe fonte".
>
> **A decisão desta ADR continua valendo** — o Core não pode depender de tabela
> de módulo funcional. O que muda é o pré-requisito: a remoção exige antes dar
> outra fonte àquelas citações, e isso é trabalho com decisão de escopo, não uma
> linha a deletar.
>
> Feito em 2026-09-10 como mitigação: a guarda `try/except` da função capturava
> só `sqlite3.OperationalError` e deixou de proteger na promoção para PostgreSQL
> (`psycopg.errors.UndefinedTable` não é subclasse dela — verificado). Corrigida
> para os dois backends, com teste. O Core agora DEGRADA quando a tabela não
> existe, em vez de estourar — a propriedade que esta seção exige, obtida sem
> destruir dado.

O ELO tem ledger próprio (`elo/ledger.py`, 49 KB), então a separação dos dados
já está feita.

### 5.3 O AI Corporate Memory

Módulo funcional a ser desenvolvido **na sequência do MCE Core**. Integra dados
de sessões de agentes, dados do AKL, integrações com bancos de sistemas legados
de terceiros, e um data lake.

Nenhum documento do repositório o descrevia antes desta ADR.

---

## 6. Data plane ready, não data plane dependable

O **Local Data Plane On-Premises** é oferta comercial opcional (v4 §15),
**mono-tenant**, para clientes que exigem guarda física do dado no próprio
ambiente. Não será construído agora.

Duas obrigações decorrem, e elas se equilibram:

1. **Ready.** O Core não pode fechar portas de mão única que inviabilizem o data
   plane depois. As três caras já estão fechadas do lado certo — assinatura
   assimétrica EdDSA/JWKS (o plano do cliente verifica sem poder forjar), RLS no
   banco em vez de filtro na aplicação, e permissão como dado em `role_scopes`
   em vez de constante de código.

2. **Não dependable.** *"A solução SaaS deve funcionar sem data plane quando o
   tenant não comprar este serviço."* Nenhum caminho de código do Core pode
   **exigir** que exista um data plane. Isso é verificável: o Core opera com
   zero data planes registrados.

A única lacuna de "ready" que resta é o envelope: ele carrega 4 dos 13 campos do
contrato do v4 §5.2, e faltam justamente `classification_ceiling` e
`home_region`, que a ADR-069 define como o par que decide placement e egress.
Sem eles não há como decidir o que pode sair. Isso já é não-conformidade hoje,
independentemente de data plane.

---

## 7. Guarda obrigatória

Pelo precedente da ADR-080 §6, esta ADR exige `ops/audit_core_boundary.py`,
com duas verificações de naturezas diferentes:

**7.1 Código — a verificação forte.** Nenhum módulo do Core importa módulo
funcional. É mecânica, objetiva e é o que impede regressão real. Modo ratchet:
as duas dependências invertidas da §5.1 entram como dívida registrada; uma
terceira falha.

**7.2 Documentação — contra a lista paralela.** Um documento que enumere
capacidades do Core sem referenciar esta ADR é uma lista paralela, e lista
paralela é como a §1.1 aconteceu. A guarda detecta enumeração e exige a
referência.

Ela **não** tenta interpretar prosa nem julgar se uma frase está certa: isso
seria frágil e produziria falso positivo, e guarda que grita sem motivo é
desligada — foi o que quase aconteceu com `audit_sql_tables_exist.py`, que na
primeira versão reportou quarenta tabelas inexistentes tiradas de docstrings.

---

## 8. Consequências

**Positivas.** Existe um lugar para responder "isto é Core?", e dois testes
mecânicos que respondem sem depender de memória. A classificação do ELO saiu de
uma consulta de dependência, não de julgamento.

**Custo aceito.** Vinte documentos contêm referências ao AI KMS e oito ao
Tooling Fabric. Eles **não** serão todos reescritos: os de topo passam a
referenciar esta ADR, e a guarda impede lista nova. Reescrever prosa em vinte
arquivos sem fonte única produziria a próxima divergência em vez de evitá-la.

**Dívida assumida.** As duas dependências invertidas da §5.1 continuam
existindo. Elas ficam registradas e travadas por ratchet, e são desfeitas quando
o AI Corporate Memory for construído.

---

## Nota de depreciação — ADR-094 (13/09/2026)

Toda menção a **SQLite** neste documento está **deprecada** pela
[ADR-094](ADR-094-postgres-e-o-backend-de-estado-do-mce-sqlite-fica-deprecado.md): **PostgreSQL é o backend de estado do MCE, e a partir de
13/09 não se usa mais SQLite.**

O texto acima fica **intacto de propósito** — para não falsificar o que foi
decidido ou medido à época. O que vale hoje: uso novo em SQLite é proibido, dado de
tenant nunca reside nele, e o que existe é legado com destino de migração.
