# GenCorpChat (nome canônico: Gen-MindChat)

**Nome canônico:** Gen-MindChat (`GenMCE/GLOSSARIO-CANONICO.md`, seção A). O diretório e o repositório continuam se chamando `GenCorpChat`; é dívida de nomenclatura, não divergência de arquitetura — o owner renomeia quando decidir. Este documento usa "GenCorpChat" por ser o nome do repositório, com "Gen-MindChat" entre parênteses na primeira ocorrência de cada seção relevante.

## Estado real em 2026-11-19

Este documento foi escrito assumindo que o primeiro commit era só documentação. Isso deixou de ser verdade: existe implementação real, homologada, na branch local `feature/gencorpchat-v0.1.0` (ponta `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`), **nunca enviada a nenhum remoto** — ponto único de falha, só em disco. A branch `main` deste repositório continua só documental.

O que a branch `feature/gencorpchat-v0.1.0` contém, medido nesta sessão (10 testes reproduzidos, `python3 -m pytest -q` → `10 passed`): um host WSGI fino (`gencorpchat/http.py`) que valida método/path/content-type/request-id/tamanho de corpo, normaliza headers de transporte para o resolver de tenant do GenCore, e delega a um endpoint já composto (GenAKLmm `ContextBroker` + `GenLLMGwyClient`) sem decidir nada sozinho; e um shell HTML local (`gencorpchat/frontend.py`) que posta em `/api/mind-chat` e renderiza resposta e citações só por `textContent` (nunca `innerHTML`). Homologado em `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`. Isso é a fatia **GCC-P01** da especificação (`docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`): recuperação governada + resposta com citações. Nada de JIT, 4 fontes, HITL ou persistência de volta existe ainda.

## Problem and objective

O GenCorpChat (Gen-MindChat) é um agente autônomo de **KMS orientado por IA**: não é só chat. Distribui conhecimento corporativo governado Just-In-Time (JIT) no momento da tarefa, e — quando a memória não tem a resposta — cria conhecimento novo a partir de quatro fontes externas, valida com Human-in-the-Loop (HITL) e persiste de volta no GenAKLmm. Esta definição amplia a anterior ("conversação corporativa contextualizada") com a visão do documento `docs/sources/genaklmm-corpchat-decisions-v3/` (seções 15–20, 26–31), adotada conforme [`DP-001`](docs/decisoes/DP-001-adocao-parcial-documento-v3.md).

## Audience and roles

- Pessoas usuárias que precisam consultar, revisar e reutilizar conhecimento corporativo durante uma tarefa (preparar proposta, responder cliente, analisar contrato).
- Validadores humanos (HITL) que aprovam, corrigem, rejeitam ou classificam conhecimento novo antes de ele persistir.
- Curadores ou proprietários de conhecimento que validam, corrigem, promovem e retiram conteúdo no GenAKLmm.
- Administradores responsáveis por organizações, papéis, permissões e políticas (GenCore).
- Operadores responsáveis por saúde, evidências, falhas e continuidade.
- Agentes e módulos autorizados que consomem o conhecimento criado pelo GenCorpChat por contratos governados (inclusive GenDecisions, fora do escopo deste repositório).

## Composição e dependências (invariante)

Conforme [`DP-003`](docs/decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md), o Gen-MindChat **não tem produto ou preço próprio**: existe só como módulo de uso dentro de pacotes comerciais já definidos em `GenMCE/COMPOSICAO-CANONICA.md` (GenMCE módulos #1/#4, "Serviço de Chat Corporativo de IA MindChat", "Serviço de KMS").

As únicas dependências diretas previstas continuam:

| Módulo | Papel |
|---|---|
| **GenCore** | Núcleo, identidade, tenancy, autorização e efeitos governados |
| **GenLLMGwy** | Único caminho para qualquer chamada de modelo (LLM, MicroLLM) |
| **GenAKLmm** | Memória corporativa: recuperação governada, ingestão, grafo, proveniência; destino da persistência de volta |

O MCE, seus módulos, Event Fabric, RabbitMQ e Redis **não** são dependências deste produto neste repositório. `GenMCE/COMPOSICAO-CANONICA.md` seção 7, ponto 6, já registra esta divergência (Event Fabric "sempre presente" na composição canônica vs. proibido aqui) como pendência a reconciliar pelo owner; este documento não a resolve por conta própria.

## Capacidades e fases

A especificação cobre o produto inteiro ([`DP-002`](docs/decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md)); a construção é fatiada. Ver roadmap completo em `docs/architecture.md`.

| Fase | Capacidade | Estado em 2026-11-19 |
|---|---|---|
| GCC-P01 | Recuperação governada + resposta com citações | **Construído e homologado**, não publicado (branch local) |
| GCC-P02 | KMS JIT: entrega proativa ao abrir tarefa (ticket, contrato, reunião) | Não especificado em detalhe; ver roteiro em `docs/specs/gencorpchat.md` |
| GCC-P03 | 4 fontes de informação nova (Internet, LLM/MicroLLM via GenLLMGwy, Integration APIs, Agent Crawlers) | Não especificado |
| GCC-P04 | HITL e persistência de volta no GenAKLmm | Não especificado |
| GCC-P05 | UI/UX completa (Mesa de Luz, multi-plataforma) | Não especificado; bloqueado por consulta a especialistas de UX/design system/acessibilidade |

## Out of scope

- MicroLLM Aluno (produto proposto pelo documento V3, não canônico — [`DP-001`](docs/decisoes/DP-001-adocao-parcial-documento-v3.md)). GenDecisions entrou na composição canônica do GenMCE como módulo de uso #9, standalone (`GenMCE/decisoes/DP-001-gendecisions-modulo-de-uso-9.md`, 2026-11-19, reconciliado com a [`DP-001`](docs/decisoes/DP-001-adocao-parcial-documento-v3.md) deste repositório); continua fora das dependências diretas e da composição do GenCorpChat.
- Produto ou precificação própria do Gen-MindChat fora dos pacotes comerciais existentes ([`DP-003`](docs/decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md)).
- Instalação de dependências, deploy e configuração de provedores reais.
- Reescrita ou modernização dos documentos-fonte do MCE ou do documento V3.
- Dependência do MCE, do seu Event Fabric, RabbitMQ, Redis ou de qualquer outro componente legado (pendência de reconciliação registrada, não resolvida aqui).

## Requirements

- As cópias de fonte (MCE e documento V3) permanecem byte a byte idênticas às origens, com manifesto de proveniência e SHA-256.
- Toda capacidade nova entra como pacote SpecDD (`docs/specs/packages/GCC-Pxx-*.md`), com requisitos verificáveis por comando, estados enumerados e rastreabilidade.
- Nenhuma credencial, dado privado ou saída de processo local entra no repositório.
- Nenhuma afirmação de "pronto" sem o comando ou teste que a comprova, reproduzido na sessão que a afirma.

## Acceptance criteria (produto, longo prazo — do documento V3, seções 18–20 e 30)

- Toda pergunta retorna citações válidas para chunks permitidos pelo clearance do usuário.
- Conhecimento novo só persiste no GenAKLmm após HITL e Govern, com proveniência externa marcada (`is_external`, `source_url`, validador).
- Nenhuma chamada de modelo ocorre fora do GenLLMGwy.
- Usuário sem clearance não recupera, infere nem vê prévia de chunk Restrito ou Regulado.

## Next delivery

Especificar GCC-P02 (KMS JIT) com consulta a `ux-designer` e ao estado real do GenAKLmm (maturidade do pipeline Ingest→Govern, condição que o próprio documento V3 declara para o JIT completo).

## Maintenance

Mudanças nas fontes (MCE ou documento V3) exigem nova captura, novo manifesto e novo registro de SHA/estado. Decisões derivadas sempre citam a DP ou ADR de origem.
