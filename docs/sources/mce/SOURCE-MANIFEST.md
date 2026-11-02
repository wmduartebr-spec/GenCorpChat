# Manifesto de proveniência das fontes MCE

Este manifesto registra referência documental, não uma dependência de runtime do GenCorpChat. O MCE, seu Event Fabric, RabbitMQ e Redis não fazem parte da arquitetura de execução prevista neste projeto.

**Captura:** 2026-11-02
**Repositório de origem:** Mind Cortex Ecosystem
**SHA observado:** `a77ae291ffc50c64665cd56f32418b137a63d2e6`
**Raiz relativa de origem:** `Mind Cortex Ecosystem Design, Docs and Specifications/docs/mind-cortex/`

## Regra de leitura

Os arquivos abaixo foram copiados do estado de trabalho observado no MCE. Para arquivos `M` ou `??`, o SHA do commit não representa sozinho o conteúdo capturado; o SHA-256 é a prova da cópia deste primeiro commit. Os arquivos de destino foram comparados byte a byte com as fontes no momento da captura.

## Fontes diretas e dependências documentais

| Destino relativo | Linhas | Bytes | SHA-256 da cópia | Estado no MCE |
|---|---:|---:|---|---|
| `mce-product-definition-commercial.md` | 246 | 16365 | `c913ca626a31d73286e420015b5cc6a607fbfe8b07b9089fb99b6d9ac18be230` | `??` |
| `mce-arquitetura-tres-planos-design.md` | 400 | 20274 | `20c033b61d96d90b2b6ab5566803aed8d2f78e93d357368eb08c8c4939a6eaea` | limpo/rastreado no SHA observado |
| `adrs/ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md` | 221 | 12679 | `6238f8c7edb3295d51aee76680352e802c1ced69d954df7f2167ba8a1c8789c8` | `??` |
| `adrs/ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md` | 158 | 11819 | `30de64d3c1484712bfe4e5389094fa9d219bbd85780ac610ddbe67322eab4696` | `M` |
| `adrs/ADR-033-on-premises-data-plane-documentos-e-memoria-confidencial-do-workforce.md` | 125 | 8040 | `57b86239e7a1ff1cc08040097d01b3034ba507d61c9a4442d6f6e9755622a547` | limpo/rastreado no SHA observado |
| `adrs/ADR-053-todo-provider-openai-style-passa-pelo-mesmo-handler-governado-nunca-um-segundo-caminho.md` | 93 | 5145 | `cd8dce799ffc7b3cde13b1abcb04842daa4fa552b3deb0668efad4a58de8e5fe` | limpo/rastreado no SHA observado |
| `adrs/ADR-080-rbac-como-unica-fonte-de-permissao-do-mce.md` | 285 | 13846 | `6f1c53e191ea9d89212ccf50c915fdf68efa87917bdca77fe1b68a988659a4bd` | limpo/rastreado no SHA observado |
| `adrs/ADR-081-fronteira-entre-application-core-data-layer-e-modulo-funcional.md` | 467 | 23115 | `5cfee818fbce1bf2e0b93ddb9fb8cb7a04fce0db88745653eb808fad7fb27d53` | limpo/rastreado no SHA observado |
| `adrs/ADR-084-reconciliacao-do-barramento-redis-streams-e-scheduler-rabbitmq-outbox-e-o-barramento.md` | 333 | 18457 | `3f540f0e174e53a826a8b00581de03d869da5ddd5ae3ebef57ddb3311535cc41` | limpo/rastreado no SHA observado |
| `adrs/ADR-087-um-decisor-muitas-portas-decisao-assinada-verificada-localmente.md` | 602 | 30706 | `0a3e350ff9b2a938f5cac303d33493450364377948ad2d6351f88a8c54f27287` | `M` |
| `adrs/ADR-088-citadel-autoridade-de-promocao-e-a-regra-de-empacotamento-do-que-se-vende.md` | 164 | 7056 | `71657b81bb926afadabda4e028bbf9488b27e2b7e09f0a489e960eea4e7bfc39` | limpo/rastreado no SHA observado |

## Limites da proveniência

- A captura não altera, limpa, commita ou restaura o MCE.
- A cópia integral preserva o conteúdo, não garante que todos os links relativos apontem para a nova árvore.
- Os documentos de origem descrevem produto, arquitetura ou decisões; não são prova de implementação, deploy, runtime ou homologação do GenCorpChat.
- Uma atualização posterior deve gerar novo manifesto ou uma nova entrada versionada, mantendo o histórico desta captura.
