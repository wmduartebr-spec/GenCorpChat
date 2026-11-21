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

## Addendum — 2026-11-19

Sessão de especificação (skill `arquiteto-produtos-mind`), disparada pelo owner com o documento `GenAKLmm-GenCorpChat-GenDecisions-Documento-Final-V3.docx` (`~/Downloads/`).

- **Fonte nova capturada:** `docs/sources/genaklmm-corpchat-decisions-v3/` (manifesto próprio, adoção parcial — [`DP-001`](decisoes/DP-001-adocao-parcial-documento-v3.md)).
- **Decisões de produto registradas:** [`DP-001`](decisoes/DP-001-adocao-parcial-documento-v3.md), [`DP-002`](decisoes/DP-002-escopo-sdd-visao-completa-fatia-v1.md), [`DP-003`](decisoes/DP-003-gen-mindchat-incorporado-sem-produto-proprio.md).
- **Medição reproduzida nesta sessão:** `git worktree add --detach /tmp/gcc_verify_p01 feature/gencorpchat-v0.1.0` (SHA `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`) → `python3 -m pytest -q` → `10 passed`; `python3 -m compileall -q .` → OK. Worktree removido após a medição.
- **Correção dos documentos de domínio:** `PRODUCT.md`, `docs/specs/gencorpchat.md` e `docs/architecture.md` foram corrigidos (não só complementados) porque afirmavam "nenhuma implementação" quando já existia implementação homologada em branch local não publicada.
- **Pacote SpecDD novo:** `docs/specs/packages/GCC-P01-nucleo-retrieve-governado.md`, formalizando retroativamente o que já está construído e homologado.
- **Não feito nesta sessão:** pedido formal de homologação rasa da nova especificação (exige modelo diferente do arquiteto, par de agent-bridge escolhido pelo owner); publicação da branch `feature/gencorpchat-v0.1.0` em remoto; qualquer código de produto (o arquiteto não escreve código de produto).
