# ADR-000 — O que o MCE é: aberto na pergunta, fechado no efeito, medido no resultado

**Status:** aceito · **raiz** — premissa que as demais ADRs assumem
**Data:** 2026-09-22
**Decisão do operador:** posicionamento do produto, sessão de 22/09/2026
**Convenção declarada:** aqui `000` significa **raiz**, não *template*. É desvio consciente da convenção usual, em que o primeiro número costuma ser a meta-decisão de adotar ADRs. O número é conveniência de leitura — **a autoridade vem de ser citada como premissa**, não da ordenação.
**É premissa de:** [ADR-095](ADR-095-adocao-nao-exige-migracao-o-mce-governa-por-interposicao.md) · [ADR-096](ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md) · [ADR-097](ADR-097-quatro-posicionamentos-do-plano-de-dados-byoc-e-o-teto-de-residencia.md) · [ADR-083](ADR-083-mind-headless-saas-como-modulo-funcional-e-regras-vinculantes-prospectivas.md)

---

## 1. A tese

> O MCE entrega a uma empresa a capacidade de **endereçar qualquer desafio de
> negócio com IA**, de forma governada, e de **saber se funcionou**.

Três pernas:

**Aberto na pergunta · Fechado no efeito · Medido no resultado**

## 2. O que cada perna obriga, e o que exclui

| Perna | Obriga | Exclui |
|---|---|---|
| **Aberto na pergunta** | capacidade composta das portas que já existem; o cliente resolve o que precisar sem esperar uma vertical nossa | que a plataforma vire **catálogo de soluções** ou **consultoria** — entregar solução ponto a ponto é voltar ao que a ADR-095 recusa |
| **Fechado no efeito** | `default: nega`, teto de efeito, decisão assinada verificada localmente ([ADR-087](ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md)) | **"modo rápido sem governança"** e qualquer "edição comum vs. crítica" ([ADR-088](ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md) §R4, [ADR-097](ADR-097-quatro-posicionamentos-do-plano-de-dados-byoc-e-o-teto-de-residencia.md) R4) |
| **Medido no resultado** | registro de resultado completo — a ação, a crença que a sustentou, e o que aconteceu depois ([ADR-090](ADR-090-formacao-de-crenca-e-livre-e-continua-aplicacao-e-governada.md)) | **métrica de vaidade** — chamadas, tokens, usuários ativos. **Uso não é retorno** |

**R1 — "O que quiser" é sobre o espaço de PROBLEMAS, nunca sobre o espaço de
AÇÕES.** O cliente endereça qualquer desafio; o que ele não faz é agir fora do
teto. Sem esta regra, a raiz vira a citação usada para afrouxar um teto — e ganha,
porque é a fundação.

**R2 — Quando as três pernas colidirem, a ordem é fixa:**

> **fechado no efeito** > **medido no resultado** > **aberto na pergunta**

Governança nunca cede para medir; medição nunca cede para habilitar. É a
[ADR-091](ADR-091-governanca-operacional-degrada-capacidade-nunca-governanca.md)
aplicada à fundação: *degrada capacidade, nunca governança.* A colisão é real —
medir retorno pede dado, e fechar o efeito limita dado.

## 3. Silo é DESINTEGRAÇÃO, não imaturidade

A correção que organiza o resto. São **dois eixos**, e colapsá-los produz a tese
errada de que o MCE combate experimentos:

| | **Integrado ao MCE** | **Fora** |
|---|---|---|
| **valor ainda não provado** | **POC saudável** — governada, medida, com evidência para matar ou promover | **silo** |
| **valor medido** | **Solução** | **silo** — funciona, e ninguém governa nem consegue atribuir o valor |

**R3 — A coluna de fora é sempre silo, independente de funcionar.** Uma iniciativa
que dá certo e vive fora continua sendo passivo: não se governa, e o valor dela não
é atribuível a ninguém.

**R4 — O MCE não combate POCs; ele acaba com silos, e acaba integrando, nunca
proibindo.** POC integrada é coisa boa: experimento com evidência. O que o cliente
ganha, e não tem hoje, é **permissão para matar o que não funciona — com número, em
vez de política interna**.

**R5 — Inventariar não é integrar.** O silo termina no **grau 1 (Governada)** da
ADR-096, não no grau 0. O grau 0 tira a **invisibilidade** — passa a existir no
mapa — e é a porta de entrada sem risco; mas sem recibo, teto, classificação e
custo contabilizado, a iniciativa continua sendo silo. **Um silo conhecido ainda é
silo.**

## 4. POC e Solução são ESTADOS, com critério

**R6 — "POC" e "Solução" deixam de ser palavras de apresentação e passam a ser
status com regra de transição:**

| Estado | Definição |
|---|---|
| **POC** | iniciativa cujo valor ainda **não foi medido** |
| **Solução** | o que uma POC vira quando é **governada** e passa a **criar valor medido** |

A transição é **promoção por evidência**, e o caminho de volta existe: Solução cujo
valor deixa de se sustentar volta a ser POC, ou é encerrada. Status que só sobe é
rótulo, não medida.

## 5. Pay-Back por unidade — ToC e RoI

**R7 — Todo agente, funcionalidade e serviço carrega o próprio cálculo de
pay-back**, composto de **ToC (Custo Total)** e **RoI**. Serviço sem cálculo não se
promove a Solução.

Isto muda o que "medido no resultado" significa: não se mede a plataforma, medem-se
**as peças** dela. Uma plataforma com retorno positivo e três agentes negativos
escondidos na média não informa nada a quem decide.

**R8 — O pay-back é definido CASO A CASO, contra os objetivos declarados de cada
agente ou solução implantada.** Não há fórmula única, e não deve haver: o retorno
de um agente que reduz retrabalho não se mede como o de um que encurta prazo.

Isto se apoia em mecanismo que já existe: a
[ADR-090](ADR-090-formacao-de-crenca-e-livre-e-continua-aplicacao-e-governada.md)
§2.2 já estabelece que **o objetivo do domínio é escolhido de um catálogo declarado
pelo MCE** — o cliente escolhe, não redige. O pay-back mede contra **esse** objetivo
declarado, e é por isso que ele pode ser por caso sem virar arbitrário.

**R9 — Desfecho ausente nunca vira "deu certo".** A ADR-090 já nomeou a parte
difícil — capturar desfecho de ação **sem resultado observável** — e as três saídas
honestas: um substituto **declarado como substituto**, um prazo após o qual "nada
aconteceu" **é** o desfecho, ou a ação marcada **não avaliável**.

## 5-bis. O MCE é genérico — o ativo corporativo nasce do uso

**R-A1 — O MCE declara os domínios da JORNADA, não os domínios de NEGÓCIO.** Os
onze domínios do produto — Fundação, Chegada, Acervo, Contexto, Inteligência,
Ação, Governança, Prova, Aprendizado, Valor, Operação — descrevem a jornada de
adotar IA governada. **Jurídico, energia, financeiro, RH não estão aqui**, e não
devem estar: eles nascem **do uso**, à medida que o cliente implanta soluções
sobre a plataforma genérica.

Mesmo conceito que o GenCore usa para os seus dez: domínio é **etapa da jornada**,
não taxonomia de propriedade. *"De quem é a peça"* é outra pergunta, e tem eixo
próprio.

**R-A2 — O acúmulo é o ativo, e o acúmulo é o que o silo impede.** Cada solução
implantada percorre a jornada que **já existe** e deixa atrás de si acervo, regra
promovida e evidência de valor. É a soma disso — não cada solução isolada — que
constitui o **ativo corporativo de IA**.

> **Trinta POCs em silo são trinta fundações, trinta acervos, e zero acervo.**

**R-A3 — O custo do silo não é a POC; é a REPETIÇÃO.** Iniciativa individual
entrega resultado e **não deixa plataforma** — a próxima recomeça do zero, paga de
novo a fundação, o acervo e a governança, e o valor que ela gerou não é somável ao
das outras. Integrada, a mesma POC percorre a jornada existente, acrescenta ao
acervo comum e **continua sendo experimento — deixa de ser silo** (§3).

**R-A4 — Genérico não é vazio.** A plataforma não é neutra: ela chega com a
jornada inteira construída e governada. O que ela não traz é o **assunto** do
cliente — e é justamente por não trazer que serve a qualquer um deles sem virar
vertical (§2, *aberto na pergunta*).

---

## 6. O limite que esta ADR fecha na fundação

**R10 — "O que funciona para o seu negócio" é POR TENANT.** Nunca significa "o que
funciona na nossa base de clientes" sem autorização explícita daquele tenant
([ADR-090](ADR-090-formacao-de-crenca-e-livre-e-continua-aplicacao-e-governada.md)
R5 — calibração com dados exclusivamente do tenant;
[ADR-097](ADR-097-quatro-posicionamentos-do-plano-de-dados-byoc-e-o-teto-de-residencia.md)
R9 — no enclave o aprendizado não sai).

É a tentação comercial mais previsível que este posicionamento cria: a plataforma
vai acumular exatamente o dado que torna o *benchmark* entre clientes tentador. A
fundação é o lugar de fechá-la, antes de haver pressão.

## 7. Os cinco testes de foco

O que torna esta ADR operável em vez de decorativa. Toda proposta de trabalho passa
por eles:

| Teste | Pergunta | Reprova quando |
|---|---|---|
| **Plataforma** | é capacidade composta das portas, ou solução para um cliente? | é vertical nova |
| **Teto** | o efeito segue limitado pela decisão assinada? | pede exceção de governança |
| **Retorno** | como saberemos se funcionou, contra qual objetivo declarado? | a resposta é "uso" |
| **Tenant** | o aprendizado fica no tenant? | precisa cruzar clientes sem autorização |
| **Evidência** | **isto sobreviveria a uma investigação de incidente?** | o rastro não existe |

## 8. O que o MCE não é

Não é um chat — o Chat Corporativo é **opcional**, e governar bem os chats de
terceiro compete com ele de propósito ([ADR-096](ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md) §6).
Não é catálogo de soluções. Não é consultoria. Não é *wrapper* de modelo. Não exige
migração ([ADR-095](ADR-095-adocao-nao-exige-migracao-o-mce-governa-por-interposicao.md)).

**Missão crítica é critério de desenho, não recorte de mercado** — decisão do
operador: ser missão crítica é carro-chefe de credibilidade e não define mercado
exclusivo.

## 9. O que sustenta a tese hoje, e o que falta

Medido em 22/09:

| Peça | Papel no pay-back | Estado |
|---|---|---|
| Ledger & Recibos | o rastro de toda decisão e todo efeito | ✅ construído |
| Flywheel Engine | aprende pelo fato consumado | ✅ construído |
| Registro de resultado (ADR-090) | o lado do **valor** | decidido, completo no MVP |
| **FinOps · Billing · Licenças** | o lado do **custo** | ❌ a construir |
| **Custo de token medido pelo LLM Gateway** | insumo do ToC | ❌ a construir |

**R11 — O lado do custo vem DEPOIS da base de gestão e controle estar desenhada** —
decisão do operador. Não é dívida esquecida: é sequenciamento. O `ToC` só fecha
quando o FinOps existir, inclusive a medição de custo de token pelo LLM Gateway.

**R12 — Até lá, nenhum pay-back é publicável como número fechado.** Pode-se medir o
lado do valor e declarar o custo como pendente; o que não se pode é apresentar
razão incompleta como se fosse completa.

## 10. Como esta ADR muda

**R13 — Só por ADR nova que a supersede, com o texto anterior preservado. Nunca por
edição no lugar.**

Posicionamento é o documento que **mais tenta ser editado em silêncio**, porque
parece texto de apresentação. É o que menos pode: tudo se apoia nele. Se a tese
mudar sem rastro, ninguém saberá quando mudou — e as ADRs que a citam passarão a
citar algo que não foi decidido.

## 11. Critérios verificáveis

| ID | Critério |
|---|---|
| `MCE-001` | Nenhuma entrega é vertical nova; toda capacidade compõe portas existentes |
| `MCE-002` | Nenhum caminho oferece efeito sem decisão assinada, em nenhum posicionamento |
| `MCE-003` | Todo agente, funcionalidade e serviço tem cálculo de pay-back declarado |
| `MCE-004` | Nenhum serviço é promovido a Solução sem valor medido |
| `MCE-005` | O pay-back é medido contra objetivo declarado do catálogo, por caso |
| `MCE-006` | Desfecho ausente nunca é registrado como sucesso |
| `MCE-007` | Nenhuma avaliação cruza dados entre tenants sem autorização explícita |
| `MCE-008` | Iniciativa em grau 0 é reportada como silo conhecido, nunca como integrada |
| `MCE-009` | Nenhum pay-back é publicado como número fechado enquanto o ToC não fechar |
| `MCE-010` | Métrica de uso nunca é apresentada como prova de retorno |
| `MCE-011` | Nenhum domínio de NEGÓCIO do cliente entra na lista de domínios do produto |
| `MCE-012` | Toda solução implantada deixa acervo, regra ou evidência — entrega que não acumula é sinal de silo |
