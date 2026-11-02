# GenCorpChat

## Escopo atual

Este repositório começa como documentação. Não adicionar código, dependências, serviços ou integrações sem uma entrega autorizada e um plano correspondente.

O GenCorpChat é independente do MCE. As únicas dependências diretas permitidas no escopo atual são:

- **GenCore**: contratos de núcleo, identidade, tenancy, autorização e efeitos governados, conforme os contratos que forem aprovados;
- **GenLLMGwy**: acesso governado a modelos e roteamento de inferência;
- **GenAKLmm**: memória corporativa, recuperação contextual e proveniência.

Não introduzir dependência direta do MCE, de seus módulos, do Event Fabric, RabbitMQ, Redis ou de outro componente legado. As fontes MCE abaixo são somente referência documental e não devem ser importadas, executadas ou tratadas como runtime.

## Fontes canônicas

- `docs/sources/mce/` contém cópias integrais das fontes usadas para iniciar o projeto.
- Essas cópias registram a origem das decisões, mas não tornam o MCE uma dependência do GenCorpChat.
- Não editar manualmente os arquivos dentro de `docs/sources/mce/` para “melhorar” texto, links ou nomenclatura.
- Uma nova captura deve registrar a data, o SHA do MCE, o estado Git relevante e novos hashes no manifesto.
- Conteúdo derivado deve apontar para a fonte; não apresentar arquitetura planejada como implementação comprovada.

## Comandos canônicos

Este commit não possui runtime nem pacote:

- Instalação: não aplicável.
- Desenvolvimento: não aplicável.
- Lint, tipos, testes e build: não aplicáveis; a verificação documental está em `docs/quality.md`.
- Verificação da fundação: `git diff --check` e comparação das fontes com o manifesto.

## Acordos de trabalho

- Ler `PRODUCT.md`, as instruções do MCE e a proveniência antes de alterar escopo.
- Preservar mudanças existentes no MCE; nunca usar o novo repositório para sobrescrever o MCE.
- Separar claramente fonte, interpretação, plano, implementação, teste, deploy e homologação.
- Não versionar credenciais, `.env`, bancos, logs, snapshots ou artefatos locais.
- Antes de afirmar que algo está pronto, verificar o arquivo e o comando que sustentam a afirmação.
