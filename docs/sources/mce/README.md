# Fontes integrais do MCE

Esta pasta contém cópias byte a byte das fontes utilizadas como referência para iniciar o GenCorpChat. O MCE continua sendo a origem documental; estas cópias servem para congelar o material de entrada deste repositório e permitir revisão rastreável.

O MCE não é dependência de build, biblioteca, serviço, monorepo ou runtime do GenCorpChat. Não importar, executar ou configurar os componentes descritos nestes arquivos como parte desta implementação. As dependências diretas previstas do GenCorpChat são somente GenCore, GenLLMGwy e GenAKLmm.

## Fontes diretas

São os quatro arquivos do MCE que mencionam diretamente “Chat Corporativo” ou definem sua posição no produto:

- `mce-product-definition-commercial.md`
- `mce-arquitetura-tres-planos-design.md`
- `adrs/ADR-000-o-que-o-mce-e-aberto-na-pergunta-fechado-no-efeito-medido-no-resultado.md`
- `adrs/ADR-096-absorcao-do-parque-de-ia-existente-cinco-graus-entrada-nao-e-saida.md`

## Dependências documentais

Os sete ADRs abaixo são referenciados pela arquitetura copiada e foram incluídos para que suas decisões vinculantes permaneçam disponíveis junto da especificação:

- ADR-033, ADR-053, ADR-080, ADR-081, ADR-084, ADR-087 e ADR-088.

## Integridade e estado

Consulte [`SOURCE-MANIFEST.md`](SOURCE-MANIFEST.md) para os caminhos relativos no MCE, SHA do checkout, estado Git, tamanho, linhas e SHA-256. A cópia não significa que o conteúdo esteja implementado, operacional ou homologado.
