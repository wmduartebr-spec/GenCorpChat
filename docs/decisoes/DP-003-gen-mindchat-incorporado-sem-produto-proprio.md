# DP-003 — Gen-MindChat incorporado, sem produto ou preço próprio

**Data:** 2026-11-19
**Decidida por:** owner
**Escopo:** Gen-MindChat (diretório atual: GenCorpChat); composição canônica do GenMCE, ponto em aberto #2

## Decisão

O Gen-MindChat (nome canônico; o diretório deste repositório continua `GenCorpChat` até o owner renomear) existe **apenas como módulo de uso** dentro dos pacotes comerciais já definidos em `GenMCE/COMPOSICAO-CANONICA.md`: GenMCE (módulos #1 e #4), "Serviço de Chat Corporativo de IA MindChat" e "Serviço de KMS". Não existe como produto autônomo com assinatura, BYOM ou aplicativos desktop/mobile próprios fora desses pacotes. A versão anterior da composição, que descrevia um "Gen-MindChat" vendido sozinho (BYOM, roteamento inteligente, assinatura premium própria), fica fechada: foi incorporada, não omitida por descuido.

## Opções consideradas

- **Também existir como produto autônomo:** exigiria modelo comercial adicional (preço, BYOM próprio, apps dedicados) além do papel de módulo — maior superfície de manutenção e de precificação sem demanda confirmada.
- **Registrar como pendência, não decidir agora:** mantém a ambiguidade do ponto #2 da composição canônica aberta, o que já vinha bloqueando a redação clara da seção de licenciamento/seats de qualquer spec do GenCorpChat.
- **Incorporado, sem produto/preço próprio (escolhida):** resolve o ponto #2 da composição canônica e alinha com o que o próprio repositório GenCorpChat já assumia (três dependências diretas — GenCore, GenLLMGwy, GenAKLmm — sem seção de precificação própria).

## Análise que informou

`GenMCE/COMPOSICAO-CANONICA.md` seção 7, ponto 2, registrava a pergunta como aberta desde a revisão 2 (09/11/2026). O repositório GenCorpChat (`PRODUCT.md`, `docs/architecture.md`) já descrevia as três dependências sem qualquer menção a modelo de venda próprio, o que era consistente com a opção escolhida mas nunca tinha sido confirmado pelo owner.

## Derivadas autorizadas

- O arquiteto pode fechar a seção "Licenciamento, perfil e seat" de qualquer SpecDD do GenCorpChat citando esta DP: perfis (premium, standard, básico) e seats vêm do pacote comercial em que o Gen-MindChat está incluído, não de um plano próprio.
- O arquiteto pode atualizar `GenMCE/COMPOSICAO-CANONICA.md` seção 7 para marcar o ponto 2 como resolvido, citando esta DP — **a fazer em seguida, fora deste documento**, porque a composição canônica é fonte única e não deve ter a resposta só aqui.

## O que continua em aberto

- Se o Gen-Coworker (hoje opcional no "Serviço de Chat Corporativo") deve aparecer também como opcional dentro do GenMCE módulo #1/#4 ou só nos pacotes autônomos — não foi perguntado nesta rodada; não bloqueia a SpecDD atual.
