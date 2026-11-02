# Design.Doc: a arquitetura do MCE em três planos

**Status:** arquitetura de referência — aceita em 2026-09-11
**Substitui:** `mind-core3-despacho-governado-design.md` (ver §9)
**Decisões de base:** [ADR-087](adrs/ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md) · [ADR-088](adrs/ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md) · [ADR-080](adrs/ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md) · [ADR-081](adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md) · [ADR-084](adrs/ADR-084-reconciliacao-do-barramento-redis-streams-e-scheduler-rabbitmq-outbox-e-o-barramento.md) · [ADR-053](adrs/ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md) · [ADR-033](adrs/ADR-033-on-premises-data-plane-documentos-e-memoria-confidencial-do-workforce.md)
**Dimensionamento:** `mce-volumetria-alvo-e-orcamentos-design.md`

---

## 1. A tese

O diagrama anterior usava **um único tipo de seta** para três relações que não
têm nada em comum. Sendo a mesma seta, o leitor conclui que são o mesmo caminho —
e foi daí que nasceu a leitura de que tudo precisa atravessar o gerador de
contexto.

| Plano | Natureza | Direção | Quando |
|---|---|---|---|
| **Despacho** | síncrono, quem chama espera | Coordinator → executor | o único onde "atravessar" faz sentido |
| **Decisão** | síncrono e obrigatório | porta → PDP (uma vez por ação) | sempre |
| **Evento** | assíncrono, o fato já aconteceu | outbox → relay → fila → quem aprende | depois |

Separar os três resolve, de uma vez, o gargalo do Context Broker, a ambiguidade
do Citadel e a posição do barramento — **sem acrescentar componente nenhum**.

---

## 2. As camadas

### 2.1 Meios de entrega — Web, Desktop, Mobile

Os três entregam **as mesmas superfícies**. Não existe "a versão mobile do Chat"
como produto separado.

O canal muda o que é confortável — aprovar pendência no celular, manipular
arquivo local no desktop — e **nunca** o que é permitido: mesmo principal, mesma
decisão, mesmo teto (ADR-087 §R7). Endpoint "simplificado" para um canal é a
borda por onde a governança vaza.

### 2.2 Interface do Usuário

Chat Corporativo · Assistente Pessoal · Portal de Operações · Console de
Administração.

**Regra de ligação, e ela não é cosmética (ADR-087 §R6):**

- **qualquer superfície consome qualquer módulo** — não há par fixo; a
  especificação do Headless é explícita ao dizer que as operações são
  *"consumíveis por agente, chat, workflow ou API"*;
- **a UI nunca fala com o Coordinator** — quem declara a operação, com teto de
  efeito, necessidade de contexto e exigência de aprovação humana, é o **módulo**;
- **o Console de Administração desce direto ao CORE 1** — administrar tenant,
  papel e política não é trabalho de inteligência, e passar pelo CORE 2 só criaria
  um caminho a mais para a mesma escrita governada.

> **Nota de nome.** "Portal Headless" foi corrigido para **Portal de Operações**:
> *headless* descreve o sistema legado que perdeu a tela, não o portal — portal é
> cabeça. O módulo **Headless SaaS** continua sendo o módulo; o portal é uma das
> superfícies sobre ele, e não a principal (substituir a UI nativa integralmente
> é não-objetivo declarado da especificação do módulo).

### 2.3 Capacidades / Módulos Funcionais

Corporate Workforce · Headless SaaS · Advanced BI · Advanced AI Capabilities.

O módulo é a fronteira contratual: é ele que declara a operação. Superfície
acima, plano de inteligência abaixo.

### 2.4 CORE 2 — Managed Intelligence & Learning

**Process Coordinator.** Despacha. Sem estado entre chamadas, sem runtime, sem
ledger. Quando o trabalho é durável, aciona o Mind Workflow e sai do caminho.

> O nome era "General and Scalable Process **Orchestrator**". O substantivo fez um
> leitor experiente concluir que havia runtime ali, e originou uma proposta de
> segundo orquestrador. **Coordinator** descreve coordenação; a troca não é
> cosmética.

**A fileira de pares** — e o ponto é que são **pares**, não pai e filhos:

| Caixa | Papel |
|---|---|
| **Context Broker** | único montador de `ContextPack`; é um **PEP** especializado em memória |
| **Managed Memory** | sessões, AKL, legado, data lake. **Não orquestra** |
| **Neural Engines** | inferência — sempre pelo LLM Gateway, nunca direto ao provedor |
| **Symbolic Engines** | regras determinísticas que alimentam o predicado do PDP |
| **Decision Engines** | composição das saídas neuro-simbólicas |

O Context Broker era pai de todos. Como pai, era salto obrigatório: quem só
invocava uma ferramenta de uma etapa pagava montagem de contexto. Agora é irmão,
chamado por quem declarou precisar dele.

**O plano frio** — fora do caminho da requisição:

- **Citadel** — autoridade de promoção. Decide **regra**, nunca **ação** (ADR-088).
- **Flywheel Engine** — aprende **pelo barramento**, não pelo caminho quente.

### 2.5 CORE 1 — Applications

**O Ponto de Decisão (PDP)** é o âncora da camada: papéis e escopos,
classificação, teto de efeito e regras simbólicas, devolvendo decisão **assinada**
de quatro valores, com `deny` por default e `indeterminate → deny`.

**As portas de efeito (PEP)** — lista fechada na ADR-087 §2.2: Context Broker,
LLM Gateway, MCP Gateway, Tooling Fabric, Integration Factory, Egress & DLP,
Storage Gateway e o `invoke` de nó do Mind Workflow.

**Mind Workflow** é o **único runtime durável**, com ledger. Não existe segundo
runtime de workflow no MCE.

> ### Fronteira confirmada — 2026-09-11
>
> **O Mind Workflow é Core.** A ADR-081 classificava `ELO / ELO2` como módulo
> funcional pelo teste *"entregue sozinho já produz software"* — e esse era o valor
> da **Software Factory**, que saiu do MCE no mesmo dia. O que permanece é runtime
> durável com ledger, a serviço dos módulos, sem entrega própria.
>
> A [ADR-081 §5.2](adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md)
> registra a correção.
>
> **Consequências:**
>
> - a oitava porta de efeito da ADR-087 §2.2 — o `invoke` de nó — **está no
>   CORE 1**, e "Core fechado" a inclui;
> - o Coordinator (CORE 2) despacha para o Mind Workflow **dentro do Core**;
> - a `033` e a `034`, que protegeram as 12 tabelas `engineering_*`, deixam de ser
>   exceção e viram consequência direta da fronteira.
>
> **Registro honesto:** houve aqui, por algumas horas, uma "correção de fronteira"
> que dizia o contrário — eu tratei o diagrama como erro por contradizer a tabela
> da ADR-081, quando era a tabela que estava desatualizada. Revertida.

**Serviços de plataforma:** Identity & Tenancy, Secret Broker, Ledger & Recibos,
FinOps/Billing/Licenças, Observabilidade/Resiliência.

> ### Armazenamento — decisões de 2026-09-11
>
> **O MCE indexa e referencia; não copia.** O conteúdo fica onde já vive, no
> armazenamento adequado ao formato. O que é do MCE é a **camada de recuperação**.
>
> | Domínio | Onde vive o conteúdo | O que o MCE guarda |
> |---|---|---|
> | Sessões IA e atividades | Postgres | é o próprio dono |
> | Áudio, vídeo, imagem | objeto (MinIO/S3), **bucket por tenant** | ponteiro + transcrição/legenda derivadas |
> | Documentos AKL | objeto: original **e texto extraído em trechos** | ponteiro, classificação |
> | Legado | no sistema do cliente — API, webhook, MCP, vetorização do banco | entrada de índice + ponteiro |
> | Data Lake | no lake — MCP ou vetorização direta | entrada de índice + ponteiro |
> | Harness | Postgres (metadado, recibo) + índice vetorial | é do MCE |
>
> **Separação por tenant é física, não lógica:** bucket/namespace próprio, com
> credencial própria vinda do Secret Broker. Separação lógica depende do código
> estar certo; esta não.
>
> **O texto extraído não entra no Postgres.** Ele vai para o mesmo objeto do
> original. O Postgres já é o ponto de convergência de quatro cargas quentes, e
> volume documental ali custa duas vezes — armazenamento **e** contenção. A busca
> por termo exato é **híbrida no índice vetorial** (esparso ao lado do denso), não
> `tsvector`.
>
> **O índice vetorial guarda trecho curto para rerank, nunca o documento inteiro** —
> é a peça do caminho de latência e precisa ficar leve.
>
> **On-prem:** mesmo contrato, outro posicionamento. Quando o cliente compra o Data
> Plane, o dado do MCE também fica enclausurado no ambiente dele.

> **LLM Gateway e MCP Gateway são caixas separadas, e isso é decisão.** São
> fronteiras de confiança diferentes: um fala com provedores de modelo, o outro
> com ferramentas externas, RPA e ponte de desktop. O teto de efeito e a regra
> *"RPA nunca escreve"* (ADR-083 §R9) vivem só do lado MCP. Fundidos numa caixa,
> uma das duas regras some.

> **Ollama fica atrás do LLM Gateway, e não na camada de dados.** A ADR-053 é
> nominal: todo provedor estilo OpenAI passa pelo mesmo tratamento governado, e
> `ollama_chat` é um handler **dentro** do gateway. Desenhado na camada de dados,
> ele seria um caminho de modelo sem recibo de custo, sem teto de classificação e
> sem redação — o segundo caminho que aquela ADR existe para impedir.

### 2.6 Event Fabric

`outbox` → `relay` → `RabbitMQ` → consumidores, com `DLQ` de dreno humano.

**Redis é agenda, não barramento.** Estava desenhado ao lado do barramento e era
lido como parte dele.

### 2.7 Core 2(a) — Data Plane On-Prem

Extensão da Memória Gerenciada: mesmo contrato, outro lugar. `publish/pull`,
**outbound-only**, **nunca orquestra**, e **nunca compartilha recurso entre
tenants** (ADR-033).

---

## 3. Por que o barramento fica fora do caminho de decisão

O barramento não transporta ordens: transporta **fatos que já aconteceram**. A
peça que garante isso é o `outbox` — o evento é gravado na **mesma transação** que
o dado. Ou os dois existem, ou nenhum existe.

**Não pode ser consultado para decidir.** É assíncrono; quem depende dele para
autorizar autoriza com informação atrasada.

**Pode cair sem parar o MCE.** Se o relay para, os fatos acumulam e drenam depois.
Um barramento no caminho de decisão não teria esse luxo: cairia junto com tudo, e
a pressão para criar modo degradado viraria irresistível. **Governança degradada é
ausência de governança.**

**Retenção por partição, nunca linha a linha.** Partição mensal descartada
inteira; DLQ com teto de tentativas e dreno humano com recibo. Fila que
reenfileira para sempre esconde o defeito.

**Ordem é por agregado**, não global — `outbox_agregado_idx (tenant_id,
aggregate_id, seq)`. Ordem global teria sido teto rígido de vazão.

---

## 4. Como uma ação atravessa a arquitetura

```
superfície (Web | Desktop | Mobile)
   │  invoca operação DECLARADA
   ▼
módulo funcional        ← declara effect_ceiling, context_requirement, hitl
   │
   ├──► PDP ......... UMA vez por ação → decisão ASSINADA
   │                   (regras simbólicas avaliadas aqui dentro)
   ▼
Process Coordinator     ← despacha conforme a declaração
   │
   ├─► Context Broker ─┐
   ├─► Engines         ├─ cada porta VERIFICA a assinatura (local, sem I/O)
   ├─► Gateways        ┤  e recusa o que a decisão não cobre
   └─► Mind Workflow ──┘
            │
            ▼
        efeito + fato no outbox, MESMA transação
            │
            ▼
   relay → fila → consumidores → Flywheel aprende
                                     │
                                     ▼
                              candidato versionado
                                     │
                                     ▼
                              Citadel promove → o PDP passa a decidir com a regra nova
```

**A montagem de contexto só entra quando a operação declarou precisar dela.** A
governança entra **sempre** — e entra como verificação local, não como salto.

---

## 5. As oito portas e o que cada uma verifica

| Porta | Recusa quando |
|---|---|
| Context Broker | a decisão não cobre leitura daquela classificação/escopo |
| LLM Gateway | o efeito de inferência não está coberto, ou excede o teto |
| MCP Gateway | a ferramenta externa não está coberta; **escrita por RPA nunca é coberta** |
| Tooling Fabric | a ferramenta interna não está coberta |
| Integration Factory | a escrita no cliente excede o teto de efeito |
| Egress & DLP | falta classificação — **fecha**, não degrada |
| Storage Gateway | o caminho/protocolo não está coberto |
| Mind Workflow `invoke` | o nó pede efeito não coberto pela decisão do run |

---

## 5.1 A fronteira: quem entra, por onde, e com qual identidade

> Decidido em 13/09 na [ADR-093](adrs/ADR-093-fronteira-do-mce-e-o-conjunto-de-gateways-nada-externo-alcanca-componente-interno.md). Esta seção é o resumo; a ADR é a fonte.

As oito portas governam **o que o MCE faz**. Elas não respondem **por onde se entra
nele** — e essa pergunta ficou sem dono até aqui, o que deixou uma superfície de
acesso inteira fora do desenho.

**Tudo que não é do MCE fala com ele exclusivamente pelos gateways.** Harness de
agente (desta e de qualquer máquina), sistema legado, data lake, aplicação do
cliente e ferramenta de operação — inclusive as nossas.

### A fronteira tem duas faces

| Gateway | Sentido | Do outro lado |
|---|---|---|
| **MCP Gateway** | entra e sai | agente externo e sessão de cliente · servidor MCP e ferramenta de terceiro |
| **Integration Factory** | entra e sai | webhook e evento do cliente · API, ETL, CDC, escrita no cliente |
| **LLM Gateway** | **só sai** | **fornecedor do MCE** — provedores de modelo |
| **Storage Gateway** | **só sai** | **do tenant** — storage de terceiro, um por tenant, ou o Data Plane On-Prem de quem o compra |

> Nenhuma das duas de baixo tem face de entrada: pedir inferência ou guardar
> documento é consumir capacidade do MCE, e capacidade entra pela face de entrada.
> Mas elas não são iguais — **só o LLM Gateway é porta de fornecedor.** Do outro lado
> do Storage Gateway está infraestrutura do tenant, e por isso ali **destino e
> credencial são por tenant, nunca compartilhados**: um defeito no LLM Gateway é
> indisponibilidade; no Storage Gateway é vazamento entre tenants.

Context Broker, Tooling Fabric, Egress & DLP e o `invoke` de nó são portas de efeito
**internas**: **toda porta de fronteira é porta de efeito; nem toda porta de efeito é
porta de fronteira.**

### O ingresso

Na frente das faces de entrada há **uma só entrada** — o ingresso, que a
[ADR-082](adrs/ADR-082-adocao-definitiva-de-ferramentas-externas-do-core-1.md) já
adotou como Envoy. Ele autentica, **resolve o tenant**, consulta o decisor **uma
vez**, anexa a decisão assinada e encaminha pelo tipo **declarado**. É a membrana,
não um quinto gateway: não produz efeito nenhum.

Três restrições o mantêm honesto: **nunca decide** (senão são dois decisores),
**roteia pelo declarado e não pelo que deduz**, e é **fino, sem estado e replicado**
— ponto único de entrada é aceitável, ponto único de inteligência não.

### Tenant e habilitação

**Nenhuma interação atravessa gateway sem tenant**, vinculado ao principal
autenticado — nunca inferido de host, prefixo de chave ou corpo da requisição. **Uma
interação, um tenant**: trabalho em lote é N execuções, N recibos.

A **habilitação** viaja na decisão assinada e é verificada localmente, sem I/O: é
permissão, e falha fechando. **Consumo e faturamento** são capacidade
([ADR-091](adrs/ADR-091-governanca-operacional-degrada-capacidade-nunca-governanca.md))
e falham abrindo. É o que preserva a regra de que o módulo comercial nunca é
pré-requisito de execução.

---

## 6. O que este desenho proíbe

1. Segundo ponto de decisão de permissão — em qualquer camada.
2. Segundo runtime de workflow, segundo ledger, segundo montador de
   `ContextPack`, segundo caminho de modelo, segundo barramento.
3. Saída de modelo determinando se uma etapa de governança ocorre.
4. Ramo de execução condicionado a plano contratado.
5. Motor de orquestração dentro da memória gerenciada, no SaaS ou no on-prem.
6. Superfície despachando direto ao Coordinator.

---

## 7. Critérios de aceite

| ID | Critério |
|---|---|
| ARQ-001 | Existe **um** montador de `ContextPack`; nenhum módulo monta o seu |
| ARQ-002 | Nenhuma superfície importa o Coordinator; toda chamada entra por um módulo |
| ARQ-003 | Nenhum Engine alcança provedor de modelo sem passar pelo LLM Gateway |
| ARQ-004 | O Citadel não aparece em nenhum caminho de requisição de usuário |
| ARQ-005 | O Flywheel consome do barramento, nunca do caminho de despacho |
| ARQ-006 | Existe **um** runtime durável, e todo trabalho multi-passo vira run nele com receipt |
| ARQ-007 | O despacho on-prem é `publish/pull`; nenhum caminho escreve no ambiente do cliente |
| ARQ-008 | O modo assíncrono do despacho on-prem é explícito no contrato, não latência escondida |

---

## 8. Pendências — o que este desenho ainda não decide

1. **Quem declara o objetivo por domínio** — cliente ou MCE? Muda quem responde
   quando o aprendizado otimiza para a métrica errada.
2. **O registro de resultado entra no MVP?** Sem ele o Flywheel aprende
   relevância percebida e não consequência — e relevância percebida não corrige
   nada. Medido em 2026-09-11: `memory_feedback` mede relevância percebida da
   recuperação, não desfecho da decisão.
3. **Permissão da fonte, na ingestão.** Trazer sistema legado permissionado para
   a memória contorna o controle de acesso dele. O único caminho viável é mapear
   a restrição de origem para classificação (ADR-069) e escopo **no momento da
   ingestão**, fechando por padrão.
4. **O Portal de Operações precisa existir?** Se o Headless SaaS é consumível por
   chat, agente, workflow e API, o portal só se justifica quando houver tarefa
   que nenhuma dessas quatro atenda bem. Hoje ele está no desenho por herança,
   não por necessidade demonstrada.
5. **O Context Broker é um segundo decisor** — corrigido em 2026-09-11, e a
   correção agrava. Ele **não chama o PDP** (`grep` por `pdp|PolicyDecision|decide`
   devolve zero) **e governa por principal por conta própria**: a linha 412 chama
   `is_frontmatter_authorized` com `max_sensitivity` e `principals`, e
   `RetrievalIdentity` carrega `actor_id`, `principals`, `allowed_scopes`,
   `project_ids` e `max_sensitivity`.

   Não é porta sem governança — é porta com decisor paralelo, que é o que a
   ADR-080 proíbe e a ADR-087 §R1 reafirma. Porta sem governança falha de forma
   **visível**; segundo decisor falha em **silêncio**, porque os dois concordam
   quase sempre e divergem justamente nos casos que importam.

   **É o maior gap aberto deste desenho, e ele amarra uma ordem de construção:**
   a guarda de decisor único (critério 7 do plano de conclusão) vai acusá-lo. Ou
   ele é convertido antes, ou a guarda nasce com dívida registrada — e guarda que
   nasce com exceção ensina que exceção é normal. A `audit_three_principles`
   deste mesmo projeto ficou desligada por meses exatamente assim.

---

## 9. Relação com o documento que este substitui

`mind-core3-despacho-governado-design.md` foi escrito quando o CORE 3 era uma
faixa própria do diagrama. Com a fusão do CORE 3 no CORE 2, três coisas mudaram:

| Naquele documento | Agora |
|---|---|
| §1 — "Orchestrator é papel, não componente" | **continua válido**, e o nome virou Coordinator |
| §4 — "Contexto Enriquecido é Core, não CORE 2" | **superado**: a decisão (`pode ler?`) é do PDP no Core; a montagem fica no CORE 2, junto do material |
| §5 — governança da memória é o PDP na recuperação | **continua válido**, e o gap medido continua aberto (§8.5) |

O documento anterior permanece no repositório como registro do raciocínio; este é
a referência.
