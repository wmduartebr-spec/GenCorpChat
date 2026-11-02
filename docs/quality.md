# Quality

## Commands

Este é um repositório documental, portanto não há lint de código, typecheck, testes, build ou auditoria de dependências no primeiro commit.

Checks aplicáveis:

```bash
git diff --check
git status --short --branch
```

Para a integridade das fontes, comparar cada arquivo com o caminho MCE correspondente e conferir SHA-256 em `docs/sources/mce/SOURCE-MANIFEST.md`.

## What the checks prove

- `git diff --check` detecta erros de whitespace no diff do repositório.
- `git status` mostra o escopo efetivamente alterado.
- `cmp`/SHA-256 provam a igualdade da cópia com a fonte observada, não a correção ou atualidade do conteúdo.
- A existência de documentação não prova implementação, integração, operação ou homologação do GenCorpChat.
- A presença das fontes MCE não prova nem deve criar dependência de build, biblioteca, serviço ou runtime.

## Testing strategy

Não há testes de runtime neste commit. O próximo plano deve definir testes de contratos, autorização, proveniência, recuperação contextual, falhas e comportamento da interface antes da implementação correspondente.

## Review

O escopo de revisão desta fundação é: seleção de fontes, preservação byte a byte, manifestação da origem, separação entre fonte e derivação, ausência de código/segredos e consistência dos links internos do novo repositório.

Quando houver implementação, a revisão também deverá confirmar que as únicas dependências diretas são GenCore, GenLLMGwy e GenAKLmm e que nenhum import, pacote ou configuração aponta para o MCE ou para seu barramento.

## Security review

Não foi feita uma auditoria de segurança do produto. A revisão desta entrega limita-se à não inclusão de credenciais e à preservação documental das decisões de segurança do MCE.
