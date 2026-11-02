# Arquitetura documental

## Estado atual

O repositório possui um host WSGI mínimo em `gencorpchat/http.py`. Ele é
deliberadamente uma fronteira de transporte: não autentica, não resolve
tenant, não mantém estado e não chama nenhum provider. A composição real é
injetada pelo hospedeiro e pode ser construída pelo runtime do GenAKLmm com
resolver do GenCore e transporte do GenLLMGwy.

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
gencorpchat/http.py                host WSGI fino e fail-closed
gencorpchat/frontend.py            shell local /app/chat
tests/test_runtime_contract.py     testes do contrato HTTP do host
tests/test_web_surface.py          testes da superfície web
```

## Fronteiras

- **GenCorpChat:** agente e superfície de conversação corporativa; host de transporte implementado, composição externa pendente.
- **GenCore:** dependência direta prevista para os contratos de núcleo, identidade, tenancy, autorização e efeitos governados.
- **GenLLMGwy:** dependência direta prevista para inferência, seleção/roteamento de modelos e limites operacionais.
- **GenAKLmm:** dependência direta prevista para memória corporativa, recuperação contextual e proveniência.
- **Fontes MCE:** cópias integrais para referência de produto e decisões; não são código, biblioteca, serviço ou dependência de runtime.

## Arquitetura executável local

```text
HTTP/WSGI host (GenCorpChat)
    │ endpoint injetado
    └── GenAKLmm MindChatEndpoint
          ├── resolver autenticado do GenCore
          ├── Context Broker / proveniência
          └── transporte e política do GenLLMGwy
```

O host local, o shell `/app/chat` e seus contratos de transporte estão
implementados e testados.
Autenticação GenCore, execução real do GenLLMGwy, frontend, deploy e
operação multi-tenant continuam gates externos; não são inferidos pela
existência do adaptador.

O GenCorpChat não depende diretamente do MCE, do Event Fabric, RabbitMQ, Redis ou de qualquer outro componente do MCE. Se uma necessidade assíncrona surgir, ela deverá ser atendida por um contrato aprovado de um módulo Gen, e não pela adoção implícita do barramento legado.

## Fluxo documental

```text
MCE local observado (somente referência)
        ↓ cópia integral verificável
docs/sources/mce/
        ↓ índice e rastreabilidade
docs/specs/gencorpchat.md
        ↓ aprovação e contratos dos módulos Gen
gencorpchat/http.py (host local; composição externa)
```

## Decisões registradas

- A cópia integral foi escolhida para preservar semântica e proveniência.
- Foram incluídas quatro fontes com menção direta ao Chat Corporativo e sete ADRs referenciados pela arquitetura.
- O MCE permanece como origem documental; este repositório não reivindica ser a fonte canônica do MCE nem depende dele para build ou runtime.

## Maintenance

Atualizar este documento quando a estrutura documental, a seleção de fontes ou a fronteira entre especificação e implementação mudar.
