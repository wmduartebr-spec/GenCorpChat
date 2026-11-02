# GenCorpChat — desenho da fundação documental

**Data:** 2026-11-02
**Escopo:** primeiro commit, somente documentação

## Intent

Criar um repositório próprio e autônomo para construir o agente GenCorpChat, usando a especificação integral existente no Mind Cortex Ecosystem apenas como referência documental.

## Goals

- preservar fontes MCE sem reescrita;
- manter o runtime do GenCorpChat independente do MCE, com dependências diretas somente em GenCore, GenLLMGwy e GenAKLmm;
- organizar a leitura específica do GenCorpChat;
- registrar proveniência, estado do checkout e integridade;
- impedir que documentação seja confundida com código, runtime ou homologação.

## Non-goals

- implementar agente, UI, API, memória, busca ou workflows;
- escolher stack ou instalar dependências;
- alterar o MCE;
- copiar o MCE inteiro ou documentos genéricos sem relação direta suficiente.
- depender do MCE, do Event Fabric, RabbitMQ, Redis ou de qualquer outro componente legado em build ou runtime.

## Approaches

1. **Cópia integral rastreável — escolhida.** Copia as quatro fontes que mencionam diretamente o Chat Corporativo e os sete ADRs que a arquitetura referencia; acrescenta índice, manifesto e documentos de operação.
2. **Reescrita consolidada.** Seria mais curta, mas perderia a garantia de texto integral e dificultaria distinguir fonte de interpretação.
3. **Cópia integral de toda a documentação MCE.** Preservaria mais contexto, mas misturaria escopos e criaria um novo monorepo documental em vez de uma base específica do GenCorpChat.

## Constraints

- O MCE estava com alterações locais; o estado não foi normalizado nem sobrescrito.
- Os arquivos-fonte são cópias do estado observado, incluindo arquivos não rastreados no MCE.
- A aceitação desta fundação é documental: igualdade, proveniência, escopo e ausência de código.

## Result

O novo repositório mantém as fontes em `docs/sources/mce/`, a especificação de entrada em `docs/specs/` e o manifesto de integridade em `docs/sources/mce/SOURCE-MANIFEST.md`.

O MCE é apenas referência histórica. A arquitetura alvo do GenCorpChat será contratualizada exclusivamente com GenCore, GenLLMGwy e GenAKLmm.

## Open decisions

Depois da validação do conteúdo, ainda precisam ser aprovados: contratos do agente, identidade e tenancy, recuperação contextual, interface, integração com gateways, persistência, observabilidade, testes e critérios de aceite.
