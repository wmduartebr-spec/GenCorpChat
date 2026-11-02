# Setup e evidências

## Source and context

- Data da captura: 2026-11-02.
- Produto: GenCorpChat.
- Tipo de entrega: fundação documental, sem runtime.
- Toolkit usado: Vibe Coding Toolkit, revisão `790a895304e0c08b70a5b215c9d334f1c86b816c`.
- Fonte: checkout local do Mind Cortex Ecosystem, SHA `a77ae291ffc50c64665cd56f32418b137a63d2e6`.
- O checkout MCE estava sujo; o manifesto registra os estados dos quatro arquivos de escopo direto.
- O MCE é somente fonte documental capturada; não é necessário para build ou runtime do GenCorpChat.

## Decisions and sources

- Adotada cópia integral rastreável em vez de reescrita ou cópia do MCE inteiro.
- Não foram instalados componentes, frameworks, skills de runtime, MCPs, provedores ou banco.
- A seleção de fontes e os hashes estão em `docs/sources/mce/SOURCE-MANIFEST.md`.
- As instruções do MCE foram lidas antes da captura; alterações locais do MCE não foram modificadas.

## Components

| Component | Action and reason | Scope | State and evidence |
|---|---|---|---|
| Git | Inicializado no repositório do GenCorpChat | Projeto | Validado; primeiro commit documental |
| MCE sources | Copiados byte a byte | Fonte local | Validado por comparação e hashes |
| GenCore | Dependência direta prevista | Contrato futuro | Ainda não validado neste repositório |
| GenLLMGwy | Dependência direta prevista | Contrato futuro | Ainda não validado neste repositório |
| GenAKLmm | Dependência direta prevista | Contrato futuro | Ainda não validado neste repositório |
| MCE / Event Fabric / RabbitMQ / Redis | Não adotados | Referência documental apenas | Não são dependências do projeto |
| Runtime | Não adotado | Projeto | Não aplicável ao escopo documental |

## Documentation created

`PRODUCT.md`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `docs/architecture.md`, `docs/design.md`, `docs/onboarding.md`, `docs/quality.md`, `docs/setup.md`, `docs/specs/gencorpchat.md`, `docs/superpowers/specs/2026-11-02-gencorpchat-design.md` e o manifesto de fontes foram criados para este projeto.

## Checks

| Item | State | Evidence |
|---|---|---|
| Destino novo e Git inicializado | Validated | `git init -b main` no diretório do projeto |
| Fontes MCE copiadas | Validated | comparação byte a byte com os 11 caminhos de origem |
| MCE preservado | Validated | nenhum comando de escrita foi executado no MCE |
| Código/runtime | Not run | fora do escopo do primeiro commit |
| Integração real/homologação | Pending | dependem de implementação e aceite posterior |

## Memory and harness evidence

As decisões duráveis deste projeto estão nos documentos versionados e no manifesto de proveniência. Não foi criada memória externa nem dependência de recuperação fora do repositório.

## Pending work and next delivery

Validar o conteúdo com o responsável pelo produto e então elaborar o plano técnico de implementação, mantendo fontes integrais, decisões vinculantes e evidências separadas.
