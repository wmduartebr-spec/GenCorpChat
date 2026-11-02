# ADR-084 — Barramento: Redis Streams é *scheduler*, o outbox no Postgres é a *fonte*, RabbitMQ é o *transporte* — topologia final no MVP

**Status:** aceito
**Data:** 2026-09-09
**Decisor:** operador (William Duarte) — aceito em 2026-09-10
**Reconcilia:** [ADR-032](ADR-032-barramento-de-eventos-redis-streams-para-handoff-entre-workers-do-elo2.md) (Redis Streams) e [ADR-082](ADR-082-adocao-definitiva-de-ferramentas-externas-do-core-1.md) §2.1 (RabbitMQ + outbox)
**Confirma:** ADR-082 §2.1 integralmente — broker **e** momento
**Relacionada:** [ADR-081](ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md) §3.2, [ADR-002](ADR-002-reuse-first.md), v3 §6.5, v4 §6.2 (residência), v4 §18
**Pré-requisito de:** [ADR-083](ADR-083-mind-headless-saas-como-modulo-funcional-e-regras-vinculantes-prospectivas.md)
**Fecha:** v4 §18 (event bus) integralmente — broker, ordering, retention, DLQ e replicação regional

> **Nota de arquivo:** o slug preserva o nome da primeira redação. O título acima é a
> decisão vigente. Esta ADR foi revisada duas vezes em 09/09: reconciliação pura →
> escalonamento por gatilho → **topologia final no MVP**, por decisão do operador de não
> deixar componente para encaixar depois. Em **10/09** recebeu a §5.2.1, que reconcilia os
> dois eixos de particionamento da fila que a própria ADR declarava em lugares diferentes
> sem os compor.

---

## 1. Duas perguntas, não uma

**Primeira, de nomenclatura:** ADR-032 e ADR-082 §2.1 adotaram tecnologias diferentes para
coisas chamadas pelo mesmo nome, e a reconciliação nunca foi feita.

**Segunda, de mérito**, reaberta pelo operador diante do Headless SaaS (ADR-083): qual
barramento oferece melhor eficácia e escalabilidade.

Esta ADR responde as duas. A primeira é pré-condição da segunda: sem separar *scheduler* de
*barramento*, a escolha de tecnologia é feita sobre um requisito que mistura dois problemas.

### 1.1 A reconciliação que faltou

A ADR-032 (15/08) adotou **Redis Streams** e **rejeitou explicitamente** broker novo:

> *"Adotar broker de mensageria novo (Kafka, RabbitMQ, NATS): rejeitada — nenhuma evidência
> de que Redis Streams seja insuficiente; violaria o mesmo princípio de não adotar
> infraestrutura especializada antes da evidência exigir."*

E previu o que aconteceu:

> *"Este ADR decide o barramento **do ELO2 especificamente**; não fecha a decisão mais ampla
> do Core sobre event bus para outros domínios. Se a decisão do Core vier a adotar a mesma
> tecnologia (Redis Streams) por outro motivo, reconciliar como reuso, não como duplicação."*

A ADR-082 §2.1 então adotou `RabbitMQ + outbox` como *"barramento interno"* — **sem
mencionar a ADR-032 nem Redis Streams.** Esta ADR faz a reconciliação que faltou.

### 1.2 A janela

`grep` por `rabbitmq|amqp|outbox|event_bus` em `*.py`/`*.yml` de todo o
`Mind Cortex Ecosystem Code` (2026-09-09): **dois hits, ambos em texto** — um título em
`config/kms-backlog.yaml:188` e um docstring em `ops/audit_store_tenant_partition.py:7`.
Nada existe em código. Toda a execução é in-process (`elo/runner.py:48`), dirigida por
script de operador. Decidir a forma final agora custa zero.

---

## 2. A separação: problemas diferentes, não tecnologias rivais

A ADR-032 chamou Redis Streams de "barramento de eventos" quando o que ela descreve é uma
**fila de trabalho**. Corrigido o nome, o conflito aparente some.

| | **Scheduler de execução** | **Barramento de domínio** |
|---|---|---|
| Problema | distribuir passo de execução entre workers | propagar fato de negócio entre módulos |
| Payload | ponteiro (`{run_id, node_id, idempotency_key}`) | evento tipado com schema versionado |
| Durabilidade | efêmero; perda recuperável por `recovery.py` | durável; perda é incidente |
| Consistência com estado | nenhuma garantia transacional | **mesma transação** (outbox) |
| Latência importa | **sim** — `T1` de 3-10s paga o hop | não — fato de negócio tolera segundos |
| Volume | alto (por nó) | baixo (por fato) |

---

## 3. Por que o outbox é a fonte, e não uma alternativa ao broker

Esta seção registra a análise de mérito. Ela **não** conclui contra o broker; conclui que
os dois têm papéis distintos e que confundi-los é o erro a evitar.

### 3.1 O requisito

1. Evento e estado na **mesma transação** (ADR-083 §R5).
2. **Ordem por agregado** — `dispatched` → `confirmed` → `reconciled` não reordena.
3. **Replay** — o reconciliador relê.
4. **Dead-letter** com política explícita.
5. **Justiça entre tenants** (v4 §12.1).
6. **Escopo de tenant imposto**, não confiado (Princípio 1).
7. **Schema registry único**, compartilhado com o `input_schema_ref` do `LoopDefinition`
   (ADR-083 §R12).
8. **Residência:** a v4 §6.2 classifica evento como dado que fica na *home region*.

### 3.2 O que só o outbox faz, e o que só o broker faz

**Nenhum broker fornece a exigência 1**, porque a garantia é de transação no Postgres, não
de mensageria. A ADR-082 §2.1 já dizia isso ao escrever "RabbitMQ **+ outbox**". Nem as 6 e
7: RLS e registry compartilhado são propriedades de tabela, não de fila.

**O broker fornece o que uma tabela não dá bem:** fan-out para múltiplos consumidores sem
cursor por consumidor, backpressure e prefetch nativos, DLX, e — o que decide a longo prazo —
**desacoplamento de processo**: consumidor que não é o dono do Postgres não precisa de
credencial de banco para assinar um fato.

| Exigência | Fonte da garantia |
|---|---|
| 1. Transacional | **outbox** — broker não faz |
| 2. Ordem por agregado | **outbox** (sequência); o consumidor ordena por `seq`, nunca confia na fila |
| 3. Replay | **outbox** — a tabela é o log |
| 4. Dead-letter | **ambos** — estado no outbox, DLX no RabbitMQ (§5.3) |
| 5. Justiça entre tenants | **broker** (vhost/fila por tenant) + quota na origem |
| 6. Escopo de tenant | **outbox** (RLS) — broker não tem |
| 7. Schema registry | **outbox/Postgres** — broker não tem |
| 8. Residência | **ambos**, uma instância por região |

**A regra que decorre: o outbox é a fonte de verdade; o RabbitMQ é o transporte.** Um relay
lê do outbox e publica. Nenhum serviço publica direto no broker, e nenhum consumidor trata a
ordem de chegada da fila como autoritativa.

### 3.3 Dimensionamento

A ADR-034 dimensionou *"baixos milhares de execuções de nó concorrentes por região"*. Evento
de domínio é ordem de grandeza menor: uma `Operation` do Headless produz ~5 eventos, enquanto
o run que a origina executa dezenas de nós. A topologia desta ADR tem folga larga sobre isso,
e a §5.5 fixa os limiares que disparam repartição.

### 3.4 A decisão do operador sobre o momento

Uma redação intermediária desta ADR propôs subir o RabbitMQ só por gatilho medido, com o
argumento de que adicioná-lo depois é aditivo (o relay não muda nenhum escritor) e que isso
pouparia um serviço com estado no MVP.

**O operador decidiu o contrário, e o motivo é registrado como parte da decisão:** o MVP sobe
na topologia final. Componente que se sabe necessário e cuja introdução se adia vira trabalho
de encaixe — e trabalho de encaixe é onde a divergência entre documento e realidade nasce,
que é exatamente o padrão que a ADR-081 §1 documenta.

O custo é real e aceito: **+1 serviço com estado sempre ligado no MVP**, contra a pressão de
OPEX registrada na própria ADR-082 §2.1 (*"considerar SaaS free-tier no MVP para poupar 2
stateful numa máquina"*). A contrapartida é que a forma do MVP é a forma de produção.

---

## 4. Decisão

1. **Três planos nomeados, com fronteira declarada:**

   | Plano | Mecanismo | Sobe quando |
   |---|---|---|
   | **Fonte de verdade do evento** | outbox no Postgres, particionado | **Etapa 2b** |
   | **Transporte do evento** | RabbitMQ (ADR-082 §2.1), alimentado por relay a partir do outbox | **Etapa 2b**, junto |
   | **Scheduler de execução** | Redis Streams, instância separada (ADR-032) | quando existir worker de ELO2 que o consuma |

   O scheduler não é "deixado para depois": é componente cujo **consumidor ainda não existe**
   (o ELO2 não está construído). Subir fila sem worker não antecipa nada — só adiciona
   processo ocioso. A ADR-032 permanece a fonte sobre ele, inalterada.

2. **Todo evento de domínio nasce no outbox, na mesma transação que muda o estado. Sem
   exceção**, inclusive para o runtime de workflow. **Nenhum serviço publica direto no
   RabbitMQ** — só o relay publica.

3. **O consumidor ordena por `seq` do outbox, nunca pela ordem de chegada da fila.**
   Reentrega é esperada (at-least-once); idempotência por `event_id` é obrigatória no
   consumidor.

4. **O outbox é a única superfície de CDC sobre o nosso Postgres** — regra da ADR-082 §2.1.

5. **Redis Streams nunca carrega fato de negócio; RabbitMQ nunca agenda passo de execução.**

6. **`correlation_id` atravessa os três planos.**

---

## 5. O que estava em aberto, e fica fechado aqui

A v4 §18 listava *"Event bus | escolher broker, ordering, retention, DLQ e replicação
regional"*. Os cinco fecham nesta ADR.

### 5.1 Broker
**RabbitMQ**, confirmando a ADR-082 §2.1. NATS JetStream e Kafka rejeitados (§7).

### 5.2 Ordering
**Por agregado, via sequência no outbox.** No RabbitMQ, uma fila por tipo de evento com
chave de roteamento por `aggregate_id`; a fila dá afinidade, não garantia. A garantia é o
`seq`: o consumidor descarta evento com `seq` menor que o último aplicado para aquele
agregado. Isso torna reordenação e reentrega inofensivas sem exigir fila por agregado.

#### 5.2.1 O eixo de tenant — reconciliação com a §3.2

*Acrescentado em 2026-09-10, por decisão do operador, ao ser levantado pelo
`event-fabric-outbox-design.md`.*

A redação acima e a tabela da §3.2 (que atribui a justiça entre tenants a *"vhost/fila por
tenant"*) descrevem **eixos diferentes de particionamento da mesma fila**, e a ADR não os
reconciliava. Ler qualquer uma das duas isolada leva a uma topologia incompleta.

**Decisão: vhost por tenant, e uma fila por `event_type` dentro do vhost.** Os dois eixos
compõem — não são alternativas.

Por que nesta ordem, e não a inversa (fila por tenant dentro de um vhost por tipo):

* **O vhost é a fronteira de autorização do RabbitMQ**, não um agrupamento cosmético.
  Permissão, política e limite se aplicam a ele. Com o tenant no vhost, o isolamento entre
  tenants é propriedade do broker — o mesmo raciocínio que faz a RLS ser propriedade da
  tabela e não do chamador (Princípio 1, ADR-076). Com o tenant apenas na fila, o
  isolamento volta a ser convenção de nome, que é o defeito que a §4.6 da v4 já cataloga
  nos stores sem RLS.
* **A justiça entre tenants (v4 §12.1) é medida e imposta por vhost.** Um tenant que
  inunda o barramento afeta as filas do próprio vhost.
* **O eixo de `event_type` fica onde o ordering precisa dele** — dentro do escopo do
  tenant, que é onde o `aggregate_id` é único.

**O custo, dimensionado em vez de descoberto depois:** N tenants × M tipos de evento em
filas. É o motivo de o número de tipos ser mantido pequeno **por política** — tipo de
evento é vocabulário de domínio, não canal de conveniência; um tipo novo passa pelo
`event_schemas` (§5.6) e pelo Event & Execution Fabric (ADR-081 §3.2). Os limiares da §5.5
continuam sendo o gatilho de repartição, agora com o eixo de tenant já aplicado.

Provisionamento de vhost é parte do **Lifecycle de Tenant** (F7): provisionar tenant cria o
vhost; encerrar tenant o remove. Não há vhost criado sob demanda pelo relay — criar
infraestrutura de isolamento no caminho de escrita é como se cria vhost órfão sem política.

### 5.3 Dead-letter
**Duas camadas, uma política.**
- No outbox: colunas `attempts`, `next_attempt_at`, `state ∈ {pending, sent, dead}`, com
  backoff exponencial e teto de **7 tentativas**.
- No RabbitMQ: DLX por fila, espelhando o que já virou `dead` na origem.
- **Drenagem de dead-letter é ação humana com receipt**, nunca automática — reprocessar
  fato de negócio às cegas é como se produz efeito duplicado no sistema do cliente.
  Entra pelo mesmo `human_gate` do ELO (`elo/human.py`), com `action hash`.

### 5.4 Retention e arquivamento
**Particionamento por range em `created_at`, partição mensal.**
- Partição quente: **30 dias**. Evento em `sent` com todos os consumidores confirmados fica
  disponível para replay nesse período.
- Ao vencer, a partição é **arquivada pelo Storage Gateway** — que já está construído e é
  consumido por `backup_service.py` e pelo Syslog — e então **removida por `DROP
  PARTITION`**, nunca por `DELETE`. É o que impede a dívida de vacuum e bloat que a
  redação anterior desta ADR listava como custo em aberto.
- Retenção do arquivo segue o perfil de retenção do tenant (v4), não uma constante nova.
- Partição com evento em `dead` **não é arquivada** até a drenagem humana resolvê-lo.

### 5.5 Replicação regional
**Uma instância de outbox e uma de RabbitMQ por região; nenhuma replicação inter-região.**
A v4 §6.2 já classifica evento como dado que fica na *home region* — replicar contrariaria a
política de residência, não só o custo. Se a residência mudar, esta decisão reabre.

Limiares de repartição, para não descobrir o teto em produção: acima de **2.000 eventos/s
sustentados por região por 7 dias**, ou p95 de entrega acima de **2s** atribuível ao
mecanismo, particiona-se por tenant dentro da região (v4 §12.1), não se adota broker novo.

### 5.6 Schema registry
**Tabela `event_schemas` no Postgres do Core, e é a mesma fonte do `input_schema_ref` do
`LoopDefinition`** — cumprindo a ADR-083 §R12, que proíbe dois registries.
- JSON Schema, **imutável por versão**; mudança gera versão nova.
- Compatibilidade **backward obrigatória** dentro de um `event_type`; o compilador rejeita
  versão que remova campo requerido ou estreite tipo.
- Nenhuma ferramenta externa (Confluent Schema Registry, Apicurio) — ambas trazem
  infraestrutura própria, e a ADR-082 §2.2 já rejeitou adoções desse formato
  (Airbyte, Langfuse) pelo mesmo motivo.
- Governado pelo Event & Execution Fabric (ADR-081 §3.2).

---

## 6. Consequências

- A ADR-032 permanece **válida e não superada**, com escopo renomeado: decide o *scheduler
  do ELO2*. Esta ADR é a fonte sobre o significado da palavra "barramento" ali.
- A ADR-082 §2.1 é **confirmada integralmente** — broker e momento.
- A ADR-081 §3.2 (*"governa Redis e RabbitMQ"*) ganha fronteira declarada; some-se o outbox,
  que é o terceiro elemento e a fonte.
- **A premissa da ADR-082 §3 fica intacta.** O terceiro motivo para rejeitar service mesh —
  *"nenhum mesh vê AMQP como L7"* — depende de haver AMQP no caminho crítico. Com RabbitMQ
  no MVP, há. A redação anterior desta ADR abalava essa premissa; esta a preserva.
- O Event & Execution Fabric tem etapa própria — **Etapa 2b**, antes da Etapa 3, porque
  disciplina de escrita não se troca depois.
- **v4 §18 fecha.** Os cinco itens estão decididos na §5.
- Custo aceito e explícito: um serviço com estado a mais no MVP (§3.4), e um relay a
  construir e operar. Em troca, a forma do MVP é a de produção.

---

## 7. Alternativas rejeitadas

- **Subir só o outbox, com o broker por gatilho medido.** Era a redação anterior desta ADR.
  Rejeitada pelo operador em 2026-09-09: componente sabidamente necessário cuja introdução
  se adia vira trabalho de encaixe. Registrada porque o argumento técnico dela continua
  correto (o relay é aditivo) — o que mudou foi o critério de decisão, de custo marginal
  para finalidade topológica.
- **Publicar direto no RabbitMQ, sem outbox.** Rejeitada — perde a exigência 1, e
  "evento publicado mas estado não commitado" (e o inverso) vira classe permanente de
  defeito, exatamente a que a ADR-083 §R5 existe para impedir.
- **Unificar tudo em RabbitMQ, revertendo a ADR-032.** Rejeitada — a ADR-032 mediu o custo
  por hop em `T1`/`T2`, topologias que a ADR-028 manda entregar primeiro. Reverter exige
  refutar essa medição.
- **Unificar tudo em Redis Streams.** Rejeitada — não oferece escrita transacional junto com
  o estado no Postgres.
- **NATS JetStream.** Rejeitada — provavelmente mais leve de operar (binário Go único,
  Apache-2.0, replay nativo), mas a ADR-082 §2.1 já escolheu RabbitMQ, e trocar broker sem
  evidência de insuficiência é a decisão de infraestrutura por preferência que a disciplina
  do projeto proíbe.
- **Kafka.** Rejeitada — família JVM, operação pesada, throughput desnecessário por ordens
  de grandeza (§3.3).
- **Temporal como barramento.** Já rejeitada na ADR-082 §2.2: *"não é barramento: workflow é
  invocado, não assinado — sem tópico, sem fan-out, sem schema registry"*.
- **Confluent Schema Registry ou Apicurio.** Rejeitadas — trazem infraestrutura própria para
  resolver o que uma tabela resolve, e violariam a fonte única da ADR-083 §R12.
- **`DELETE` em vez de `DROP PARTITION` na retenção.** Rejeitada — produz bloat e dívida de
  vacuum numa tabela de escrita intensa; é o modo de falha previsível de outbox.

---

## 8. Guarda obrigatória

Pelo precedente da ADR-080 §6 e da ADR-081 §7. `ops/audit_event_bus_boundary.py`:

1. **Publicação direta proibida.** Nenhum módulo, exceto o relay, importa cliente AMQP e
   publica. Import + call-site, modo ratchet.
2. **Outbox e estado na mesma transação.** Toda escrita em `outbox` ocorre dentro da
   transação que altera a tabela de estado correspondente.
3. **RLS na tabela de outbox.** Verificação de `relforcerowsecurity`, como
   `audit_three_principles.py` já faz para as demais.
4. **Payload do scheduler é ponteiro.** Mensagem em Redis Streams cujo corpo exceda os
   campos da ADR-032 §2 falha.
5. **Consumidor não confia na ordem da fila.** Todo consumidor referencia `seq` do evento —
   verificação de call-site, ratchet.

A guarda **não** julga se um evento "é de domínio" — semântico, produziria falso positivo, e
guarda que grita sem motivo é desligada (ADR-081 §7.2).

---

## 9. Pendências

**Nenhuma.** Os cinco itens da v4 §18 fecham na §5; o momento de adoção fecha na §3.4.
