# ADR-033 - On-Premises como Data Plane do Mind Workforce: documentos confidenciais e memória de agente confidencial, nunca o motor de orquestração

Status: aceito

Data: 2026-08-15

Módulo: Mind Workforce + AI KMS
Decorre de: `mind-elo2-consolidated-design.md` (§4 modelo de capacidade, §11 reuse
contract), discussão sobre custo/arquitetura do barramento de eventos que levantou a
pergunta de escopo do tier On-Premises.
Relaciona-se com: V4 §15 (Local DataPlane On-Premises), [ADR-026](ADR-026-estrategia-de-unseal-do-secret-broker-por-tier.md)/
[ADR-027](ADR-027-topologia-de-instancias-do-secret-broker-e-modelo-de-rotacao.md)/
[ADR-030](ADR-030-transit-seal-centralizado-como-terceira-opcao-para-on-premises-conectado.md)
(mesmo padrão de topologia R+I e publish/pull, agora estendido além do segredo),
V4 §6.2 (residência), V4 §8.1 (RBAC/ABAC do Core), V4 §13.3 (canal de saída outbound-
only), ADR-020 (Governed Multi-Flywheel Architecture).

## Contexto

A V4 §15 já nomeia a oferta como **"Local DataPlane** On-Premises" — o próprio nome
sugeria que o tier é escopo de **dado**, não de **execução**, mas isso nunca tinha sido
confirmado explicitamente para o Mind Workforce/ELO2. A pergunta do operador — "o tier
on-premises é só data plane, não precisamos reproduzir o engine de agentes, precisamos?"
— e a resposta sobre quais categorias de dado justificam isso levaram a fechar o escopo
aqui, generalizando o padrão publish/pull já estabelecido para o Secret Broker
(ADR-027) a duas categorias de dado que ainda não tinham instância on-premises própria.

## Decisão

1. **O tier On-Premises do Mind Workforce/ELO2 é estritamente Data Plane.** Nunca
   reproduz o motor de orquestração — LangGraph, compilador, ledger do Core, barramento
   de eventos (ADR-032) permanecem 100% no Managed Execution Plane, sem exceção.
2. **Duas categorias de dado, além do segredo já coberto pelo Secret Broker, ganham
   direito a instância on-premises:**
   - **Documentos classificados como confidenciais** (AKL) — mesma disciplina de
     residência que já motivou o Secret Broker: o cliente que trata dado de terceiro
     sensível (autos, contrato) quer o documento físico fora da infraestrutura do
     fornecedor.
   - **Sessões de memória de agente sobre assunto confidencial**, selecionáveis por
     **cargo e grupo** — não é um balde único "memória confidencial"; a visibilidade é
     filtrada por RBAC/ABAC do Core (V4 §8.1) no momento da recuperação, a mesma
     disciplina que já rege qualquer `ContextPack`.
3. **O Managed Execution Plane mantém um storage equivalente, multi-tenant, para as
   mesmas duas categorias.** O Data Plane On-Premises é um **nível adicional** de
   segurança para quem contrata — não a única forma de guardar dado confidencial.
   Cliente sem essa contratação usa o storage do plano gerenciado, isolado por
   namespace/tenant como qualquer outro dado do plano.
4. **Topologia segue o mesmo padrão R+I da ADR-027** (uma instância por fronteira de
   confiança/instalação contratada) — aplicado agora a estas duas categorias de dado,
   não só ao segredo. Mesma regra de zero replicação entre instâncias, mesmo modelo de
   publish/pull (o Core publica; agente local autenticado busca/deposita — nunca o Core
   escreve diretamente no ambiente do cliente).
5. **Um agente local fino de execução** — não o motor completo — é a única peça de
   *execução* que existe on-premises, e só para nós `tool`/`integration` que precisam
   alcançar sistema privado do cliente (ERP interno, API só reachable de dentro da rede
   dele). Recebe ordem de trabalho assinada pelo canal de saída já existente (V4 §13.3,
   outbound-only), executa só adaptador já admitido no catálogo de capability (mesma
   disciplina ELO-CAP do ELO1) — nunca comando arbitrário — e devolve receipt.

## Consequências

- Resolve, sem construir nada novo além do já decidido, a pergunta que motivou este
  ADR: não existe barramento de eventos on-premises (ADR-032) porque não existe motor
  rodando lá para precisar de um.
- Estende o padrão R+I e publish/pull da ADR-027 para além do Secret Broker — reforça a
  disciplina em vez de multiplicar modelos de topologia diferentes por categoria de
  dado.
- O agente local de execução (item 5) é peça nova, mas de escopo estrito: só adaptador
  admitido, nunca acesso geral à rede do cliente. Governança de admissão já existe
  (ELO-CAP do ELO1) — este ADR só estende onde o adaptador fisicamente executa.
- **Vulnerabilidade identificada e explicitamente não resolvida por este ADR:** quando
  um agente precisa **raciocinar sobre o conteúdo** confidencial (não só receber
  sucesso/falha de uma chamada), esse conteúdo tem que chegar onde o LLM roda — que é
  centralizado, por decisão do item 1. Isso recria, para o conteúdo, o mesmo problema que
  motivou a ADR-027 a proibir o Core de escrever no cofre do cliente: dado sensível
  saindo do ambiente dele para informar uma decisão de agente. Este ADR resolve **onde o
  dado fica em repouso**; não resolve **o que acontece quando um agente precisa
  processá-lo**. Registrado como decisão pendente #1, não uma falha deste desenho — é um
  limite explícito, não escondido.

## Alternativas rejeitadas

- **Reproduzir o motor de orquestração completo on-premises** (a leitura que a pergunta
  original testava): rejeitada — contradiz a própria oferta "Local **DataPlane**" e
  multiplicaria o custo/complexidade operacional por instalação sem necessidade, já que
  o problema real é onde o **dado** fica, não onde o **motor** roda.
- **Um único balde "memória confidencial" sem filtro por cargo/grupo**: rejeitada — não
  reflete a exigência real (seleção por cargo e grupo) e desperdiçaria o RBAC/ABAC que o
  Core já fornece.
- **Tratar o Data Plane On-Premises como a única forma de guardar dado confidencial**:
  rejeitada — o operador confirmou que o SaaS também mantém storage equivalente; o
  on-premises é opção adicional de segurança, não pré-requisito para tratar dado
  confidencial.

## Decisões pendentes

1. ~~A vulnerabilidade de conteúdo vs. execução centralizada~~ — **fechada em
   2026-08-15, [ADR-039](ADR-039-mitigacao-soberania-de-conteudo-redacao-mais-llm-gateway-replicavel.md).**
   Mitigação em duas camadas: redação/tokenização por padrão (resolve a maioria dos
   casos, zero infra nova) + LLM Gateway replicável on-premises só sob demanda real de
   cliente (mesmo padrão "um componente, N posicionamentos" do Secret Broker).
2. Se o mesmo mecanismo de classificação (confidencial + cargo/grupo) se estende a
   outras categorias de dado do Workforce além de documento e memória de agente (ex.:
   artefato de workflow, receipt detalhado) — não decidido aqui.

---

## Emenda vinculante — ADR-097 (13/09/2026)

Duas coisas mudam, e uma **não** muda.

**§5 está DEPRECIADO para enclave protegido por diodo.** O contrato desta ADR é
*"publish/pull — o Core publica; agente local autenticado **busca**/deposita"*.
**`Buscar` exige caminho de volta**, e diodo de dados bloqueia a entrada **em
hardware**, por construção física — não por regra. O contrato sobrevive a um
firewall; **não sobrevive a um diodo**. Ver [ADR-097](ADR-097-quatro-posicionamentos-do-plano-de-dados-byoc-e-o-teto-de-residencia.md) §5 R6–R7: nesse degrau
não há pull, o MCE lá dentro é autônomo, e política entra por bundle assinado.

Para o degrau de **plano de dados** — que é o que esta ADR decide — o publish/pull
continua válido e correto.

**O que NÃO muda:** *"nunca reproduz o motor de orquestração"* continua vinculante
**para o plano de dados**. O enclave autônomo da ADR-097 **não é** este degrau: é
instalação completa, topologia distinta, produto licenciado à parte (R8). Ler o
enclave como violação desta ADR é erro de leitura que esta nota existe para impedir.
