# Arquitetura documental

## Estado atual

Este repositório tem duas camadas de verdade:

- **Código real**, só na branch local `feature/gencorpchat-v0.1.0` (SHA `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`, nunca publicada): um host WSGI (`gencorpchat/http.py`) e um shell HTML (`gencorpchat/frontend.py`) que implementam GCC-P01 (recuperação governada + resposta com citações). Homologado em `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`; 10 testes reproduzidos nesta sessão.
- **Especificação documental**, na branch `main`: a organização da spec e a fronteira do GenCorpChat (Gen-MindChat) com os três módulos Gen previstos, mais o roteiro completo do produto (`docs/specs/gencorpchat.md` e `docs/specs/packages/`).

## Mapa de diretórios

```text
PRODUCT.md                              escopo e estado real do produto
README.md                               entrada do repositório
AGENTS.md / CLAUDE.md                   regras de trabalho
docs/decisoes/                          Registros de Decisão de Produto (DP-nnn)
docs/specs/gencorpchat.md               especificação-mãe e rastreabilidade
docs/specs/packages/                    pacotes SpecDD por capacidade (GCC-Pxx)
docs/sources/mce/                       fontes integrais do MCE original
docs/sources/genaklmm-corpchat-decisions-v3/  fonte do documento de visão KMS JIT
docs/superpowers/specs/                 desenho desta fundação (histórico)
docs/architecture.md                    este documento
docs/design.md                          direção de interface, ainda não implementada
docs/onboarding.md                      ordem de leitura e verificação
docs/quality.md                         checks documentais
docs/setup.md                           contexto, versões e evidências
docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md   homologação de GCC-P01 (SHA e1b1f62d...)
docs/status_identificacao_mind_chat_canonico.md  status de identificação como host canônico do Mind Chat
```

## Fronteiras

- **GenCorpChat (Gen-MindChat):** agente autônomo e KMS orientado por IA; só GCC-P01 implementado.
- **GenCore:** dependência direta prevista para identidade, tenancy, autorização e efeitos governados.
- **GenLLMGwy:** dependência direta prevista para toda chamada de modelo (LLM, MicroLLM); único caminho.
- **GenAKLmm:** dependência direta prevista para memória corporativa, recuperação governada e, a partir de GCC-P04, destino da persistência de volta via Ingest→Govern.
- **Fontes MCE e documento V3:** cópias integrais para referência de produto e decisões; não são código, biblioteca, serviço ou dependência de runtime.

## Arquitetura alvo (seis planos, adaptado da seção 5 do documento V3 ao escopo do GenCorpChat)

```text
GenCorpChat (Plano de Conhecimento em Uso)
    │
    ├── consome ── GenAKLmm (Plano de Memória)       recuperação governada, ingestão, grafo, proveniência
    ├── consome ── GenLLMGwy (Plano de Modelos)       roteamento, políticas, custo, segurança, avaliação
    ├── consome ── GenCore (identidade/efeitos)        PDP, decisão assinada, tenancy
    └── atravessado por ── Governança transversal      motor de regras, confidencialidade, auditoria (gates 1–3)
```

Toda leitura de chunk passa pelo gate de recuperação do GenAKLmm; toda chamada de modelo passa pelo GenLLMGwy; toda escrita de volta exige HITL e Govern. Nenhum serviço do GenCorpChat acessa banco de grafo ou vetorial diretamente.

Os contratos, protocolos e formas de autenticação entre esses módulos ainda não foram validados formalmente neste repositório, exceto o que GCC-P01 já exercita (ver `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, seção 3).

## Roadmap do GenCorpChat (recorte da seção 30 do documento V3, só as fases que o GenCorpChat possui)

| Pacote | Capacidade | Critério de saída | Estado |
|---|---|---|---|
| GCC-P01 | Recuperação governada + resposta com citações | Resposta sempre com citação válida; sem vazamento acima do clearance | **Homologado** (SHA `e1b1f62d...`, branch local) |
| GCC-P02 | KMS JIT: síntese de pacote de conhecimento sob requisição explícita (sem disparo automático — nenhum mecanismo de evento de abertura de tarefa existe hoje em GenWorkflow/GenCore, medido em 2026-11-21) | Pacote com precedentes/contrato/decisão passada/risco/próximos passos, com citações rastreáveis a GCC-P01 | **Draft** (`docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md`), sem código |
| GCC-P03 | 4 fontes de informação nova (Internet, LLM/MicroLLM, Integration APIs, Agent Crawlers) | Toda informação externa marcada `is_external`, validada por HITL antes de uso | **Draft** (`docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md`), sem código |
| GCC-P04 | HITL e persistência de volta no GenAKLmm | Conhecimento novo só persiste após HITL e Govern, com proveniência da conversa | **Draft** (`docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md`), sem código — persistência real contra Ingest→Govern do GenAKLmm adiada até existir rota pública ([`DP-005`](decisoes/DP-005-persistencia-ingest-govern-adiada-ate-rota-publica.md)) |
| GCC-P05 | UI/UX completa (Mesa de Luz, multi-plataforma) | Mockup aprovado + aceite visual medido | **Draft** (`docs/specs/packages/GCC-P05-ui-ux-completa.md`), sem código — cobre P01–P04; mockup aprovado pelo owner (2026-11-22); consulta a ux-designer, design-system-architect e a11y-architect feita |

GenDecisions e MicroLLM Aluno (fases 5 e 6 do documento V3) não são fases do GenCorpChat ([`DP-001`](decisoes/DP-001-adocao-parcial-documento-v3.md)); ficam fora deste roadmap.

## Fluxo documental

```text
MCE local observado + documento V3 (fontes externas)
        ↓ cópia integral verificável, manifestos próprios
docs/sources/mce/ e docs/sources/genaklmm-corpchat-decisions-v3/
        ↓ decisões de produto
docs/decisoes/DP-001, DP-002, DP-003
        ↓ índice e rastreabilidade
docs/specs/gencorpchat.md
        ↓ pacotes por capacidade
docs/specs/packages/GCC-Pxx-*.md
        ↓ construção fatiada, RED→GREEN, homologação por pacote
implementação (GCC-P01 já construído e homologado; GCC-P02+ pendentes)
```

## Decisões registradas

- A cópia integral foi escolhida para preservar semântica e proveniência, repetida para o documento V3.
- A especificação cobre o produto inteiro; a construção é fatiada por pacote ([`DP-002`](decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md)).
- O MCE permanece como origem documental; este repositório não reivindica ser a fonte canônica do MCE nem depende dele para build ou runtime.
- GenDecisions e MicroLLM Aluno ficam fora da composição deste repositório ([`DP-001`](decisoes/DP-001-adocao-parcial-documento-v3.md)); GenDecisions é módulo de uso #9 canônico do GenMCE, só não é dependência direta do GenCorpChat (`GenMCE/decisoes/DP-001-gendecisions-modulo-de-uso-9.md`, 2026-11-19).

## Maintenance

Atualizar este documento quando um novo pacote SpecDD mudar de estado, quando a composição canônica do GenMCE reconciliar a pendência do Event Fabric (`GenMCE/COMPOSICAO-CANONICA.md` §7.6), ou quando a estrutura documental mudar.
