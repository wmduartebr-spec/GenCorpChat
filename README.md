# GenCorpChat

Repositório documental para a construção do agente **GenCorpChat**. As especificações iniciais foram trazidas integralmente do Mind Cortex Ecosystem (MCE) como referência de produto e arquitetura, sem criar dependência do MCE.

## Escopo do primeiro commit

Este commit contém somente documentação:

- fontes canônicas do MCE copiadas sem reescrita em `docs/sources/mce/`;
- especificação de entrada e mapa de rastreabilidade em `docs/specs/`;
- documentação operacional do repositório;
- manifesto com origem, estado do checkout e hashes dos arquivos copiados.

O GenCorpChat é um produto autônomo. Suas únicas dependências diretas previstas são **GenCore**, **GenLLMGwy** e **GenAKLmm**. Neste commit não há código, integração executável ou afirmação de runtime; a dependência desses três módulos ainda é uma fronteira arquitetural a ser contratualizada e validada.

O MCE não é dependência de build, biblioteca, serviço, monorepo ou runtime. As cópias em `docs/sources/mce/` são apenas referência documental histórica.

## Documentação

- [Produto e escopo](PRODUCT.md)
- [Especificação do GenCorpChat](docs/specs/gencorpchat.md)
- [Fontes integrais do MCE](docs/sources/mce/README.md)
- [Manifesto de proveniência](docs/sources/mce/SOURCE-MANIFEST.md)
- [Arquitetura documental](docs/architecture.md)
- [Direção de design](docs/design.md)
- [Onboarding](docs/onboarding.md)
- [Qualidade](docs/quality.md)
- [Setup e evidências](docs/setup.md)
- [Instruções para agentes](AGENTS.md)

## Uso

Não é necessário instalar nada para consultar a especificação. Acesse os documentos Markdown diretamente ou siga a ordem de leitura descrita em [docs/onboarding.md](docs/onboarding.md).

## Próxima entrega

Validar a especificação documental do GenCorpChat e, somente depois, preparar o plano técnico de implementação, contratos de integração e critérios de aceite executáveis.
