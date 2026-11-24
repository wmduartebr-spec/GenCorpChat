# Homologação rasa — GCC-P03, GCC-P04 e GCC-P05

**Data:** 2026-11-23  
**Escopo:** revisão documental independente das três SpecDD; não é homologação de código, integração, deploy ou operação.  
**Base Git que contém as specs:** `301b33130495167b2b57e6e6e2ca4bd45b96ac13` (`docs(gcc): especifica GCC-P03, GCC-P04 e GCC-P05 (UI/UX completa)`).  
**Integridade:** os valores pedidos são hashes de conteúdo do `lint_spec.py --hash`, não IDs de commit. Todos os três foram reproduzidos exatamente. Os documentos de pedido estavam não rastreados no checkout principal; foram lidos como instruções/evidência do pedido e não fazem parte do snapshot isolado.

## Parecer executivo

| Pacote | Hash de conteúdo verificado | Veredito | Síntese |
|---|---|---|---|
| GCC-P03 | `ae8853b83015` | **PENDENTE** | A spec declara que GenCore0 não se aplica diretamente, mas lhe atribui a custódia/resolução das referências de segredo; falta fechar o contrato e a forma de composição antes de RED. |
| GCC-P04 | `49e4adf1ffdc` | **PENDENTE** | A spec exige que decisões aprovadas fiquem registradas localmente e nunca se percam, mas não define o dono/contrato do registro durável nem o torna gate explícito para RED. |
| GCC-P05 | `4a95aa09e6bf` | **PENDENTE** | A única violação do lint é intencional e legítima: falta a aprovação datada do owner para o mockup. Não é omissão do arquiteto; impede avançar para RED até o owner decidir. |

Não há achado de integridade crítica. Os três pedidos e suas limitações foram lidos; nenhum gate funcional foi tratado como GREEN. O lint estrutural, sozinho, não autentica aprovações nem resolve as lacunas semânticas abaixo.

## I — Investigação

### GCC-P03 — quatro fontes de informação nova

- A spec distingue as quatro fontes, marca os oito gates funcionais como `PENDENTE`, registra as decisões pesadas de SSRF/OSS e não afirma que o roteamento de dados Restritos pelo GenLLMGwy já esteja comprovado. Isso é coerente com o estado declarado de draft.
- Há uma ambiguidade de composição que impede fechar a checagem de coerência: em §3, linha 27, a spec diz que GenCore0 não se aplica diretamente; na matriz, linha 32, define GenCore0 como dono da custódia das credenciais e afirma que o pacote usará referências ao vault. O requisito de webhook, §4/R05, também precisa verificar assinatura com segredo vindo desse vault. A spec não diz se há consumo direto de `ClienteDeSegredosPort`, se um host/adapter resolve as referências, qual contrato será usado, nem inclui esse ponto em §13. Não concluo que GenCore0 não possa ser usado; concluo que a fronteira descrita está ambígua.
- A proibição de dependência direta do Event Fabric segue o `AGENTS.md` local. A especificação-mãe (`docs/specs/gencorpchat.md`, §3.1 e §4) registra a divergência com a composição canônica como dívida não resolvida; a cópia da composição MCE lista essa dívida em §7, item 6. P03 não a resolve. É uma ressalva de escopo/ecossistema, não uma decisão que esta homologação possa tomar.

### GCC-P04 — HITL e persistência de volta

- A medição citada em DP-005 foi reproduzida em worktree detached do GenAKLmm, HEAD `45b22e87e0e228cf718745a09ba6b5e806273808`: os únicos consumidores Python de `AdmissionStore`/`GovernedAdmissionStore` fora de testes são módulos internos; as buscas em `integracoes/` e `context_broker.py` não encontraram rota pública para admissão/governança. O contrato `memory-admission-v1.md` declara que somente adapter Core0 ratificado fornece `authorizer` e que fakes são exclusivamente de teste (§1, linhas 6–12); Work/Outbox permanece sem dispatcher/lease/ack de backend (linhas 49–53); o snapshot documenta `recorded_locally`/`pending_replica`, sem consulta pública ou release (`governance-snapshot-v1.md`, linhas 79–85). A ressalva do pedido sobre não ter lido todo o histórico de ADRs permanece válida.
- DP-005 escopa corretamente a persistência no GenAKLmm como bloqueada e distingue capturar a decisão HITL de persistir o conhecimento aprovado.
- Falta, porém, fechar a persistência da própria decisão HITL enquanto a rota externa não existe. §3, linha 27, admite um “registro local” sem dono; §3, linhas 36–45, trata o serviço como stateless e menciona log append-only, sem indicar store/porta/owner; R05 (§4, linha 59) exige que a decisão seja registrada localmente e nunca perdida. Esse armazenamento é parte do comportamento central de P04, mas não aparece como decisão aberta nem como gate explícito de saída em §12–13. A spec não oferece base suficiente para aceitar a garantia “nunca perdida” sem resolver essa fronteira.
- A mesma dívida de Event Fabric fica sem resolução: o pacote proíbe a dependência direta, de acordo com o `AGENTS.md`, mas não pretende encerrar a reconciliação da composição canônica.

### GCC-P05 — UI/UX completa

- Os campos de UI/UX, oito requisitos, seis estados de tela, critérios WCAG, dependências e decisões derivadas estão presentes. A premissa de jornada por perfil está explicitamente marcada como inferência sujeita ao owner.
- O campo Mockup (§10, linha 105) declara `PENDENTE — não aprovado pelo owner`, oferece uma referência candidata e explica que o campo só muda após revisão e registro datado do owner. DP-006 repete essa regra e rejeita fabricar aprovação. A única violação do lint é, portanto, correta e intencional.
- Tentei abrir a referência `https://claude.ai/artifact/YJRi5k4km4wVwcAhTgoh5m` por ferramenta de navegação; o serviço não a disponibilizou. Assim, confirmei que a spec contém uma referência candidata, mas não inspecionei o conteúdo visual do Artifact nem posso confirmar sua acessibilidade. Isso não muda a constatação de que não há aprovação do owner registrada.

## T — Testes e comandos reproduzidos

Em worktree detached descartável de `301b33130495167b2b57e6e6e2ca4bd45b96ac13` (`/private/tmp/gcc-rasa-review-20261123`):

- `lint_spec.py --hash` reproduziu, respectivamente, `ae8853b83015`, `49e4adf1ffdc` e `4a95aa09e6bf`.
- `lint_spec.py` em GCC-P03: `OK: sem violações estruturais` (exit 0).
- `lint_spec.py` em GCC-P04: `OK: sem violações estruturais` (exit 0).
- `lint_spec.py` em GCC-P05: uma violação, exatamente `UI/UX: 'Mockup' exige exatamente 'aprovado em AAAA-MM-DD por owner; ref: <referência>'` (exit 1).
- `git diff 301b33130495167b2b57e6e6e2ca4bd45b96ac13 --check`: exit 0.
- Não rodei testes de produto nem escrevi teste adversarial de runtime: este snapshot contém specs documentais, não implementação desses pacotes. A revisão adversarial verificou se estados/gates foram apresentados como aprovados sem evidência; não foram.

## D — Escopo e limites

- A revisão cobre somente as três specs no hash de conteúdo indicado e a coerência documental necessária para avaliar os pontos declarados nos pedidos.
- Não homologa qualquer requisito funcional GREEN, código, endpoint, integração real com GenCore0/GenLLMGwy/GenAKLmm, acesso ao Artifact, experiência visual, deploy, runtime ou release.
- O pedido de P04 descreve medições da sessão de 2026-11-22. Minha reprodução confirma o estado do GenAKLmm no HEAD `45b22e8` observado em 2026-11-23; não transforma esse estado em garantia futura.
- A dívida de Event Fabric permanece aberta no nível da composição do GenCorpChat; nenhum veredito aqui a resolve ou autoriza dependência direta.

## R — Resultado e ações necessárias

1. **GCC-P03 — PENDENTE.** Para reavaliar, a spec deve dizer quem resolve as referências de segredo e por qual contrato de GenCore0/host, reconciliar isso com “não se aplica diretamente” em §3, e registrar o gate/decisão em §13. Preservar separadamente a dívida de Event Fabric como pendente de composição.
2. **GCC-P04 — PENDENTE.** Para reavaliar, definir ou declarar como decisão aberta formal o dono e contrato do registro local durável/idempotente da decisão HITL, refletir a solução em §3 e incluir gate explícito para R05/avanço de RED. A pendência da rota pública GenAKLmm pode permanecer separada conforme DP-005.
3. **GCC-P05 — PENDENTE.** A leitura do solicitante está correta: a falha de lint é legítima, não uma omissão a corrigir artificialmente. O owner deve revisar o mockup (ou uma revisão dele) e registrar aprovação com data e referência. Até lá, manter PENDENTE e não avançar para RED; não inventar aprovação.

## H — Homologação

Vereditos vinculados aos hashes de conteúdo acima. Qualquer mudança no texto substantivo invalida o respectivo veredito e exige novo hash/revisão. A seção de Rastreabilidade e o campo Versão/estado não integram o hash conforme o próprio verificador.

Entrega ao par fixado `GenWorkflow · par c/ Arquiteto Revisor (01a1fd98)` / sessão Claude `4b3a20b5-cb2c-4a0b-b84b-c5bc7eb5fbd8`: mensagem Bridge `16896867-af05-4c36-8627-9d6a3d649f99`; ACK real confirmado, id `90b0d1e2-dae7-4799-b2c7-4977462de468`, `ack_of` correspondente à mensagem acima.
