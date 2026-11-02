# GenCorpChat

Repositório documental para a construção do agente **GenCorpChat**. As especificações iniciais foram trazidas integralmente do Mind Cortex Ecosystem (MCE) como referência de produto e arquitetura, sem criar dependência do MCE.

## Escopo atual

O repositório preserva a fundação documental e agora inclui um host de
transporte mínimo:

- fontes canônicas do MCE copiadas sem reescrita em `docs/sources/mce/`;
- especificação de entrada e mapa de rastreabilidade em `docs/specs/`;
- documentação operacional do repositório;
- manifesto com origem, estado do checkout e hashes dos arquivos copiados.
- host WSGI e testes do contrato executável.

O GenCorpChat é um produto autônomo. Suas únicas dependências diretas são
**GenCore**, **GenLLMGwy** e **GenAKLmm**. O pacote atual adiciona somente o
host WSGI fino em `gencorpchat/http.py`: ele recebe um endpoint governado já
composto pelo GenAKLmm, encaminha JSON e metadados de transporte e falha
fechado. A mesma aplicação serve o shell local `/app/chat`, sem script remoto
ou credencial. Não autentica, não resolve tenant, não chama provider e não
depende do MCE.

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
- [Contrato executável do host](docs/specs/2026-11-02-gencorpchat-runtime-contract.md)
- [Contrato da superfície web](docs/specs/2026-11-02-gencorpchat-surface-contract.md)

## Uso

Não é necessário instalar nada para consultar a especificação. Acesse os documentos Markdown diretamente ou siga a ordem de leitura descrita em [docs/onboarding.md](docs/onboarding.md).

## Próxima entrega

Compor o host com o endpoint real do GenAKLmm e um resolver de autenticação
GenCore em um launcher de ambiente, depois executar os gates de runtime,
OIDC, provider, tenant e rollback. A presença do host local não é prova de
que esses gates externos foram concluídos.
