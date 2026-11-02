# Quality

## Commands

O host não possui dependências de terceiros. Os comandos mínimos são:

```bash
python3 -m pytest -q
python3 -m compileall -q gencorpchat
git diff --check
```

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

`tests/test_runtime_contract.py` exercita a fronteira WSGI com um endpoint
injetado: encaminhamento de contexto, recusa antes da chamada, limite de
corpo, JSON inválido, sanitização de exceções e resposta fora do contrato.
Os testes não fingem autenticação ou provider; esses componentes entram pela
composição externa do endpoint.

`tests/test_web_surface.py` verifica o shell local, a ausência de URLs
remotas/credenciais e o uso de `textContent` na renderização da resposta.

## Review

O escopo de revisão desta fundação é: seleção de fontes, preservação byte a byte, manifestação da origem, separação entre fonte e derivação, ausência de código/segredos e consistência dos links internos do novo repositório.

Na implementação, a revisão confirma que as únicas dependências diretas são
GenCore, GenLLMGwy e GenAKLmm e que nenhum import, pacote ou configuração
aponta para o MCE ou para seu barramento. O host atual usa apenas a stdlib.

## Security review

Não foi feita uma auditoria de segurança do produto. A revisão desta entrega limita-se à não inclusão de credenciais e à preservação documental das decisões de segurança do MCE.
