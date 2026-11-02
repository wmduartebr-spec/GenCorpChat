# Arquitetura documental

## Estado atual

O repositório não possui código nem arquitetura executável. A arquitetura registrada neste primeiro commit é a organização da especificação e a relação de proveniência entre o Mind Chat e o MCE.

## Mapa de diretórios

```text
PRODUCT.md                         escopo do produto documental
README.md                          entrada do repositório
AGENTS.md / CLAUDE.md              regras de trabalho
docs/specs/                        especificação derivada e rastreabilidade
docs/sources/mce/                  fontes integrais do MCE
docs/superpowers/specs/            desenho desta fundação
docs/architecture.md               arquitetura documental
docs/design.md                     direção de interface, ainda não implementada
docs/onboarding.md                 ordem de leitura e verificação
docs/quality.md                    checks documentais
docs/setup.md                      contexto, versões e evidências
```

## Fronteiras

- **Fonte MCE:** preserva o texto original e as decisões registradas.
- **Especificação Mind Chat:** organiza a leitura e explicita o que é derivação para o novo produto.
- **Implementação futura:** ainda inexistente; deverá respeitar os contratos e fronteiras que forem aprovados.

## Fluxo documental

```text
MCE local observado
        ↓ cópia integral verificável
docs/sources/mce/
        ↓ índice e rastreabilidade
docs/specs/mind-chat-corporativo.md
        ↓ aprovação e plano posterior
implementação do Mind Chat (fora do escopo deste commit)
```

## Decisões registradas

- A cópia integral foi escolhida para preservar semântica e proveniência.
- Foram incluídas quatro fontes com menção direta ao Chat Corporativo e sete ADRs referenciados pela arquitetura.
- O MCE permanece como origem; este repositório não reivindica ser a fonte canônica do MCE.

## Maintenance

Atualizar este documento quando a estrutura documental, a seleção de fontes ou a fronteira entre especificação e implementação mudar.
