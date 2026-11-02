# ADR-096 — Absorção do parque de IA existente: cinco graus, e entrada não é saída

**Status:** aceito
**Data:** 2026-09-13
**Origem:** definição de produto do operador — absorver POCs, iniciativas legadas **e o uso de agentes de terceiro (Claude, ChatGPT, Gemini)**, com os graus configuráveis pelo cliente
**Depende de:** [ADR-095](ADR-095-adocao-nao-exige-migracao-o-mce-governa-por-interposicao.md) (governa por interposição) · [ADR-093](ADR-093-fronteira-do-mce-e-o-conjunto-de-gateways-nada-externo-alcanca-componente-interno.md) (as portas) · [ADR-090](ADR-090-formacao-de-crenca-e-livre-e-continua-aplicacao-e-governada.md) R11 (indexa e referencia, não copia) · [ADR-088](ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md) §R4

---

> **A tese agora tem raiz — [ADR-000](ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md) (22/09/2026).**
> Os cinco graus continuam sendo o mecanismo de absorção. A raiz acrescenta a
> leitura do limiar: **o silo termina no grau 1 (Governada), não no grau 0**.
> Declarar tira a invisibilidade e é a porta de entrada sem risco; sem recibo, teto,
> classificação e custo contabilizado, a iniciativa continua sendo **silo conhecido**.

## 1. Contexto: isto não estava escrito em lugar nenhum

Varredura do corpus em 13/09: *"ferramenta de IA existente"*, *"IA legada"*, *"iniciativa legada"* e *"memória única"* → **zero ocorrências**. *"silo"* → **uma**, e sobre coleção vetorial.

A tese anti-silo, que é a definição do produto, **não tinha uma linha de arquitetura**. Esta ADR a escreve.

## 2. Os cinco graus

Escada de absorção. **Nenhum grau exige reescrever a solução** (ADR-095 R1); só o grau 3 pede declaração.

| Grau | Intercepta? | O que a solução ganha | O que o MCE ganha | Custo para o cliente |
|---|---|---|---|---|
| **0 · Declarada** | não | nada — ela nem sabe | **inventário**: existe, quem usa, para quê, qual fornecedor, qual classificação | preencher um registro |
| **1 · Governada** | sim, pelo ingresso | recibo, teto de efeito, custo contabilizado, classificação, DLP | a ação deixa de ser invisível | **trocar o endpoint** (aponta para o ingresso, §3.1) |
| **2a · Contributiva** | sim | — | **o uso dela vira acervo** | decisão, não desenvolvimento |
| **2b · Servida** | sim | o acervo passa a alimentá-la | — | **decisão de alto impacto** (§4) |
| **3 · Catalogada** | sim | pode ser invocada por outros fluxos do MCE | vira capacidade reutilizável | declarar manifesto |

### 2.1 O grau 0 é o mais importante comercialmente

**Ninguém governa o que não inventariou.** O grau 0 não intercepta nada e ainda assim entrega o artefato que quase nenhuma empresa tem: o mapa da IA sombra — quem usa o quê, com que dado, por qual fornecedor.

É a porta de entrada **sem risco**: o cliente declara, enxerga o tamanho do problema e **só então** decide o que absorver. Vender governança antes do inventário é vender remédio antes do diagnóstico.

### 2.2 Onde o registro vive — e não é caixa nova

A [ADR-083](ADR-083-mind-headless-saas-como-modulo-funcional-e-regras-vinculantes-prospectivas.md) §2.3 já criou a entidade certa: **`SystemCapabilityRecord`**, por tenant e por sistema, declarando o que cada operação suporta.

**Uma solução de IA existente é outro tipo de sistema nesse registro.** A absorção acontece pelas quatro portas que já existem; o que nasce é **registro e política**.

**Nenhuma caixa nova no desenho** — e a única peça de código que a absorção exige, a fachada de protocolo de §3.1, **não é caixa nova**: é entregável de uma capacidade **já declarada** na ADR-081 §3 (`API Gateway & SDK`) que hoje tem zero linha. Dizer "nenhum componente novo" e depois construir um seria a fraude de contabilidade arquitetural que a ADR-093 existe para impedir; o correto é: **nenhuma fronteira nova, nenhuma caixa nova, e o código que falta preenche caixa que já estava desenhada vazia.**

## 3. Os dois casos, que não se parecem

### 3.1 Caso A — aplicação do cliente que chama a API do modelo

**Grau 1 é troca de base URL — e a URL aponta para o INGRESSO, nunca para o LLM
Gateway.**

A aplicação continua idêntica. O ingresso autentica, resolve o **tenant**, consulta o
decisor uma vez e anexa a decisão assinada; por dentro, a chamada chega ao LLM
Gateway, que **continua sem face externa alguma** — só o MCE o chama, e ele fala com
os provedores do outro lado ([ADR-093](ADR-093-fronteira-do-mce-e-o-conjunto-de-gateways-nada-externo-alcanca-componente-interno.md) §2.2).

**O que torna isto uma linha de configuração e não uma reescrita** é a **fachada de
protocolo compatível**: um adaptador *interno*, atrás do ingresso, que aceita o
formato do provedor (OpenAI, Anthropic), traduz para a invocação interna do MCE e
chama o LLM Gateway. Ela **não é gateway novo** — é o terceiro entregável da
capacidade `API Gateway & SDK` (ADR-093 §10), ao lado do Module Conformance Manifest
e do SDK do cliente.

**R12 — Nenhuma aplicação externa alcança o LLM Gateway.** Ela alcança a fachada, e a
fachada é interna.

> **PRECISADO em 22/09/2026 — [ADR-101](ADR-101-o-pacote-de-integracao-carrega-o-tenant-o-metodo-nao-e-a-fronteira.md) R9.**
> A troca de base URL é **canal configurado**, e portanto **pacote de integração**
> com o tenant fixado — não uma requisição anônima que o ingresso enveloparia. E o
> agente governado costuma abrir **dois** pacotes, não um: consumo de **modelo**
> (pela fachada, teto de custo e DLP) e consumo de **capacidade** (por MCP ou SDK,
> teto de efeito). Tratá-los como uma integração só perde o controle de que um é
> gasto de modelo e o outro é leitura de acervo. Dar face externa à porta de fornecedor exigiria alterar a
ADR-093 §2.2.

O mecanismo está provado nesta máquina — os *wrappers* exportam
`ANTHROPIC_BASE_URL` e uma sessão inteira de agente atravessa sem saber. **Mas hoje
ele aponta para o lugar errado**: direto na porta, sem ingresso, sem tenant e sem
decisão. É um dos três caminhos que a ADR-093 §1 registra como violação. O que muda
na correção não é o mecanismo — é o **destino**.

### 3.2 Caso B — a pessoa usando o chat do fornecedor no navegador

**Não existe endpoint para repontar.** O tráfego sai do navegador direto para a nuvem do fornecedor. Cada mecanismo tem alcance e custo distintos, e nenhum cobre tudo:

| Mecanismo | Alcance | Limite |
|---|---|---|
| extensão de navegador | vê conteúdo, aplica política na hora | exige gestão de dispositivo; não cobre o celular pessoal |
| interceptação na rede (proxy/CASB) | tudo que sai pela rede corporativa | **MITM de TLS**; não cobre rede doméstica |
| API corporativa do fornecedor | log, retenção, SSO | **só enxerga, não impõe**; é por fornecedor |
| bloquear consumo direto + oferecer a superfície do MCE | governança real | fricção — e fricção empurra para o dispositivo pessoal |

**R6 — No Caso B, o alcance é declarado junto com o grau.** Prometer "governamos o uso de ChatGPT" sem dizer que o celular pessoal está fora é a forma mais rápida de a evidência virar falsa segurança.

### 3.3 O limite que não é técnico

Interceptar o que uma pessoa escreve é **monitoramento de pessoa**. No Brasil isso exige política declarada, ciência do empregado e proporcionalidade.

**R7 — Nenhum mecanismo do Caso B é ativado sem registro de política e de ciência.** O MCE não oferece interceptação silenciosa de pessoa — nem como configuração, nem como padrão. Vendida sem essa disciplina, a funcionalidade transfere passivo jurídico ao cliente.

## 4. Entrada não é saída — a assimetria que organiza tudo

A distinção mais importante desta ADR, e a que é fácil errar porque os dois parecem "integrar com a memória":

| | Direção | O que acontece |
|---|---|---|
| **2a · Contributiva** | o uso dela **entra** no acervo | o conhecimento da empresa cresce |
| **2b · Servida** | o acervo **sai** para ela | **o dado da empresa vai para o chat de um terceiro** |

**R8 — 2a e 2b são decisões separadas. Nunca uma chave só.**

**R9 — O grau 2b é operação de alto impacto:** exige classificação explícita, respeita o teto de classificação e requer **aprovação humana registrada**. É o ponto em que o Egress & DLP deixa de ser precaução e vira o controle principal.

**R10 — Contribuição não é captura silenciosa.** Absorver automaticamente as trocas de cada solução para dentro da memória corporativa criaria um corpus sombra **sem classificação** — o oposto exato do que o MCE vende, construído pela funcionalidade que mais vende. A contribuição é **ato declarado por solução**, carrega a classificação da origem, e obedece à ADR-090 R11: **o MCE indexa e referencia; não copia.**

## 5. O grau é configurável; o conteúdo do grau não

**R11** — O cliente escolhe qual solução fica em qual grau. Ele **não** escolhe o que cada grau significa: grau 1 sempre emite recibo, sempre aplica teto, sempre classifica.

Se cada tenant puder afrouxar o significado de "governado", a palavra perde sentido, a evidência deixa de ser comparável entre clientes e o valor de auditoria — que é o produto — morre. Mesma disciplina da ADR-088 §R4.

## 6. A canibalização do nosso próprio chat, declarada

Governar bem os chats de terceiro **compete com o Chat Corporativo do MCE**, que é opcional. Isso é deliberado:

- um chat que só vence porque os outros estão bloqueados é produto fraco protegido por muro;
- obrigar a largar o ChatGPT contradiria a ADR-095 — seria a mesma imposição que a plataforma promete não fazer.

A divisão que sobra é honesta e não precisa de proibição:

| | O que faz bem |
|---|---|
| **chat de terceiro, governado** | conversa genérica — redigir, traduzir, revisar, programar — com recibo, teto e classificação |
| **Chat do MCE** | conversa **com o acervo** e **com capacidade de agir**: memória, documento com citação rastreável, grafo, e invocação de capacidade pelas portas com teto e aprovação humana |

O segundo não é "um chat melhor": é a única superfície que **faz algo acontecer na empresa com recibo**. Isso depende do acervo e das portas — não é copiável por um chat genérico.

**E a posição estratégica é melhor:** governar os chats dos outros põe o MCE **uma camada acima** deles, em vez de disputar de frente. O MCE não precisa vencer conversando; precisa ser onde a empresa decide o que pode acontecer em qualquer conversa — inclusive nas deles.

## 7. Critérios verificáveis

| ID | Critério |
|---|---|
| `ABS-001` | Os cinco graus existem e o grau 0 não intercepta nada |
| `ABS-002` | Grau 1 é atingível sem alterar código da solução absorvida |
| `ABS-003` | Toda solução absorvida tem registro em `SystemCapabilityRecord` com grau e classificação |
| `ABS-004` | 2a e 2b são configurações independentes; ativar uma nunca ativa a outra |
| `ABS-005` | 2b exige aprovação humana registrada e respeita o teto de classificação |
| `ABS-006` | Nenhuma contribuição ao acervo ocorre sem ato declarado por solução |
| `ABS-007` | O conteúdo de cada grau é idêntico em todo tenant |
| `ABS-008` | Mecanismo do Caso B só ativa com registro de política e de ciência |
| `ABS-009` | O alcance declarado do Caso B nomeia o que fica de fora |
| `ABS-010` | Absorção não cria fronteira nem caixa nova; usa as portas da ADR-093 |
| `ABS-011` | Nenhuma requisição externa alcança o LLM Gateway; o caminho é ingresso → fachada → porta |
| `ABS-012` | A fachada de protocolo é interna e vive na capacidade `API Gateway & SDK` |
