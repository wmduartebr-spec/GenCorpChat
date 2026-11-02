# Mind Chat Corporativo

## Problem and objective

O Mind Chat Corporativo é a superfície de conversação corporativa contextualizada do MCE. Seu objetivo é permitir que pessoas autorizadas consultem conhecimento organizacional, recebam respostas fundamentadas em fontes permitidas e preservem contexto, proveniência, permissões e ciclo de vida da informação.

Este primeiro commit não implementa o agente; ele consolida a base documental necessária para construí-lo sem separar o produto das decisões do MCE.

## Audience and roles

- Pessoas usuárias que precisam consultar, revisar e reutilizar conhecimento corporativo.
- Curadores ou proprietários de conhecimento que validam, corrigem, promovem e retiram conteúdo.
- Administradores responsáveis por organizações, papéis, permissões e políticas.
- Operadores responsáveis por saúde, evidências, falhas e continuidade.
- Agentes e módulos autorizados que consomem contexto por contratos governados.

As diferenças de acesso e efeito permanecem subordinadas às decisões e fontes MCE copiadas neste repositório.

## Initial release flows

O primeiro release deste repositório é documental:

1. localizar a definição comercial do Chat Corporativo e KMS;
2. ler a arquitetura em três planos e as decisões vinculantes relacionadas;
3. consultar o manifesto para verificar a origem e a integridade das cópias;
4. transformar a especificação aprovada em plano técnico, sem tratar intenção como implementação.

## MVP documental

- preservar integralmente as quatro fontes MCE que mencionam diretamente o Chat Corporativo;
- preservar os sete ADRs referenciados pela arquitetura;
- manter índice, escopo, proveniência e separação entre fonte original e interpretação do novo projeto;
- deixar explícitas as pendências para a construção do agente.

## Out of scope

- código do agente ou da interface;
- autenticação, tenancy, banco, memória, busca, roteamento, ferramentas ou workflows executáveis;
- instalação de dependências e configuração de provedores;
- deploy, publicação, mensagens externas e homologação de runtime;
- reescrita ou modernização dos documentos-fonte do MCE.

## Requirements

- As cópias integrais devem permanecer byte a byte idênticas às fontes usadas.
- Cada fonte deve ter caminho relativo, estado do arquivo no MCE, SHA do checkout e hash SHA-256.
- A documentação deve distinguir produto, arquitetura planejada, decisão vinculante, implementação e evidência operacional.
- Nenhuma credencial, dado privado ou saída de processo local deve entrar no repositório.

## Constraints and technical decisions

- O repositório é documental e não escolhe stack de implementação neste commit.
- A fonte de produto é o MCE local no estado observado em 2026-11-02, com alterações locais preservadas e registradas.
- A cópia integral fica em `docs/sources/mce/`; documentos do Mind Chat apontam para ela e não a substituem.

## Assumptions and pending decisions

- A seleção de fontes foi limitada aos quatro arquivos MCE que mencionam diretamente “Chat Corporativo” e aos sete ADRs ligados pela arquitetura.
- Ainda é necessário decidir contratos, interface, identidade, persistência, recuperação, governança operacional e critérios de aceite do agente.
- A confirmação de conteúdo não equivale a aprovação formal de implementação ou homologação.

## Acceptance criteria

- O Git contém apenas documentação no primeiro commit.
- As 11 fontes copiadas passam na comparação byte a byte com o MCE.
- O manifesto registra origem, SHA do MCE, estado Git relevante, tamanho, linhas e hash de cada fonte.
- O novo repositório não altera o checkout do MCE.

## Next delivery

Após aprovação desta base documental, produzir o plano técnico do Mind Chat Corporativo com contratos verificáveis, dependências, riscos, etapas e critérios de aceite.

## Maintenance

Mudanças nas fontes MCE exigem nova captura, atualização do manifesto e registro do SHA/estado de origem. Decisões derivadas devem apontar para a fonte integral correspondente.
