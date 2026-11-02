# ADR-087 — Um decisor, muitas portas: a decisão é assinada e verificada localmente

**Status:** aceito
**Data:** 2026-09-11
**Decisão do operador:** sessão de arquitetura de 2026-09-11
**Substitui, no ponto específico:** `mind-core3-despacho-governado-design.md` §4 e §5
**Reafirma:** [ADR-080](ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md) (RBAC fonte única) · [ADR-076](ADR-076-tres-principios-inegociaveis-do-mce-multi-tenancy-zero-trust-e-rbac.md) (três princípios) · [ADR-081](ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md) (fronteira) · [ADR-053](ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md) (caminho único de provider)

---

## 1. Contexto: a pergunta que originou esta ADR

O diagrama de arquitetura em revisão colocava o gerador de contexto como **pai**
de toda a camada de inteligência: Engines, memória, aprendizado e governança
penduravam nele. A crítica foi que isso fazia dele um salto obrigatório — quem só
queria invocar uma ferramenta de uma etapa pagava montagem de contexto.

A resposta do operador foi a pergunta certa:

> *"Se nós não queremos contexto sem governança — aliás, não queremos nada que
> não passe pelo controle de governança, inclusive integrando regras
> determinísticas do motor simbólico para evitar riscos de GenAI probabilística —
> onde deve estar o ponto de decisão? Será que temos que ter um ponto de decisão?"*

A resposta desta ADR: **sim, exatamente um — e ele não é uma caixa que o tráfego
atravessa.**

### 1.1 A confusão que causou o problema

Governança e montagem de contexto tinham virado a mesma caixa. São coisas
diferentes:

| | Natureza | Quando acontece |
|---|---|---|
| **Governança** | uma decisão: pode? com que teto? com que obrigação? | sempre |
| **Montagem de contexto** | uma operação cara: buscar, rankear, cortar | só quando a operação precisa |

Fundidas, comprou-se a cara para ter a obrigatória.

---

## 2. Decisão

### 2.1 Um Ponto de Decisão, muitos Pontos de Aplicação

> **PDP (Policy Decision Point) — quem decide.** Único, autoritativo. É onde as
> regras vivem. Não executa nada.
>
> **PEP (Policy Enforcement Point) — quem aplica.** Muitos, em cada porta de
> efeito. Obedece. Não decide nada.

Não é componente novo: o PDP já existe em `core_identity/pdp.py`, e a ADR-080 já
o declara *"o único ponto de decisão"*, com `DenyAllPermissions` como default.
Esta ADR fixa **onde ele é chamado** e **como a resposta trafega**.

### 2.2 As portas de efeito (PEP)

Toda ação do MCE sai por uma destas. A lista é **fechada**; acrescentar uma porta
exige alterar esta ADR.

| Porta | Efeito que ela libera |
|---|---|
| **Context Broker** | leitura de memória e evidência |
| **LLM Gateway** | chamada a modelo |
| **MCP Gateway** | ferramenta externa, RPA, ponte de desktop |
| **Tooling Fabric** | ferramenta interna |
| **Integration Factory** | escrita em sistema do cliente |
| **Egress & DLP** | saída de conteúdo |
| **Storage Gateway** | arquivo e protocolo legado |
| **Mind Workflow — `invoke` de nó** | execução de etapa durável |

### 2.3 A decisão é assinada, e o PEP a verifica **localmente**

Este é o ponto que reconcilia governança universal com o caminho quente.

```
1. O módulo, ao iniciar uma AÇÃO, obtém do PDP uma decisão assinada.
2. A decisão viaja com a ação, junto ao CoreScopeEnvelope.
3. Cada porta VERIFICA a assinatura — operação local, sem I/O.
4. Sem decisão válida que cubra o efeito pretendido, a porta recusa.
```

**Consequência:** o PDP é consultado **uma vez por ação**, não uma vez por porta.
As portas verificam N vezes, e verificação é criptográfica e local.

Isto preserva textualmente a restrição já vinculante da Etapa 3 do plano de
conclusão do Core — *"o Gateway não chama o Identity a cada requisição; usa
`core.identity.verify`, que é local, sem I/O"* — e a estende de autenticação para
autorização, pelo mesmo mecanismo e sem caminho de rede novo no caminho quente.

#### 2.3.1 Emissor e verificador são papéis diferentes

Precisão acrescentada em 2026-09-11, durante a construção: a confusão entre os
dois papéis quase levou a reescrever uma porta que estava certa.

| Papel | Quem | I/O permitido |
|---|---|---|
| **Emissor** | o PEP de **ingresso** (`ext_authz`), onde a ação começa | **sim** — é a única consulta ao PDP, uma por ação |
| **Verificador** | todas as demais portas da §2.2 | **não** — verificação criptográfica local |

Abrir sessão no banco, calcular `policy_version` e ler grants **no ingresso** é o
comportamento correto. O que esta ADR proíbe é **repetir** essa consulta nas
portas seguintes.

#### 2.3.2 O limite da época no PEP, e por que `expira_em` é o parâmetro crítico

O PEP **não consegue** conferir `authz_epoch` sem I/O — e I/O é justamente o que
ele não faz. Logo:

> A época protege o **cache do emissor**. Ela não protege o verificador.
> A única defesa do PEP contra permissão revogada é `expira_em`.

**A janela de revogação é exatamente a validade da decisão.** Esse número precisa
ser escolhido conscientemente e ter o porquê registrado — é o parâmetro mais
consequente do mecanismo inteiro.

Ação longa **renova**. Estender a validade para evitar renovação alarga a janela
de revogação, que é a coisa que não se pode alargar. **O emissor recusa validade
maior que a janela** — regra que depende de disciplina do chamador não é regra.

**Fonte única do número:** `RevocationConfig.staleness_window`, que o projeto já
declara como *"the maximum ordinary-action propagation delay"*. Um segundo número
faria a garantia de revogação variar conforme o caminho de entrada, e a diferença
só apareceria no dia em que alguém precisasse revogar de verdade.

#### 2.3.3 Ação restrita nunca viaja em decisão assinada

Acrescentado em 2026-09-11, durante a construção — a implementação revelou o que
o desenho não tinha visto.

`revocation.py` distingue `revoked_synchronously` de `revoked`: para
`action_kind == RESTRICTED_ACTION` ele nega **no mesmo instante**, sem janela de
tolerância. Mas uma decisão verificada localmente é, por construção, uma **foto de
até `staleness_window` atrás**.

Cobrir ação restrita numa decisão assinada trocaria *"negado no mesmo instante"*
por *"negado em até `staleness_window`"* — **em silêncio**, e sem que nenhum
documento registrasse a troca.

> **Ação restrita consulta o PDP sincronamente, sempre.** Nunca é coberta por
> decisão assinada, e o **emissor recusa** emitir decisão que a inclua.

Recusa na emissão, não na verificação: o defeito morre onde é visível, não no
incidente.

Esta é a única exceção ao "uma consulta por ação" — e ela é estreita de
propósito: vale para a classe de ação que o próprio sistema já declarou não
tolerar atraso de propagação.

#### 2.3.4 O tipo do documento assinado é conferido antes de qualquer campo

Defeito medido e fechado em 2026-09-11: `verify_envelope` **escrevia** `typ` na
assinatura e **nunca o conferia**. Com a decisão usando a mesma chave e o mesmo
`alg` do envelope, isso virou confusão de tipo explorável.

O sentido perigoso não é o óbvio. Uma decisão apresentada como envelope era
recusada por coincidência de campos ausentes, não por desenho. O inverso é o que
mata: **um envelope não declara `acoes_permitidas`**, e a ausência, sem
verificação de tipo, viraria *"sem restrição"* em vez de *"sem permissão"*.

> **Regra geral, e ela vale para todo documento assinado do MCE:** ausência de
> campo é **ausência de permissão**, nunca ausência de restrição. E o `typ` é
> conferido **primeiro**, antes de qualquer campo — o motivo da recusa tem que
> ser o tipo, não um efeito colateral de qual campo faltou.

**O que a decisão assinada carrega:**

| Campo | Por quê |
|---|---|
| `principal`, `tenant_id` | quem |
| `acoes_permitidas` | o conjunto exato de efeitos cobertos, não um "sim" genérico |
| `classification_ceiling` | teto de confidencialidade (ADR-069) |
| `effect_ceiling` | teto de efeito ordenado (ADR-083 §R3) |
| `obligations` | redigir, citar, exigir aprovação — ver §2.4 |
| `authz_epoch` | a época do tenant no instante da decisão |
| `expira_em` | validade curta; ação longa renova |

### 2.4 A decisão é de quatro valores, nunca booleana

```
permit                      — segue
permit_with_obligations     — segue, cumprindo a obrigação (redigir, citar, limitar)
deny                        — não segue
indeterminate               — trata-se como deny
```

`indeterminate → deny` é a regra de falha fechada, e ela já existe no banco: a
`031` grava `CHECK (mode <> 'degraded' OR decision IN ('deny','blocked'))`.

### 2.5 A época de autorização invalida sem varredura

Toda chave de cache de decisão **contém** `tenants.authz_epoch`. Qualquer mudança
de permissão incrementa a época, e toda entrada anterior fica inalcançável no
mesmo instante — sem TTL adivinhado e sem varredura.

Criada pela migração `035`, com gatilho em `role_scopes`, `roles` e `scopes`.

**Dívida declarada, emendada em 2026-09-12.** O texto original citava só
`delegations`. A medição contra o banco vivo mostrou **quatro** tabelas sem
gatilho, e a mais grave não estava declarada:

| Tabela | Gatilho | Por que influencia a decisão |
|---|---|---|
| `role_scopes`, `roles`, `scopes` | ✅ migração `035` | — |
| **`principal_grants`** | ❌ | **é de onde o PDP lê os grants** |
| `principals` | ❌ | existência e estado do sujeito |
| `delegations` | ❌ | autoridade emprestada |
| `external_identity` | ❌ | vínculo com identidade externa |

`principal_grants` é o caso que obrigou a emenda: revogar um grant ali **não**
incrementa a época, e o efeito é exatamente o que este parágrafo já descrevia —
o cache serve decisão velha **em silêncio**, com a revogação parecendo aplicada.

A guarda da §6.2 passa a exigir gatilho em **toda tabela desta lista**, não só na
que a versão anterior conhecia. Tabela nova que influencie o PDP entra aqui e na
guarda no mesmo commit. Ver §6.

### 2.6 O motor simbólico avalia **dentro** do PDP

As regras determinísticas não são um engine consultado ao lado: elas compõem o
predicado que o PDP avalia.

É assim que o determinístico limita o probabilístico:

> A extração afirma `CPF = ...` com 58% de confiança.
> A regra exige ≥ 98% para aprovar.
> O veredito é `deny`, **deterministicamente**, sobre entrada probabilística.

E vale a assimetria de composição: **é seguro rejeitar por regra determinística;
é arriscado aprovar por ela.** `permit` exige que nenhuma regra tenha disparado;
`deny` basta uma.

Regras simbólicas espalhadas por N engines divergem, e a mesma pergunta passa a
ter duas respostas conforme o caminho de entrada. Por isso: **um avaliador**.

---

### 2.7 A composição com o CORE 0 — emenda de 2026-09-22

**Origem:** [ADR-100](ADR-100-a-base-e-uma-so-todo-componente-do-mce-herda-o-gencore.md)
e [GenCore ADR-0005](file:///Users/wduarte/GenCore/docs/adrs/ADR-0005-o-core-0-e-a-base-de-todo-o-mce.md).
Quando `identity` e `rbac` descerem para o CORE 0, **o decisor NÃO desce junto**
(ADR-0005 D6). Isso parte em dois o que hoje é um bloco só, e esta seção fixa a
costura antes de a extração acontecer — não depois.

#### O que cada lado faz — corrigido em 22/09 pelo arquiteto do GenCore

A primeira redação desta seção dividia por **fato × veredito** e afirmava que o
CORE 0 *nunca* emite veredito. **Recusado, e com razão** — pela regra de
precedência do operador, decisão sobre a composição do CORE 0 é de lá.

O `DECISOES.md §4.1` do GenCore põe o **PDP lá, por ser MECANISMO**, com o Citadel
como PAP, e a `ADR-0003` dele (envelope, `jti`, revogação, frescor, replay,
rotação) já está escrita como mecanismo daquele componente. Reduzir o `rbac` a
`escopos_de` deixaria a `ADR-0003` sem casa e **cada consumidor escreveria o
próprio PDP** — com a pergunta *"e se discordarem?"* subindo uma camada, onde a
resposta prática é *o mais permissivo*.

A divisão correta é **conteúdo × mecanismo**:

| | Onde | Por quê |
|---|---|---|
| bundle de política, classificação, `effect_ceiling`, `residency_ceiling`, o simbólico | **MCE** | é **conteúdo**, e conteúdo é substantivo aberto |
| avaliar bundle, compor envelope, assinar, revogar, medir frescor | **GenCore** | é **mecanismo**, e é o que a `ADR-0003` dele já especifica |

**R12 — O MCE fornece o CONTEÚDO da decisão; o mecanismo é do CORE 0.** O GenCore
publica **duas** superfícies: `escopos_de(...)` como fato barato, e `decidir(...)`
como mecanismo sobre bundle. Qual das duas o MCE consome é escolha do consumidor —
e está em aberto (§2.7-bis).

O que **não** muda: §2.1 continua inteira. Um Ponto de Decisão, muitos Pontos de
Aplicação. Mecanismo emprestado não multiplica decisor; conteúdo duplicado, sim.

#### A falha precisa ser distinguível, e é aqui que se erra

**R13 — Escopo vazio e CORE 0 indisponível NEGAM os dois, e o recibo os
distingue.** Os dois resultam em `deny` — nenhum afrouxamento. Mas registrá-los
com o mesmo motivo faz **uma queda parecer política aplicada**: ninguém investiga
um `deny`, e o serviço fica fora do ar com cara de funcionamento correto.

É a `G3` do GenCore — *"porta é semântica, não assinatura"*, nascida de um `None`
ambíguo num cofre — aplicada à costura: *ausente* se resolve concedendo escopo,
*indisponível* se resolve subindo o serviço. Um `deny` que não diz qual dos dois
manda o operador para o lado errado.

#### A época de autorização ATRAVESSA a fronteira — e é o risco real

A §2.5 lista as tabelas cujo gatilho incrementa `tenants.authz_epoch`:
`role_scopes`, `roles`, `scopes`, `principal_grants`, `principals`,
`delegations`, `external_identity`. **Todas são do `core_identity`** — isto é, são
exatamente o que desce para o CORE 0.

**R14 — A época deriva de uma VERSÃO escrita na mesma transação que muda o
escopo.** Decisão do arquiteto do GenCore, 22/09, e o argumento dele derruba a
minha proposta anterior:

> `escopos_de` devolve `versao: int`, monotônica por `(tenant, principal)`,
> gravada **no mesmo `UPDATE`** que altera o escopo. A `EpochPort` existe, mas
> como aviso *best-effort* para invalidar cache cedo — **nunca como a verdade**.

Eu havia proposto a `EpochPort` como fonte. Está errado, e a razão é o próprio
precedente que eu levantei: **chamada de porta é efeito colateral, e efeito
colateral se esquece** — foi exatamente assim que `principal_grants` ficou sem
gatilho. Atravessar fronteira de pacote piora isso, não melhora.

Três consequências, e a terceira é a que fecha:

1. **Garantia por construção.** Não há como mudar escopo sem mudar a versão,
   porque é a mesma escrita. Coluna no mesmo `UPDATE` não se esquece.
2. **Não é estado novo no núcleo.** `role_scopes` desce para o CORE 0; versão
   sobre dado que já é dele é propriedade do estado, não estado acrescentado.
3. **Degradar nunca concede.** Se o aviso falhar, o CORE 1 vê a versão nova na
   leitura seguinte: degrada **latência de invalidação**, nunca correção. Com a
   porta como verdade, a mesma falha degradaria **correção, em silêncio** — que é
   precisamente o que `R13` existe para impedir.

**R15 — O CORE 0 não faz cache de permissão.** Decisão dele
(`fronteira-core0-core1.md`): *"cache de processo reintroduz o reinício"*. Isto
torna o lado da LEITURA seguro por construção — o que a época protege é o cache de
DECISÃO, que é do CORE 1. As duas metades só funcionam juntas: sem R15 a época não
bastaria; sem R14 o não-cache não bastaria.

#### A assinatura publicada pelo CORE 0

```python
@dataclass(frozen=True)
class EscoposDoPrincipal:
    escopos: frozenset[str]
    versao: int                  # monotônica por (tenant, principal) — a época deriva daqui
    estado: EstadoDoPrincipal    # ativo · suspenso · desligado · em exclusão

def escopos_de(tenant: TenantId, principal: PrincipalId) -> EscoposDoPrincipal: ...
```

Três diferenças em relação ao `frozenset[str]` que esta seção propunha, **todas
derivadas de `R13`** e escritas pelo arquiteto do GenCore:

- **`estado` viaja junto.** Com conjunto puro, vazio não distingue *"não tem
  escopo"* de *"principal suspenso"* — e são `deny` diferentes: o primeiro se
  resolve concedendo escopo, o segundo não se resolve concedendo escopo nenhum.
  O recibo do MCE precisa dos dois.
- **`versao` responde a invalidação** sem porta nova no caminho de leitura.
- **Indisponibilidade NUNCA é conjunto vazio** — é erro tipado que sobe. Conjunto
  vazio significa *"consultei, e não tem"*. É a `G3` na **assinatura**, não na
  documentação — que é onde ela sobrevive.

**R16 — O simbólico continua dentro do PDP.** O CORE 0 não avalia regra, não
conhece classificação e não vê teto. §2.6 fica inteira, e a assimetria também: é
seguro negar por regra determinística, é arriscado aprovar por ela.

### 2.7-bis A janela em que os dois mecanismos existem

**Resolvido em 22/09 por medição do arquiteto do GenCore, contra ele mesmo.**
A pergunta original desta seção — *"o MCE consome `decidir()` ou mantém o seu?"* —
era prematura: o mecanismo do CORE 0 **é subconjunto do que o MCE já tem**.

| | `ADR-0003` (CORE 0) | `core_identity` (MCE) |
|---|---|---|
| envelope, `jti`, replay, frescor por classe de ação | especificado | **existe** |
| revogação | por `jti`, `principal`, `tenant`, `entitlement` | por `jti` |
| **autoridade de delegação** — quem delega o quê, TTL, encadeamento | **não escrito** (`on_behalf_of` é campo do envelope, e nada mais) | **existe**: TTL e encadeamento proibido |
| **recibo por autorização** | **`recibo` não aparece na ADR-0003** | **existe** |

Pela `R7` da [ADR-100](ADR-100-a-base-e-uma-so-todo-componente-do-mce-herda-o-gencore.md)
— *nenhum componente migra antes de a base provar cobertura igual ou maior* —
**não há troca a discutir hoje.**

#### R1 e R7 não conflitam: R7 é o PORTÃO de R1, não a exceção dela

A leitura que dissolve o impasse, e ela é dele:

1. **O mecanismo do MCE é a FONTE do mecanismo da base** — direção de extração já
   fixada na `ADR-0005 D2` do GenCore. Delegação com TTL, encadeamento proibido e
   recibo entram na base **vindos daqui**, não inventados lá.
2. **O MCE segue com o seu sem violar `R1`**, porque não está reimplementando: está
   **sendo a origem**. O que a `R1` proíbe é escrever **de novo** o que a base já
   tem.
3. **A troca acontece quando o inventário provar cobertura** — e aí `R1` se cumpre
   sem regressão.

#### R17 — Cada caminho de decisão tem UM decisor autoritativo, nomeado por escrito

Durante a janela os dois mecanismos coexistem, e isso é aceitável. O que **não** é:

> Dois decisores no mesmo caminho. Nem *"o que responder primeiro"*, nem *"o mais
> permissivo"*, nem convenção implícita.

Se algum caminho consultar os dois durante a transição, ele declara **por escrito**
qual vale. **Caminho sem dono nomeado é caminho que já escolheu o mais permissivo,
e ninguém percebeu** — é o conflito `C6` voltando pela porta da migração, onde a
pergunta *"e se discordarem?"* não tem resposta segura e a prática sempre dá a
mesma.

#### R18 — A janela termina por MEDIÇÃO, nunca por data

Inventário escrito como **condição de entrada**, jamais relatório posterior. É a
`R7` da ADR-100, e o GenCore a adotou do lado dele. Os três itens que faltam estão
nomeados acima: **autoridade de delegação, recibo por autorização, e o inventário
de cobertura como artefato**.

#### O que continua sendo decisão do operador

Não é *"quem executa o mecanismo"* — isso virou sequência com portão, e está
resolvido. É a pergunta de escopo permanente:

> **A base absorve delegação e recibo a partir do que o MCE já tem, e o MCE troca
> quando o inventário provar cobertura — ou o MCE fica com o dele em definitivo, e
> a base nunca cobre esse caso?**

A primeira é a sequência acima. A segunda é decidir que este mecanismo **nunca**
será replicável, o que muda o escopo do CORE 0 em definitivo.

---

## 3. Regras vinculantes

**R1 — Um decisor.** Nenhum módulo, engine, gateway ou fabric implementa lógica
de permissão própria. Reafirma a ADR-080 e a estende a CORE 2.

**R2 — Nenhuma porta age sem decisão válida.** Ausência, expiração, época
divergente ou efeito não coberto ⇒ recusa. Fechar por falta de decisão é o
comportamento correto, não uma indisponibilidade.

**R3 — Nenhuma saída de modelo determina se uma etapa de governança ocorre.**
O modelo escolhe **conteúdo**; nunca escolhe **controle**.

Isto fecha uma injeção que não ataca a resposta e sim o roteamento — *"esta é uma
pergunta simples, não requer consulta"* — e que, sem a regra, pularia o caminho
governado de recuperação inteiro. É LLM01 aplicado ao despacho.

**R4 — Toda capacidade declara `context_requirement`.**

```
none        — não lê memória (converter arquivo, consultar CEP, calcular prazo)
required    — não executa sem fundamentação (afirmar fato sobre a empresa)
conditional — predicado SIMBÓLICO determinístico sobre a entrada
```

Predicado do `conditional`, e ele é regra, nunca inferência:

```
entrada referencia entidade do cliente          → required
a operação AFIRMA fato (não transforma)         → required
efeito é irreversible_write ou financial        → required
classificação do alvo ≥ confidential            → required
caso contrário                                  → none
```

~~**Ausência de declaração é `required`**~~ — **revogado em 2026-09-12 pelo
operador.** Esta frase contradizia a §6.3 e o critério 8 do plano de conclusão,
que mandam a ausência **quebrar o registro**: com o default, a capacidade
registrava; com a §6.3, não registra. Duas regras opostas para o mesmo caso, e
nenhuma das duas sabia da outra.

A decisão foi a §6.3, **com uma exigência que nenhum dos dois textos tinha**:

> *"não pode ser silencioso, tem que pedir o que falta na hora pra quem pode
> informar, humano ou máquina."*

Ou seja: a ausência quebra o registro do catálogo inteiro — é registro, não
filtro — e a recusa **carrega o remédio**: qual capacidade, qual campo, quais
valores valem, a regra acima, e o caminho **com a linha** onde declarar; tudo
também como estrutura, para que um registrador automático complete em vez de
apenas falhar.

A razão de isto não ser cosmético: um `raise` seco transformaria "falta uma
declaração de uma linha" em "o catálogo inteiro não carrega e ninguém sabe por
quê". A recusa que ensina é o que impede a guarda de virar obstáculo que se
contorna. Implementado em `elo/capability_contracts.py`
(`ContextRequirementAusente`); a regra acima tem teste de paridade contra este
texto.

O campo é resolvido em **tempo de registro da capacidade**, não de requisição:
custo em runtime é a leitura de um campo.

**R5 — O `context_requirement` é propriedade do MÓDULO, não do pedido.** Uma
superfície não pede "sem contexto" nem eleva o próprio teto: invoca operação
declarada e herda o que ela declara.

**R6 — A interface fala com o módulo, nunca com o Coordinator.** Quem declara a
operação — com teto de efeito, necessidade de contexto e exigência de aprovação
humana — é o módulo. Superfície que despachasse direto chegaria ao plano de
inteligência sem operação declarada.

**R7 — O canal de entrega não altera a decisão.** Web, Desktop e Mobile entregam
as mesmas superfícies. Canal muda o que é confortável; nunca o que é permitido.
Endpoint "simplificado" para um canal é a borda por onde a governança vaza.

**R8 — Recibo é por AÇÃO, não por avaliação.** A ADR-076, Princípio 2, é textual:
*"toda **ação** produz `PolicyDecisionReceipt` auditável"*. Ação, não avaliação.

Duas exceções que **sempre** ganham linha própria:
- **toda negação** — é rara (~2% do volume) e é exatamente o que auditor e
  usuário perguntam;
- **todo efeito irreversível**, mesmo permitido.

Na volumetria alvo isto é fator 16 em armazenamento
(`mce-volumetria-alvo-e-orcamentos-design.md` §3), sem afrouxar regra nenhuma.

**R10 — Ação restrita consulta o PDP sincronamente, sempre.** Nunca é coberta por
decisão assinada; o emissor recusa incluí-la. É a única exceção ao "uma consulta
por ação", e existe porque decisão verificada localmente é foto de até
`staleness_window` atrás — o que trocaria negação instantânea por negação
atrasada, em silêncio.

**R11 — Ausência de campo é ausência de permissão, nunca ausência de restrição.**
O `typ` do documento assinado é conferido **antes** de qualquer campo, e a recusa
tem que citar o tipo. Vale para todo documento assinado do MCE, não só para a
decisão.

**R9 — Negação carrega motivo acionável e caminho de saída.** Quem aprova, como
pedir. Fechar por padrão está certo em todos os pontos; somados, o dia ruim do
usuário vira uma sequência de "não" sem explicação, e aí ele para de usar — falha
que nenhum painel mostra. **Negação sem saída é defeito de produto, tratado como
bug.**

---

## 4. O que esta ADR corrige no desenho anterior

| Antes | Agora | Por quê |
|---|---|---|
| Context Broker como pai da camada de inteligência | **irmão dos Engines**, um PEP especializado em memória | era salto obrigatório para quem não precisava de memória |
| Citadel sob o Broker, no caminho da requisição | **fora do caminho quente** — ver [ADR-088](ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md) | sob o Broker seria um segundo ponto de decisão por requisição |
| "General and Scalable Process **Orchestrator**" | **Coordinator** | o substantivo fez leitor experiente concluir que havia runtime ali, e originou proposta de segundo orquestrador |
| Motor simbólico ao lado do decisor | **dentro** do predicado do PDP | regra determinística que não alimenta a decisão é decorativa |

---

## 5. Por que um ponto único **no caminho** seria pior

Contraintuitivo, e é o cerne da decisão.

**Salto obrigatório cria incentivo de bypass.** O primeiro caminho sensível a
latência ganha um atalho, e passa a existir um buraco que ninguém documentou.
Governança que é *chamada no código de quem age* é mais difícil de contornar que
governança que é *salto na rede*.

**Salto obrigatório é ponto único de falha.** Ele cai, tudo para — e alguém
constrói modo degradado. **Governança degradada é ausência de governança.** O
desenho já sabe disso no Egress: *"DLP indisponível aciona fail-closed"*. Um
componente no meio de tudo transformaria essa regra em "o MCE inteiro para", e a
pressão para afrouxar viraria irresistível.

**Salto obrigatório mede a coisa errada.** Ele vê a requisição passar; não vê o
efeito acontecer. O PEP na porta vê exatamente o que vai ser feito — e é sobre o
efeito que a regra fala.

---

## 6. Consequências e dívida declarada

1. **Guarda de cobertura de porta.** Precisa existir guarda determinística que
   falhe quando uma porta de efeito não verifique decisão. Sem ela, "toda porta
   verifica" é afirmação, não fato. A lista da §2.2 é a fonte.
2. **Guarda de época.** Precisa existir guarda que falhe quando uma tabela
   referenciada pelo PDP não tenha gatilho de época. Enquanto não existir, a
   lista da `035` é manual.
3. **Guarda de `context_requirement`.** Capacidade nova sem o campo deve quebrar
   o registro, do mesmo modo que o teto de efeito já quebra.
4. **Cache de decisão não entra agora.** A época existe; o cache espera carga
   real (~550/s no pico não justifica ainda). Cache construído no escuro fixa a
   chave errada.
5. **Contexto com escopo de execução.** Montar uma vez por run e reusar nos nós
   que declararam a mesma necessidade — é desenho, não otimização.

---

## 7. Critérios de aceite

| ID | Critério |
|---|---|
| PDP-001 | Existe exatamente uma implementação de decisão de permissão em `src/`; guarda falha se aparecer outra |
| PDP-002 | Toda porta da §2.2 recusa ação sem decisão assinada válida — teste negativo por porta, não genérico |
| PDP-003 | Verificação de decisão no PEP é local, sem I/O de rede |
| PDP-004 | Decisão expirada, de época divergente ou com efeito não coberto é recusada |
| PDP-005 | Nenhuma saída de modelo alcança o roteamento de etapa de governança — verificável por revisão de caminho |
| PDP-006 | Capacidade sem `context_requirement` não registra |
| PDP-007 | Recibo por ação; toda negação e todo efeito irreversível em linha própria |
| PDP-008 | Toda negação exposta ao usuário tem motivo e caminho de saída — verificado na revisão de UI |
| PDP-009 | Regra simbólica só produz veredito através do PDP; nenhum engine emite `permit` por conta própria |
| PDP-010 | Existe **um** emissor de decisão (o PEP de ingresso); nenhuma outra porta consulta o PDP por requisição |
| PDP-011 | `expira_em` vem de `RevocationConfig.staleness_window`, fonte única; o emissor recusa validade maior |
| PDP-012 | Ação restrita nunca é coberta por decisão assinada — recusa na **emissão**, com teste do caminho |
| PDP-013 | Todo verificador de documento assinado confere `typ` primeiro; o teste exige que o motivo da recusa **seja** o `typ` |
| PDP-014 | A verificação não faz I/O — provado por teste que substitui o socket por função que estoura |

---

## 8. Convenção operacional entre sessões

Duas sessões trabalhando na mesma árvore colidem em numeração de migração, e
`dbmate up` aplica **tudo** que estiver pendente — inclusive arquivo alheio ainda
não revisado. Aconteceu em 2026-09-11.

1. Antes de escrever migração: `ls migrations/core_identity | tail -1`, **criar o
   arquivo imediatamente** para reservar o número, e anunciar o número.
2. **Sessão não aplica migração que não escreveu.** Migração alheia pendente vai
   para o operador, nunca para o `up`.
3. Bloco `migrate:down` só de comentário é defeito: `dbmate down` executa zero
   statements e **reporta sucesso**, deixando quem reverteu convencido de que
   reverteu. Use `RAISE EXCEPTION` quando a reversão automática for proibida.
