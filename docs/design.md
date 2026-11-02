# Direção de design

## Direction

O GenCorpChat é uma superfície autônoma de conversação corporativa. Web, Desktop e Mobile podem expor as mesmas capacidades governadas; o canal pode mudar ergonomia, mas não permissões, decisão ou teto de efeito. A implementação deverá usar apenas os contratos aprovados de GenCore, GenLLMGwy e GenAKLmm.

Esta é uma direção documental, não uma interface implementada.

## Referências documentais do MCE

O MCE não é dependência de interface, build ou runtime. Os arquivos abaixo são referências preservadas para orientar decisões de produto e design:

- As superfícies e a regra de ligação entre UI, módulos e Core estão na arquitetura integral em `sources/mce/mce-arquitetura-tres-planos-design.md`.
- O posicionamento comercial de Chat Corporativo e KMS está em `sources/mce/mce-product-definition-commercial.md`.
- As decisões de autorização, fronteira e integração estão nos ADRs preservados em `sources/mce/adrs/`.

## Interaction

Qualquer implementação futura deve preservar HTML semântico, navegação por teclado, foco visível, contraste adequado, mensagens de erro próximas ao campo, estados de carregamento e respeito a movimento reduzido. Nada disso é alegado como implementado neste commit.

## Layout and review

Ainda não existem breakpoints, tokens, componentes ou fluxos de interface implementados. A revisão visual deverá ocorrer depois da aprovação dos contratos e do primeiro protótipo navegável.

## Maintenance

Alterações visuais futuras devem atualizar a decisão de produto e a fonte de tokens/componentes correspondente, sem modificar as cópias integrais do MCE.
