# ADR-088 — Citadel é autoridade de promoção, e a regra de empacotamento do que se pode vender

**Status:** aceito
**Data:** 2026-09-11
**Decisão do operador:** sessão de arquitetura de 2026-09-11
**Depende de:** [ADR-087](ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md) (um decisor, muitas portas)
**Reafirma e precisa:** [ADR-020](ADR-020-governed-multi-flywheel-architecture.md) (promoção governada) · `mind-cortex-core-v4-product-architecture.md` §14.3 e §21

---

## 1. Contexto

O operador propôs o Citadel *"sentado embaixo do gerador de contexto, para fazer
o papel do córtex pré-frontal no MCE"*, e perguntou se ele deveria ser **módulo
adicional cobrado** de quem contrata governança de nível enterprise.

Duas perguntas distintas, e elas se resolvem juntas.

A v4 §14.3 já dá ao Citadel dois papéis — UI de administração e **autoridade
única de promoção** dos candidatos do Flywheel Fabric — e registra a frase que
decide metade da questão comercial:

> *"A ausência da UI nunca remove enforcement do Core."*

---

## 2. Decisão — onde o Citadel fica

### 2.1 A metáfora está certa; a posição, não

Córtex pré-frontal faz duas coisas: **inibe o impulso** e decide **qual
comportamento aprendido vira hábito**. A segunda é exatamente a autoridade de
promoção que a v4 já lhe dá.

Mas **sob o gerador de contexto, na rota da requisição**, ela quebra em três
lugares:

- **vira segundo ponto de decisão** — a ADR-080 e a ADR-087 §R1 proíbem;
- **entra no caminho quente** — contradiz o requisito de que a montagem de
  contexto seja eficiente e escalável;
- **põe no caminho crítico justamente o que se pretende vender** — se a caixa é
  opcional e está na rota, o tenant que não comprou tem caminho de código
  diferente, e o caminho barato é o que ninguém testa.

O pré-frontal não inspeciona cada sinapse. Ele governa **o que se consolida**.

### 2.2 A divisão vinculante

| | Governa | Tempo | Onde |
|---|---|---|---|
| **PDP** | o que o sistema **faz** — ações | quente, por ação | CORE 1 |
| **Citadel** | o que o sistema **passa a considerar certo** — regras | frio, deliberado | acima do Flywheel |

**Citadel sai do caminho da requisição.** Ele recebe candidato versionado do
Flywheel e decide promoção: automaticamente quando o risco é baixo e a validação
determinística passa, com decisão humana quando não é. O que nunca varia é a
passagem pelo gate.

**O aprendizado nunca altera controle de produção diretamente** (ADR-020, e
"no self-modifying security controls in production"). O Flywheel produz
candidato; o Citadel promove; o PDP passa a decidir com a regra nova.

---

## 3. Decisão — o que se pode vender

### 3.1 A regra

> **Nunca venda um controle cuja ausência torne o sistema menos seguro.
> Venda o que permite ao cliente provar e afinar a segurança.**

Se dá para não comprar, não pode ser a defesa. Se é a defesa, não pode ser SKU.

### 3.2 O corte

Hoje "Citadel" empacota três coisas sob um nome só, e é por isso que a pergunta
comercial era difícil. Separadas:

| Camada | Onde vive | Vende? |
|---|---|---|
| **O portão** — autoridade de promoção, PDP, isolamento por linha, envelope, classificação, teto de efeito | Core | **Nunca.** É o produto |
| **A administração** — política, tenants, papéis, quotas, conectores, auditoria básica | Core | Incluído |
| **Profundidade de governança** | Módulo comercial | **Sim** |

**O que cabe honestamente no módulo comercial** — itens cuja ausência **não** abre
buraco, apenas deixa o cliente com menos prova e menos controle fino:

- segregação de funções e **duplo controle** na aprovação de promoção;
- fluxo de aprovação com papéis, delegação e trilha;
- **pacotes de conformidade** (ISO 42001, SOC 2, EU AI Act) — evidência montada,
  não controle novo;
- exportação para SIEM/GRC do cliente, retenção estendida, custódia de recibos;
- modelos de risco por domínio, canário e replay antes de promover;
- reconstrução de decisão em painel de incidente;
- política mais granular que o baseline (atributo, janela temporal, aprovação por
  valor).

O tenant do plano base continua com RBAC, isolamento por tenant, classificação,
redação, recibo e o mesmo PDP.

### 3.3 O risco que a regra evita

Vender o portão cria um problema que volta contra o fornecedor, não contra o
cliente: **a certificação do MCE passaria a depender do plano do tenant.** Na
auditoria não se poderia afirmar *"todo tenant tem aprovação governada de mudança
de política"* — apenas *"os que compraram têm"*, o que derruba a afirmação
inteira, inclusive para quem comprou.

Com o corte acima, a afirmação vale para 100% da base, e o que se cobra é a
**prova e o refinamento** dela.

---

## 4. Nome

`Citadel` passa a nomear **a autoridade** (Core, não vendável).

O módulo comercial recebe nome próprio — **Governance Assurance** — e entrega
evidência, fluxo de aprovação e granularidade, **nunca o gate**.

Sem essa separação, repete-se o defeito já pago duas vezes neste projeto com
"Orchestrator" e "Engineering Loop": um nome, três coisas, e o próximo agente
constrói a errada.

---

## 5. Regras vinculantes

**R1 — Citadel nunca decide ação.** Decide regra. Qualquer chamada ao Citadel no
caminho de uma requisição de usuário é defeito.

**R2 — Nenhum controle de segurança vira SKU.** A lista do §3.2, coluna "Core", é
fechada; mover qualquer item dela para o módulo comercial exige alterar esta ADR.

**R3 — O módulo comercial não pode ser pré-requisito de nenhum caminho de
execução.** Sua ausência muda o que o cliente **vê e prova**, nunca o que o
sistema **impede**.

**R4 — Um só caminho de código.** Não existe variante de execução por plano
contratado. O plano altera visibilidade, retenção e fluxo de aprovação; nunca
ramo de decisão.

---

## 6. Consequências

1. A v4 §14.3 precisa ganhar o terceiro papel por escrito — hoje descreve UI e
   autoridade de promoção, e "módulo comercial de governança" não está lá.
2. O plano de conclusão do Core mantém o Citadel fora até o Core fechar, e agora
   com o motivo preciso: ele governa promoção, e não há o que promover antes de
   existir aprendizado em produção.
3. `Governance Assurance` não entra em roadmap de engenharia até existir cliente
   que peça evidência — é embalagem de algo que já existe, não capacidade nova.

---

## 7. Critérios de aceite

| ID | Critério |
|---|---|
| CIT-001 | Nenhum caminho de requisição de usuário chama o Citadel — verificável por grep de import e por teste de caminho |
| CIT-002 | Todo candidato do Flywheel passa por promoção registrada; nenhum altera política, regra ou controle direto |
| CIT-003 | Não existe ramo de execução condicionado a plano contratado |
| CIT-004 | A ausência do módulo comercial não altera nenhuma decisão do PDP — teste com e sem, mesmo veredito |
