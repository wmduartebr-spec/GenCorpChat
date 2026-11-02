# Onboarding documental

## Prerequisites

- Git.
- Acesso local ao repositório após o clone.
- Nenhum runtime, banco, provedor de modelo ou credencial é necessário para o primeiro commit.

## First read

1. Leia [PRODUCT.md](../PRODUCT.md).
2. Leia [docs/specs/mind-chat-corporativo.md](specs/mind-chat-corporativo.md).
3. Consulte [docs/sources/mce/README.md](sources/mce/README.md).
4. Verifique [docs/sources/mce/SOURCE-MANIFEST.md](sources/mce/SOURCE-MANIFEST.md).
5. Leia as fontes integrais conforme a necessidade da decisão.

## Verify

```bash
git diff --check
git status --short --branch
```

A verificação de integridade das fontes e os hashes esperados estão no manifesto.

## Database and runtime

Não aplicável ao primeiro commit. Não criar `.env`, banco, servidor ou configuração de provedor para consultar esta documentação.

## Agents

Leia [AGENTS.md](../AGENTS.md). [CLAUDE.md](../CLAUDE.md) importa as mesmas instruções.

## Known issues

Os documentos-fonte podem conter links relativos que apontavam para a árvore original do MCE. Eles foram preservados integralmente; a proveniência e o caminho original estão registrados no manifesto.
