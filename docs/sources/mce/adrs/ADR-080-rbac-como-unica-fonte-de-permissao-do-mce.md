# ADR-080 — RBAC como única fonte de permissão do MCE, e toda permissão configurável

**Status:** Aceito
**Data:** 2026-09-08
**Decisor:** operador (William Duarte)
**Natureza:** **REGRA CANÔNICA.** Vincula todo módulo do MCE, existente e
futuro, sem exceção implícita.
**Relação com outras ADRs:** aprofunda o Princípio 3 da ADR-076 e o
formaliza; consome o vocabulário canônico da ADR-078.

---

## 0. Sumário normativo (a regra, sem rodeios)

1. **RBAC é o único modelo de permissão do MCE.** Nenhum módulo define,
   interpreta ou aplica permissão por conta própria.
2. **Toda permissão é CONFIGURÁVEL, por tenant, como DADO.** Nunca como
   constante de código, literal em `if`, ordenação implícita ou default de
   linguagem.
3. **O modelo RBAC completo é obrigatório**: usuários, papéis, permissões e as
   **duas** atribuições — usuário→papel e **papel→permissão**. Um modelo sem a
   segunda atribuição não é RBAC; é uma lista de nomes.
4. **O PDP é o único ponto de decisão.** Ele decide lendo configuração do
   banco, não constante compilada.
5. **Nenhum vocabulário paralelo de papel existe.** Vocabulário de origem
   externa é traduzido na fronteira (ADR-078) e nunca replicado.

Esta ADR não descreve o sistema como ele está hoje. Ela descreve a regra que o
sistema deve satisfazer, e a §3 registra honestamente a distância entre as
duas.

---

## 1. Contexto

A ADR-076 estabeleceu, no Princípio 3, que:

> *"Nenhum módulo implementa lógica de permissão própria. Tudo passa pelo PDP."*
> *"A matriz papel × ação × recurso é definida centralmente, uma vez — não
> replicada por módulo."*

Isso está correto e continua valendo. Mas duas coisas ficaram de fora, e a
migração real do AKL provou que a ausência delas tem consequência prática:

**A palavra "configurável" não aparece uma única vez na ADR-076.** "Definida
centralmente" e "configurável" não são a mesma coisa: a matriz atual é central
**e imutável** — um dicionário Python. Dois tenants não conseguem ter
semânticas diferentes para o mesmo papel, e mudar o que um papel concede exige
deploy.

**O modelo RBAC entregue está estruturalmente incompleto.** O schema tem
`principals`, `roles`, `scopes` e `principal_grants`, mas **não existe tabela
ligando papel a permissão**. Sem ela, `roles` e `scopes` são duas listas que
nunca se encontram, e o banco é incapaz de responder "o que este papel
concede". Foi exatamente por isso que o PDP caiu num dicionário fixo: não havia
alternativa com o schema que ele recebeu.

A questão apareceu por uma via concreta: ao migrar o AKL, o papel legado
`externo` não tinha tradução canônica, e a decisão estava prestes a ser
congelada por decreto numa ADR — quando o desenho já previa que isso fosse
dado.

---

## 2. Decisão, em detalhe

### 2.1 O modelo obrigatório

Todo controle de acesso no MCE segue o RBAC padrão, com estes cinco elementos.
Nenhum é opcional:

| Elemento | Significado | Onde vive |
|---|---|---|
| **Principal** | quem age (humano, serviço, agente) | `principals` |
| **Papel** | nome que agrupa permissões, **por tenant** | `roles` |
| **Permissão** | o que pode ser feito, **por tenant** | `scopes` |
| **UA** — atribuição usuário→papel | quem tem qual papel | `principal_grants` |
| **PA** — atribuição papel→permissão | o que cada papel concede | `role_scopes` (migração 010, 2026-09-08) |

A ausência da atribuição PA era o defeito estrutural que esta ADR fecha. Um
sistema com papéis e permissões mas sem o vínculo entre eles **não implementa
RBAC**, independentemente de como se chame.

**Fechado em 2026-09-08.** A migração 010 criou `role_scopes` (com RLS e FORCE,
como toda tabela escopada a tenant) e `role_scope_audit` (critério 4 da §2.2).
`ops/seed_role_permissions.py` semeou o valor histórico de
`ROLE_PERMISSION_MATRIX` sob a exceção da §2.4, preservando comportamento: o
sistema decide hoje o que decidia ontem, e a diferença é que agora dá para
mudar sem deploy.

Os cinco critérios da §2.2 estão provados contra o banco real em
`tests/test_core_identity_role_scopes_live.py`, um teste por critério. O
critério 2 ("sem reinício de processo") é provado do jeito único que vale:
o **mesmo** objeto PDP, no **mesmo** processo, decide diferente depois que uma
linha sai da tabela. Verificado que não é vacuoso — introduzir um cache de
processo em `DatabaseRolePermissions` faz o teste falhar.

### 2.2 Configurável significa isto, exatamente

Uma permissão é considerada configurável quando **todas** as condições valem:

1. Vive em tabela, com escopo de tenant e RLS, como qualquer outro dado.
2. Pode ser alterada **sem deploy, sem reinício de processo e sem edição de
   arquivo**.
3. Dois tenants podem ter valores diferentes ao mesmo tempo, sem que um
   enxergue o do outro.
4. A alteração é auditável: quem mudou, quando, de quê para quê.
5. A alteração passa pelo mesmo PDP — configurar permissão é, ela própria, uma
   ação que exige permissão.

Não é configurável, e portanto **viola esta ADR**:

- constante de módulo (`ROLE_PERMISSION_MATRIX = {...}`)
- literal em condicional (`if user.role == 'admin'`)
- ordenação implícita de privilégio (`{"externo": 0, "leitor": 1, ...}`)
- tupla de papéis válidos em código (`ROLES = ("admin", "gestor", ...)`)
- valor em arquivo de configuração versionado, se mudá-lo exigir deploy
- `CHECK` de banco enumerando papéis (congela vocabulário no schema)

### 2.3 Onde a configuração é editada

**No Admin Console**, superfície do próprio Core. Não no módulo consumidor.

Um módulo pode **exibir** papéis e **atribuí-los** a usuários. Ele **não pode**
definir o que um papel concede. A distinção é o que impede um segundo ponto de
decisão de nascer: se o AKL definisse a semântica dos seus papéis, ele seria um
PDP paralelo, exatamente o que o Princípio 3 proíbe.

### 2.4 Migração histórica é a única exceção, e é limitada

Traduzir dado histórico (`gestor` → `editor`) é feito por **mapa fixo em
código**, versionado, na migração. Isso é deliberado e **não** viola a §2.2:
o resultado de uma migração não pode depender de configuração em runtime, ou
reexecutá-la produziria resultado diferente.

A exceção é estritamente limitada ao **momento da migração**. A semântica
corrente — o que um papel concede a partir de agora — é sempre configuração.

### 2.5 Papel sem permissão é válido e é a representação canônica de "sem acesso"

Um papel ao qual nenhuma permissão foi atribuída é legítimo, e é como o modelo
representa "autenticado, sem permissão positiva". Não se inventa papel especial
para isso, nem se mapeia para o papel de menor privilégio existente — mapear
`externo` para `viewer` concederia leitura a quem não tinha, o que é escalada
de privilégio disfarçada de migração.

### 2.6 O que o PDP deve fazer

O PDP resolve a decisão lendo `roles`, `scopes` e a atribuição PA **do banco**,
sob a RLS do tenant corrente. Não consulta constante de código.

Quando a configuração está indisponível, vale a ADR-068 reconciliada pela
ADR-076: cai no baseline local restritivo. **Degradar nunca concede.** Na
dúvida, `deny` (MC-CID-005).

---

## 3. Estado real hoje — a distância entre a regra e o código

Registrado com evidência, e não como estimativa. Esta ADR nasce descrevendo um
sistema que **ainda não a satisfaz**, e isso é deliberado: uma ADR que fingisse
conformidade seria pior que nenhuma.

**Medição:** `ops/audit_three_principles.py` acusa **71** ocorrências de
`AUTHORIZATION_OUTSIDE_PDP` em `src/` (2026-09-08).

**Sete vocabulários paralelos de papel coexistiam quando esta ADR foi escrita.
Um caiu em 2026-09-08; seis seguem abertos:**

| # | Onde | O quê |
|---|---|---|
| 1 | ~~`core_identity/pdp.py:17`~~ | ~~`ROLE_PERMISSION_MATRIX`~~ — **RESOLVIDA 2026-09-08**: virou `role_scopes`; o PDP consulta `RolePermissionSource` e seu default passou a ser `DenyAllPermissions` |
| 2 | `doc-deep-reader/user_store.py:23` | `ROLES = ("admin","gestor","analista","leitor","externo")` |
| 3 | `doc-deep-reader/web_server.py:643` | `_ROLE_ORDER = {"externo":0,...,"admin":4}` — hierarquia numérica própria |
| 4 | `migrations/.../007:55` | `platform_grants_role_check` — `platform_owner`/`platform_operator`, que a matriz do PDP desconhece |
| 5 | `migrations/.../006` | `is_owner BOOLEAN` em `principals` — atributo com cheiro de permissão que o PDP ignora; hoje "dono" não concede nada |
| 6 | `doc-deep-reader/collection_store.py:442` | `_FULL_ACCESS_ROLES = {"admin","gestor"}` — módulo decidindo quem tem acesso total |
| 7 | `doc-deep-reader/web_server.py` | `_ROLE_MAX_SECURITY_LEVEL` — mapeia papel para nível máximo de confidencialidade legível; é decisão de permissão sobre dado sigiloso, fora do PDP |

**Nota de método (2026-09-08):** as entradas 6 e 7 **não** vieram desta
inspeção manual — foram achadas pela guarda `ops/audit_rbac_single_source.py`
quando ela foi construída. A lista original desta seção dizia cinco e eram
sete. Isso é, por si só, a justificativa da §6: inspeção humana de um
codebase deste tamanho não enumera violação de forma confiável, e uma ADR que
dependa dela nasce incompleta.

**Decisão de permissão fora do PDP, confirmada:**
`core_identity/../retrieval.py:63,107` — `allowed_scopes` e o filtro que compara
`item.scope`/`item.access_policy` decidem acesso sem passar pelo PDP.

**Lacuna estrutural — FECHADA em 2026-09-08.** `role_scopes` existe, e o banco
responde o que um papel concede. Restam **seis** dos sete vocabulários, todos
fora do `mind-cortex-core`; a guarda `ops/audit_rbac_single_source.py` os mantém
registrados em modo ratchet.

**Achado colateral, e o mais grave desta entrega:** o default de
`PolicyDecisionPoint()` **concedia acesso real**. Quem construísse um PDP sem
argumento ganhava a matriz embutida e um sistema que autoriza — o oposto de
fail-closed (MC-CID-005), num objeto cujo nome promete decisão de política.
Hoje o default é `DenyAllPermissions`: esquecer de injetar a fonte nega.

---

## 4. Consequências

**Aceitas:**

- O PDP deixa de ser puro e passa a depender de leitura de banco. Isso tem
  custo de latência e exige cache com invalidação — e ambos são preferíveis a
  um sistema de autorização que só muda com deploy.
- Configuração errada passa a ser um vetor real. Por isso a §2.2 exige que
  alterar permissão seja auditável e ela própria sujeita a permissão.
- Os sete vocabulários da §3 precisam ser eliminados um a um. Nenhum some
  sozinho.

**Rejeitadas, e por quê:**

- **Manter a matriz em código "por simplicidade".** Simples para quem escreve,
  não para quem opera: exige deploy para trocar o que um papel concede, e
  impossibilita tenants com semânticas diferentes — que é requisito de produto
  multi-tenant, não refinamento.
- **Deixar cada módulo definir seus papéis, com o Core apenas autenticando.**
  Produz N pontos de decisão, e "o que este papel permite" deixa de ter
  resposta única. É o estado atual, e é o que esta ADR corrige.
- **Adotar ABAC puro no lugar de RBAC.** Rejeitado por já haver ABAC no modelo
  como refinamento (`constraint_json`, MC-CID-011) que só ESTREITA dentro do
  papel. Trocar a base por ABAC descartaria o RBAC entregue e exigiria
  reescrever toda decisão existente.

---

## 5. Mandato prospectivo (mesmo formato da ADR-068 e ADR-076)

Todo design doc, ADR ou item de backlog que introduza capacidade nova no MCE
**DEVE** conter uma seção *"Conformidade com a ADR-080"* respondendo,
explicitamente:

1. Que permissões esta capacidade introduz?
2. Elas são configuráveis conforme os cinco critérios da §2.2? Se não, por quê,
   e com que prazo?
3. A decisão passa pelo PDP? Se existe qualquer caminho que decida sem ele,
   ele está declarado e justificado?
4. Foi introduzido algum vocabulário de papel novo? Se sim, isso exige ADR
   própria (ADR-078).

Isenção é possível, mas **nunca implícita**: precisa ser escrita, justificada e
datada. Ausência da seção é entrega incompleta, não conformidade presumida.

---

## 6. Verificação determinística obrigatória

Precedente: `ops/audit_llm_ir_bypass.py`, `ops/audit_three_principles.py` e
`ops/audit_schema_matches_plan.py` — *"sem guarda, a ADR é norma escrita, não
verificável"*.

A conformidade com esta ADR é verificada por guarda automática que checa,
mecanicamente:

1. Nenhuma constante de módulo mapeia papel para permissão fora da
   configuração.
2. Nenhum vocabulário de papel existe fora de `roles`, incluindo `CHECK` de
   banco que enumere papéis.
3. Nenhuma decisão de autorização acontece fora do PDP (já coberto por
   `audit_three_principles.py`).
4. A atribuição PA existe e o PDP a consulta.

Falso positivo é allowlistado **inline, com razão específica e datada** — nunca
com `ignore` genérico, pelo mesmo critério que `audit_three_principles.py` já
impõe.

---

## 7. Conformidade com os 3 princípios (ADR-076)

- **Multi-tenancy:** `roles`, `scopes` e a atribuição PA são todas escopadas
  por tenant, com RLS. Um tenant nunca vê nem herda a configuração de
  permissão de outro.
- **Zero trust:** a configuração não afrouxa o deny-by-default. Papel sem
  permissão atribuída não concede nada, e a ausência de configuração é `deny`,
  jamais `allow` por omissão.
- **RBAC:** esta ADR **é** o Princípio 3 levado à sua forma completa. O
  princípio dizia "matriz definida centralmente"; esta ADR acrescenta que a
  matriz é **dado configurável por tenant**, e que o modelo exige a atribuição
  papel→permissão sem a qual não há RBAC.
