# Fonte: GenAKLmm-GenCorpChat-GenDecisions — Documento Final V3

Cópia integral do documento trazido pelo usuário em `~/Downloads/`, mais a extração em Markdown produzida pelo AKL (`document-high-res.md`) para leitura sem ferramenta de Office. O `.docx` é a fonte; o `.md` é derivado e pode conter imprecisões de extração (tabelas "rich cell", por exemplo) — em divergência, o `.docx` vence.

O documento descreve uma visão unificada de cinco componentes: **GenAKLmm** (memória), **GenCorpChat** (KMS JIT, Parte D, seções 15–20 e 26–31), **GenLLMGwy** (gateway de modelos), **GenDecisions** (decisão científica) e **MicroLLM Aluno** (destilação). O próprio documento se declara "hipóteses iniciais" — nenhuma fórmula é definitiva; cada seção nomeia o agente especialista que deve validá-la antes de produção.

## Adoção neste repositório

Conforme [`DP-001`](../../decisoes/DP-001-adocao-parcial-documento-v3.md): só as seções sobre GenCorpChat (15–20, 26–31 nas partes que o tocam) são adotadas aqui. GenDecisions e MicroLLM Aluno **não** entram na composição canônica do GenMCE a partir desta captura; ficam apenas referenciados.

## Seções diretamente usadas na especificação do GenCorpChat

| Seção | Tópico |
|---|---|
| 3.2 | Fronteira do GenCorpChat |
| 15 | Confidencialidade e RAG governado (recuperação consumida pelo GenCorpChat) |
| 16 | Motor de regras semântico (gates 1–3, transversal) |
| 17 | GenLLMGwy: único caminho de modelo |
| 18 | GenCorpChat: O QUE, fluxo de sessão e as 4 fontes de informação nova |
| 19 | Agent Crawlers e Integration APIs |
| 20 | Human in the Loop e persistência de volta |
| 26 | APIs do GenCorpChat (Ask, Persist) |
| 27 | Segurança, LGPD, auditoria (transversal, aplicável ao GenCorpChat) |
| 28 | Observabilidade e métricas específicas do GenCorpChat |
| 29 | Experiência: Chat JIT e Decision Memo |
| 30 | Roadmap (Fase 4 = "GenCorpChat v1"), riscos, anti-padrões, critérios de aceite |
| 31 | Anexo A: exemplo de ciclo completo envolvendo o GenCorpChat |

As demais seções (4–14, 21–25) descrevem GenAKLmm, GenDecisions e MicroLLM Aluno e não são adotadas por este repositório; ficam no documento integral para referência cruzada quando o GenCorpChat consumir contratos desses componentes.

## Integridade e estado

Consulte [`MANIFEST.md`](MANIFEST.md) para hash SHA-256, tamanho e proveniência. A cópia não significa que o conteúdo esteja implementado, operacional ou homologado.
