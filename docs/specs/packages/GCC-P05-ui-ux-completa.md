# SpecDD — GCC-P05 UI/UX completa (Mesa de Luz, multi-plataforma)

**Tipo:** UI
**Versão/estado:** draft
**Owner:** wduarte
**Data:** 2026-11-22
**SHA do baseline auditado:** não se aplica — nenhum código existe ainda para este pacote; GCC-P01 hoje só expõe um shell HTML mínimo sem Mesa de Luz e sem jornada por perfil (confirmado por leitura de `GCC-P01-nucleo-retrieve-governado.md` §10)
**Origem:** DP-001, DP-002, DP-006
**Dependências bloqueantes:** GCC-P01 (mesma cadeia de homologação); GCC-P02 (pacote JIT a apresentar), GCC-P03 (as 4 fontes externas a apresentar na tela de lacuna) e GCC-P04 (decisão HITL e persistência a apresentar) — todos em `draft`, sem código; **e, de forma que nenhum dos outros quatro pacotes tem: a aprovação visual datada do owner sobre um mockup real (seção 10, campo Mockup) — bloqueio genuíno que este pacote não pode fechar por si só, detalhado em DP-006**. Este pacote não avança de "draft" para "pronta para RED" enquanto essa aprovação não existir; o restante da spec (jornada, estados, Mesa de Luz, acessibilidade, interação) está completo e pode ser revisado desde já.

## 1. Problema, contexto e objetivo

Quem precisa do resultado: a mesma pessoa usuária de GCC-P01-P04, que hoje não tem nenhuma interface real — só o núcleo de recuperação governada existe, e sem UI (shell mínimo, sem Mesa de Luz). O documento-fonte descreve a experiência pretendida nas seções 18 (fluxo de 7 passos) e 29 ("Experiência: Chat JIT e Decision Memo"), mas nenhuma tela foi desenhada até esta spec.

Antes de escrever esta spec, consultei três especialistas, read-only, por decisão independente cada (regra de exceção de `references/roteamento-especialistas.md` para spec de UI), em 2026-11-22: `ux-designer` (jornada por perfil, estados de tela, telas principais, microtextos de Aprovar/Corrigir/Rejeitar), `design-system-architect` (nível de conformidade Mesa de Luz, componentes reaproveitáveis, lacunas, plataformas) e `a11y-architect` (critérios WCAG 2.2 AA concretos para as telas mais críticas). O conteúdo desta spec sintetiza os três; nenhum deles decidiu produto por mim — eu, arquiteto, sintetizei e decidi.

## 2. Escopo e não objetivos

**Escopo:** nove telas principais que cobrem o fluxo completo de sessão do documento-fonte: Descrever Tarefa, Conhecimento Recuperado, Lacuna Identificada (aprovação de busca nas 4 fontes externas), Rascunho em Produção, **Revisão Humana (HITL)**, Pacote de Entrega JIT, Persistir no GenAKLmm, Painel do Agente (Modo Agente) e Trilha/Histórico — com os 6 estados obrigatórios cada (seção 10).

**Não objetivos:** qualquer lógica de backend das 4 fontes, da síntese JIT, da decisão HITL ou da persistência (GCC-P02/P03/P04, consumidas por esta UI, nunca duplicadas aqui); suporte mobile nesta versão (decisão derivada, seção 7 — o próprio sistema de design não define breakpoints/colapso de componente para tela pequena hoje); qualquer componente que exija um eixo ou cor semântica nova no Mesa de Luz sem seguir o processo de proposta formal (seção 13); diferenciação de acesso às 4 fontes por perfil comercial, que depende de uma premissa ainda não confirmada pelo owner (seção 7); tela de onboarding de clearance e painel de orçamento/quota do GenLLMGwy — lacunas identificadas pelo `ux-designer`, candidatas a revisão futura desta spec, não incluídas nesta versão.

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam diretamente pela mesma razão de GCC-P01-P04. Banco de dados: não se aplica — esta spec é só a camada de apresentação.

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Apresentação das 9 telas, consumindo os contratos de GCC-P01-P04 | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| Tokens, tipografia, 4 eixos semânticos e invariantes de layout do sistema de design | Mesa de Luz / MCE Design System (existente, ADR-086) | reaproveitado diretamente — ver detalhe por componente abaixo; nunca recriado |
| Indicador de proveniência de dado externo (`is_external`) | **nenhum dono ainda, de fato** | achado do `design-system-architect`: busca pelo termo "proveniência"/"externa"/"fonte" no documento Mesa de Luz inteiro retornou zero ocorrências — não existe hoje nenhum eixo ou token para isso; candidato a componente novo, processo de proposta na seção 13 |
| Preview de pacote JIT multi-grupo com estados parciais por seção, e exportação por canal de entrega | **nenhum dono ainda, de fato** | mesmo achado — não existe padrão hoje na Mesa de Luz; candidato a componente novo, processo de proposta na seção 13 |
| Interface de conversa (mensagem de chat, citação inline, barra de ação embutida) | **nenhum dono ainda, de fato** | a Mesa de Luz, como está hoje, é um sistema de design de console de governança (3 modos, seletor de tenant, ⌘K) — não define padrões de chat/conversa; candidato a componente novo, processo de proposta na seção 13 |

Componentes/tokens Mesa de Luz já existentes a reaproveitar diretamente, sem variante nova (achado do `design-system-architect`):
- **Citação/trecho citado em resposta de chat:** tipografia Source Serif 4, obrigatória para "conteúdo derivado de documento ou de modelo"; realce de busca construído por offset no cliente, nunca HTML injetado pelo servidor; link dentro do trecho citado inerte por padrão, com confirmação antes de ativar; dado técnico do rótulo (id, hash, timestamp) em IBM Plex Mono, nunca na mesma voz do corpo citado.
- **Card de conhecimento pendente de validação humana:** eixo de execução, estado "Aguardando humano" — token `--status-waiting-human`, ícone ⚑, texto obrigatório nomeando quem pode resolver e o quê; nunca rebaixado para "failed" (pendência de validação não é erro).
- **Estado degradado de serviço dependente:** eixo de execução, estado "Esperando serviço" — token `--status-waiting-service`, ícone ◷, texto obrigatório nomeando qual serviço e desde quando; "waiting_service" e "blocked" nunca caem em "failed" (regra DS-004 do Mesa de Luz).
- **Granularidade de item de lista:** o vocabulário de 6 estados já se aplica por item (não só por tela inteira) — confirmado na própria GCC-P02 §5, onde "503 (indisponível)" e "403 (negado/parcial)" de um grupo individual do pacote JIT já usam exatamente essa granularidade, sem variante nova.

## 4. Requisitos e aceite

**Inspeção de estado (não é verificação de requisito):** `test -d frontend/gencorpchat && echo existe || echo "nao existe (draft)"` → esperado e reproduzido nesta sessão: `nao existe (draft)`. Confirma só que o pacote está em `draft` — **não verifica nenhum comportamento de nenhum requisito abaixo**.

Para spec Tipo UI, o gate funcional de cada requisito é auditoria visual + automação de acessibilidade (não `pytest` sobre lógica de backend); planejado para a fase RED, nunca executado agora.

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P05-R01 | As nove telas existem e cada uma cobre os 6 estados obrigatórios (vazio, carregando, erro, degradado, sem permissão, sucesso), com degradado nunca apresentado como spinner mudo nem como resultado ausente | cada tela × 6 estados → todos cobertos, nenhum omitido | gate funcional: **PENDENTE** (sem código). Planejado: auditoria `ui-auditor`/`gsd-ui-auditor` + capturas reais `browser-qa-agent`/`visual-diff` por tela × estado | DP-008 |
| GCC-P05-R02 | Ação "Aprovar e persistir" (efeito irreversível) sempre exige modal de confirmação com resumo do que será gravado, escopo de visibilidade e hash de ação visível, idêntico ao validado no servidor; nunca executa direto no primeiro clique | válido → modal antes do efeito; confirmado → botão trava, nunca clicável de novo | gate funcional: **PENDENTE**. Planejado: teste de interação `browser-qa-agent` simulando duplo clique, confirmando efeito único | DP-008 |
| GCC-P05-R03 | Indicador `is_external`, estado "pendente de validação" e estado "degradado" nunca dependem só de cor — sempre texto/rótulo acessível + ícone com forma distinta, com contraste mínimo 3:1 (não-texto) e 4.5:1 (texto) | válido → codificação redundante presente em todos os três indicadores | gate funcional: **PENDENTE**. Planejado: auditoria automatizada de contraste (axe-core ou equivalente) + inspeção manual de forma de ícone | DP-008 |
| GCC-P05-R04 | Tela de Revisão Humana (HITL): foco visível em cada elemento interativo (2.4.7), ordem de leitura por teclado/leitor de tela espelhando a ordem visual trecho-fonte → citação → fato candidato → ações (2.4.3), foco nunca obscurecido por barra de ação fixa ou toast (2.4.11), e timeout de sessão nunca descarta uma correção em andamento sem aviso e extensão (2.2.1) | válido → os quatro critérios verificados nesta tela especificamente | gate funcional: **PENDENTE**. Planejado: auditoria `a11y-architect`/teste automatizado por critério WCAG 2.2, item por item | DP-008 |
| GCC-P05-R05 | Ação "Rejeitar" exige motivo obrigatório antes de confirmar (não submete sem motivo) e o microtexto distingue explicitamente "bloqueado para reuso" de "apagado" — a trilha nunca é apresentada como exclusão | válido → motivo obrigatório, microtexto correto; sem motivo → bloqueado, não submete | gate funcional: **PENDENTE**. Planejado: teste de interação cobrindo o caminho "tentar rejeitar sem motivo" | DP-001, DP-008 |
| GCC-P05-R06 | Toda tela cobre critério de "Target Size" (2.5.8, ≥24×24px CSS) nos botões de ação e "Redundant Entry" (3.3.7) em qualquer fluxo multi-etapa de correção — texto já digitado nunca precisa ser redigitado após erro de validação | válido → tamanho mínimo e não-redigitação verificados | gate funcional: **PENDENTE**. Planejado: auditoria automatizada + teste de interação no fluxo de correção multi-etapa | DP-008 |
| GCC-P05-R07 | Chat/formulário "Descrever Tarefa": streaming de resposta e indicador "digitando" nunca roubam foco do campo de entrada (3.2.1/3.2.2), e todo status de carregamento/conclusão é anunciado uma única vez via `role="status"`/`aria-live="polite"` (4.1.3), nunca por token individual (evita "chatter" para leitor de tela) | válido → anúncio único por transição de status, sem roubo de foco | gate funcional: **PENDENTE**. Planejado: teste com leitor de tela simulado (ex. NVDA/VoiceOver scripted) sobre o fluxo de streaming | DP-008 |
| GCC-P05-R08 | Tentativa de acessar trilha/histórico de outro usuário ou tenant é indistinguível de recurso inexistente (nunca revela que existe mas está bloqueado) | negado por autorização → mesma resposta de "não encontrado" | gate funcional: **PENDENTE**. Planejado: teste de interação tentando acesso cruzado de tenant | DP-008 |

Nenhum requisito acima tem evidência GREEN ainda. Gate funcional declarado como PENDENTE, nunca a inspeção de estado como se verificasse comportamento.

## 5. Estados e regras de falha

Os 6 estados de TELA (vazio, carregando, erro, degradado, sem permissão, sucesso) são obrigatórios por tela e detalhados na seção 10 (campo "Estados de tela"). Esta seção cobre o vocabulário geral de estado do dado/decisão que a UI apresenta, na mesma nomenclatura usada por GCC-P01-P04:

- ausente: nenhuma tarefa descrita, nenhuma claim candidata, nenhuma decisão ainda → tela correspondente mostra o estado "vazio" com orientação de próximo passo, nunca tela em branco sem explicação
- desconhecido: resultado cuja classificação de confidencialidade ou cuja categoria (grupo do pacote JIT) não é clara → marcado explicitamente como pendente/não categorizado na UI, nunca omitido nem promovido a "sucesso" por omissão
- inválido: tarefa descrita fora do formato esperado, ou decisão HITL submetida sem motivo obrigatório (Rejeitar) → bloqueado antes do envio, com a mensagem de validação junto ao campo, nunca submetido
- vazio: busca/recuperação sem nenhum resultado → estado "vazio" nomeado explicitamente ("Não encontramos conhecimento relacionado"), nunca confundido com erro
- indisponível: GenLLMGwy, GenAKLmm ou uma das 4 fontes externas parcialmente ou totalmente indisponível → estado "degradado" nomeando qual serviço e desde quando, nunca apresentado como resultado ausente nem como sucesso parcial silencioso
- negado: clearance ou perfil não alcança o conteúdo/funcionalidade → estado "sem permissão" indicando qual dos dois eixos bloqueou (achado do `ux-designer`: perfil comercial e clearance de conteúdo são eixos independentes, nunca fundidos numa mensagem genérica "acesso negado"); acesso cruzado a trilha de outro tenant devolve a mesma resposta de "não encontrado" (R08), nunca revelando que o recurso existe
- zero: tarefa com zero claims candidatas, ou pacote JIT com todos os grupos vazios → não é erro; UI mostra "sem conhecimento encontrado" explicitamente, nunca inflando com conteúdo não citável

Concorrência: duas decisões HITL simultâneas sobre o mesmo fato (dois revisores) — mesma decisão aberta de GCC-P04 §5, refletida aqui como "a UI não pode assumir que é sempre o único revisor abrindo a tela". Rollback: "Corrigir" sempre preserva a versão anterior visível na trilha (nunca apaga); nenhuma outra reversão é prevista porque nenhum código existe para reverter.

## 6. Cenários RED → GREEN

Não aplicável neste estado (draft). Cenários previstos para a fase RED: revisão HITL com correção multi-etapa interrompida por erro de validação (texto digitado nunca se perde, R06); tela de Lacuna Identificada com uma de quatro fontes indisponível enquanto as outras respondem (cada fonte mantém seu próprio estado, nunca uma média escondendo qual falhou); tentativa de acesso à trilha de outro tenant (R08); dupla confirmação de "Aprovar e persistir" sob clique duplo (R02).

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Exigir Mesa de Luz nível 1 (sem exceção), sem débito para nível 2 ou 3 | DP-008 | A própria tabela de conformidade do Mesa de Luz lista "toda superfície nova" como critério de N1; N3 é isenção nomeada taxativamente só para ferramentas internas de operador já existentes (Streamlit), terminando "quando a superfície deixar de ser ferramenta interna de operador" — GenCorpChat é usado por usuários corporativos de negócio, nunca se qualificaria. N2 está vazio na tabela vigente, sem precedente de uso para superfície nova |
| Escopar esta versão a web e desktop, excluindo mobile | DP-008 | O próprio sistema de design (base + documento Mesa de Luz) deixa mobile/responsivo como território indefinido, não como proibição fundamentada: sem breakpoints, regras de colapso de componente ou comportamento de token em tela pequena especificados em nenhum lugar vigente. Reivindicar conformidade N1 em mobile hoje seria inverificável contra os próprios critérios de aceite (DS-001 a DS-015). O produto formaliza decisão de risco (revisão HITL, aprovação de efeito irreversível) — trabalho de leitura densa que tela pequena prejudica por desenho. `docs/design.md` já citava mobile, mas se declara "direção documental, não interface implementada" — não vinculante frente à Mesa de Luz |
| Tratar o indicador de proveniência externa, o preview de pacote JIT multi-formato e a interface de conversa/citação inline como componentes genuinamente novos, não reaproveitáveis do Mesa de Luz como está hoje | DP-008 | Busca textual confirmou zero ocorrências de "proveniência"/"externa"/"fonte" no documento Mesa de Luz inteiro; o sistema, como está, é de console de governança (3 modos, seletor de tenant, ⌘K), não de chat/conversa. Apresentar esses três como "já cobertos" seria inflar conformidade não verificada |
| Jornada por perfil (seção 10) é inferência de UX do `ux-designer`, não decisão de produto já tomada — sinalizada como pendente de confirmação do owner, não "aprovada" | DP-008 | `GCC-P01-nucleo-retrieve-governado.md` §8 já declara que "controle de perfil (premium/standard/básico), seat e funcionalidade opcional é decidido e aplicado por GenCore/GenLLMGwy antes da chamada chegar aqui... GenCorpChat não lê nem decide nada sobre perfil ou seat". A tabela de jornada por perfil da seção 10 propõe um mapeamento plausível, mas apresentá-lo como fato decidido violaria essa fronteira já fixada em GCC-P01 |
| HITL Obrigatório é disparado pelo risco do conteúdo (contrato, finança, dado regulado, persistência), nunca pelo perfil do usuário — nenhum perfil pode pular revisão | DP-008 | Texto-fonte direto (documento-fonte linha 675), não inferência: nenhuma UI pode propor atalho de "perfil premium pula revisão" |

## 8. Licenciamento, perfil e seat

Não se aplica diretamente a este pacote (DP-003: Gen-MindChat não tem modelo comercial próprio); a jornada por perfil da seção 10 é inferência de UX pendente de confirmação do owner sobre a premissa de mapeamento perfil→funcionalidade (seção 7), nunca fato decidido.

## 9. Segurança, privacidade e tenancy

Threat model consultado com `a11y-architect` e `ux-designer`, não medido (pacote ainda não construído): vazamento de informação por UI revelando contagem exata de resultados ocultos por clearance (mitigação: "alguns resultados ocultos", nunca número exato — documento-fonte linha 1054); acesso cruzado entre tenants via trilha/histórico (R08, mitigação: resposta indistinguível de "não encontrado", DS-014 do Mesa de Luz); confusão entre bloqueio por perfil comercial e bloqueio por clearance de conteúdo nomeada de forma genérica, mascarando a causa real (mitigação: UI sempre nomeia qual dos dois eixos bloqueou). Não medido: tudo — não há código.

## 10. UI/UX (obrigatório se Tipo = UI)

- Jornada por perfil: **inferência de UX pendente de confirmação do owner** (seção 7) — premium: acesso completo às 4 fontes (incluindo Integration APIs e Agent Crawlers), Modo Agente, direito de aprovar persistência; standard: leitura das 4 fontes (Internet, LLM/MicroLLM) sem Integration APIs/Crawlers, HITL Obrigatório, sem Modo Agente; básico: sem nenhuma das 4 fontes (encaminha para alguém habilitado), Automático + HITL quando o conteúdo exigir, só propõe persistência (nunca aprova sozinho). HITL Obrigatório nunca é pulado por nenhum perfil quando o conteúdo exige (contrato, finança, dado regulado, persistência) — regra do documento-fonte, não do perfil.
- Estados de tela: vazio, carregando, erro, degradado, sem permissão e sucesso, detalhados por tela na seção 5 e no parecer do `ux-designer` (seção 7) — degradado nunca vira spinner sem explicação nem resultado ausente; nove telas: Descrever Tarefa, Conhecimento Recuperado, Lacuna Identificada (4 fontes), Rascunho em Produção, Revisão Humana (HITL), Pacote de Entrega JIT, Persistir no GenAKLmm, Painel do Agente, Trilha/Histórico.
- Mesa de Luz: nível 1
- Plataformas: web e desktop (mobile explicitamente fora de escopo nesta versão — decisão derivada, seção 7)
- Acessibilidade: WCAG 2.2 AA
- Interação e movimento: "Aprovar e persistir" abre modal nomeando o efeito e o hash de ação, botão trava após confirmação (nunca clicável duas vezes); "Corrigir resposta" abre editor inline com diff visual e microtexto "sua correção cria uma nova versão; a original continua na trilha"; "Rejeitar" exige motivo obrigatório em modal fechado + texto livre, com microtexto distinguindo "bloqueado para reuso" de "apagado"; streaming de resposta e indicador "digitando" nunca roubam foco, com anúncio único por transição de status (nunca por token); `prefers-reduced-motion` desliga qualquer animação de "processando" sem remover a informação textual do estado.
- Desempenho percebido: primeira resposta da tela "Conhecimento Recuperado" em até 2000 ms (meta inicial de design, a recalibrar com medição real de produção — responsável: wduarte)
- Mockup: **PENDENTE — não aprovado pelo owner.** Candidato de mockup das duas telas mais críticas (Revisão Humana/HITL e Lacuna Identificada/4 fontes), com os tokens Mesa de Luz citados pelos especialistas (estados "Aguardando humano"/"Esperando serviço", tipografia Source Serif 4 para conteúdo citado, IBM Plex Mono para metadado técnico): `https://claude.ai/artifact/YJRi5k4km4wVwcAhTgoh5m`. Este campo só passa a `aprovado em AAAA-MM-DD por owner; ref: <id>` quando o owner revisar esse candidato (ou uma revisão dele) e registrar a aprovação com data — ação que só o owner pode fazer (DP-006). Até lá, o lint mecânico deste campo **falha intencionalmente**; não fabriquei uma aprovação que não ocorreu.
- Aceite visual: método: auditoria com `ui-auditor`/`gsd-ui-auditor` + capturas reais via `browser-qa-agent`/`visual-diff`, por tela × estado; limiar: a calibrar (responsável: wduarte)

## 11. Rastreabilidade e evidência

Não aplicável neste estado (draft) — mesma disciplina de GCC-P02-P04 §11. Os oito requisitos (GCC-P05-R01..R08) estão provados como especificação na seção 4; nenhum tem evidência de código, teste, auditoria visual ou homologação ainda.

## 12. Rollback e critério de saída

Reversão: não se aplica — nenhum código existe para reverter. Definição de pronto para avançar este pacote de "draft" para a fase RED, verificável por comando/ação: (1) `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py docs/specs/packages/GCC-P05-ui-ux-completa.md` passa **sem nenhuma violação**, inclusive a do campo Mockup — o que exige, antes de tudo, que o owner tenha revisado e aprovado com data um mockup real (candidato publicado nesta spec, seção 10); (2) `--hash` sobre esta spec reproduz o hash registrado no pedido de homologação vigente **e** esse pedido tem veredito `HOMOLOGAR`; (3) o mesmo comando sobre `GCC-P01-nucleo-retrieve-governado.md` também reproduz hash com veredito `HOMOLOGAR` vigente; (4) decisão do owner sobre a premissa de jornada por perfil (seção 7/13) registrada, mesmo que a resposta seja "a inferência do `ux-designer` está correta, aprovo como está".

## 13. Decisões abertas

- **DP-006 — aprovação visual do mockup (o único bloqueio que só o owner resolve).** Candidato publicado nesta spec (seção 10). Revisitar assim que o owner revisar.
- **Confirmar a premissa de jornada por perfil (seção 7):** se o mapeamento perfil comercial → acesso a funcionalidade proposto pelo `ux-designer` está correto, dado que `GCC-P01` §8 hoje declara que perfil/seat não é decidido pelo GenCorpChat. Owner precisa confirmar com quem especifica GenCore/GenLLMGwy antes de fechar esta seção como definitiva.
- **Processo de proposta dos três componentes novos** (indicador de proveniência, preview de pacote JIT multi-formato, interface de conversa/citação inline): seguir o caminho indicado pelo `design-system-architect` — (a) `design-system-architect` rascunha a proposta de API sem assumir token novo até prova de necessidade; (b) `ux-designer` valida o modelo de interação; (c) se não introduzir eixo/cor nova, entra como componente comum, sujeito a `audit_design_tokens.py` e DS-001/DS-002, sem ADR; (d) se exigir um 5º eixo semântico ou cor nova, precisa de ADR própria, aprovada pela mesma autoridade de design do MCE; (e) qualquer caminho passa pelo `a11y-architect` antes de fechar. Não resolvido aqui — não decidi o componente, só o processo para decidi-lo.
- **Tela de onboarding de clearance e painel de orçamento/quota do GenLLMGwy:** gaps identificados pelo `ux-designer`, candidatos a revisão futura desta spec, não incluídos nesta versão.
- **Segregação de função na aprovação de persistência** (quem solicitou não pode aprovar a própria proposta, para o perfil Standard): citado como UX recomendado pelo `ux-designer`, não decidido como regra de negócio aqui (depende de GCC-P04 §13, ainda aberto).
- Pedido formal de homologação rasa desta spec: rodada 1 (`pedido-homologacao-rasa-GCC-P05.md`, hash `4a95aa09e6bf`) → **PENDENTE** (2026-11-22) — o homologador confirmou que a única violação mecânica (campo Mockup) é legítima e esperada, não omissão; não encontrou nenhum outro defeito de conteúdo porque o Artifact do mockup é privado e sua ferramenta web não conseguiu acessá-lo para avaliar o conteúdo visual. **Pendência real, não de conteúdo da spec: o owner precisa compartilhar o link do Artifact (ou entregar o mockup por outro canal) antes de uma rodada de homologação poder avaliar o visual.** O veredito HOMOLOGAR desta spec, por si, não dispensa a aprovação do mockup (DP-006) — são dois gates independentes.
