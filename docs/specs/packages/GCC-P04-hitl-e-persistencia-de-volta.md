# SpecDD — GCC-P04 HITL e persistência de volta no GenAKLmm

**Tipo:** Serviço
**Versão/estado:** draft
**Owner:** wduarte
**Data:** 2026-11-22
**SHA do baseline auditado:** não se aplica — nenhum código existe ainda para este pacote
**Origem:** DP-001, DP-002, DP-005
**Dependências bloqueantes:** GCC-P01 — **satisfeita** (cinco rodadas de homologação rasa; HOMOLOGAR para o hash corrente `38c993bfb035`, com o fix de Content-Type (`dc6b3fc`) reverificado no código pelo homologador — ver `GCC-P02-sintese-pacote-jit-sob-requisicao.md` cabeçalho, atualizado em 2026-11-23); **e, de forma mais restritiva, o próprio GenAKLmm — medido nesta sessão (2026-11-22), não existe ainda nenhuma rota pública, contrato ratificado ou adapter de autorização do GenCore0 que permita a este pacote persistir conhecimento novo via o pipeline Ingest→Govern** (seção 3 e DP-005 detalham a medição). Este pacote não avança para RED enquanto essa lacuna não fechar do lado do GenAKLmm — a parte que não depende dela (captura da decisão HITL) pode avançar isoladamente, ver seção 2.

## 1. Problema, contexto e objetivo

Quem precisa do resultado: a mesma pessoa usuária de GCC-P01/GCC-P02, depois de receber um rascunho de resposta ou um pacote JIT com conteúdo que ainda não existe como fato da organização (informação sintetizada, corrigida ou vinda de uma das 4 fontes externas de GCC-P03). Hoje essa pessoa não tem nenhum mecanismo formal para aprovar, corrigir ou rejeitar esse conteúdo antes dele se perder — e, se aprovado, não existe nenhum caminho real para ele voltar ao GenAKLmm como conhecimento reutilizável por outros usuários, agentes e GenDecisions.

O documento-fonte V3 descreve o fluxo completo nas seções 18 (Passo 4 "Produzir com HITL" e Passo 6 "Persistir") e 20 ("Human in the Loop e persistência de volta: COMO validar e reaprender", `docs/sources/genaklmm-corpchat-decisions-v3/document-high-res.md` linhas 667, 671 e 720-738): "Nenhuma informação nova de alto impacto persiste sem validação"; "Após aprovação, novo conhecimento passa por Ingest até Govern. A conversa que o gerou vira Fonte. Chunks validados viram nós. Claims validadas viram fatos. Validador humano vira atributo de proveniência."

Investigação feita antes de escrever esta spec (2026-11-22, detalhe completo em DP-005): medi o estado real do pipeline Ingest→Govern no repositório GenAKLmm, como exigido por `docs/specs/gencorpchat.md` §7 antes de especificar este pacote. **Achado central:** existem peças internas isoladas e testadas da extremidade "Govern" (ledger de admissão idempotente, binding de snapshot de governança), mas **nenhuma rota pública as consome hoje**, não existe adapter de autorização real do GenCore0 (só dublês de teste) e o despacho de vetorização/grafo não tem backend. Por isso este pacote cobre, por ora, só a parte sob responsabilidade do GenCorpChat (capturar a decisão humana e montar o payload de proveniência) — a chamada real de persistência fica como decisão aberta bloqueada por dependência externa, não inventada aqui.

## 2. Escopo e não objetivos

**Escopo:** um serviço que recebe um rascunho com citações (de GCC-P01 e, quando existir, do pacote de GCC-P02) e as claims/chunks candidatos a conhecimento novo (de GCC-P03, quando aplicável), apresenta a decisão humana obrigatória (Validar, Corrigir, Rejeitar, Classificar — seção 20 do documento-fonte, tabela da linha 722), registra essa decisão com aprovador, timestamp e escopo, e monta o payload de proveniência (conversa como Fonte, chunks validados, claims validadas, validador humano como atributo) pronto para ser entregue ao dono real da persistência.

**Não objetivos:** a chamada de persistência em si contra o pipeline Ingest→Govern do GenAKLmm (decisão aberta DP-005, bloqueada por dependência externa — seção 13); qualquer mecanismo de autorização/PDP da gravação (dono é GenCore0, via adapter ainda não ratificado — seção 3); re-execução das 8 etapas do pipeline (Ingest/Normalize/Dedup/Resolve/Classify/Vectorize/Graph/Govern são do GenAKLmm, nunca duplicadas aqui); qualquer UI (GCC-P05); a montagem do pacote de busca em si (GCC-P02) ou a captura das 4 fontes externas em si (GCC-P03) — este pacote só consome o que elas produzem.

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam diretamente a este pacote pela mesma razão de GCC-P01/P02 (`AGENTS.md` deste repositório veta Event Fabric como dependência direta). GenCore0 é citado na matriz abaixo como dono de uma porta que este pacote **consome, não implementa**. Banco de dados: não se aplica a este pacote diretamente — mas o pacote tem, sim, estado próprio durável (o registro da decisão HITL em si, exigido por R05 a nunca se perder), cujo dono/store/contrato **não estava definido na primeira revisão desta spec**; corrigido abaixo (achado da homologação rasa rodada 1, 2026-11-22).

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Captura da decisão humana (Validar/Corrigir/Rejeitar/Classificar) e montagem do payload de proveniência | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |
| **Registro durável da decisão HITL em si** (estado "aprovada, persistência pendente" de R05; nunca perdido, mesmo com GenAKLmm indisponível) | GenCorpChat (este pacote, novo) — **correção da homologação rasa rodada 1**: a primeira revisão citava esse registro como "nenhum dono ainda" sem de fato declarar um, contradizendo a seção 3 original | store e schema exatos (banco próprio deste pacote? fila durável? arquivo append-only?) **não decididos nesta revisão** — decisão aberta, seção 13, e gate de saída explícito, seção 12 |
| Persistência do conhecimento validado via pipeline Ingest→Govern | GenAKLmm | **existe internamente** (`memory_admission_store.py`: `AdmissionStore`; `memory_governance_store.py`: `GovernedAdmissionStore`, binding de `GovernanceSnapshot`), mas **sem rota pública** — medido nesta sessão por `grep` em `integracoes/` e `context_broker.py` do GenAKLmm: zero chamadas a `memory_admission`/`memory_governance` fora dos próprios módulos internos e de `tests/c1_sql/`. Contrato público ainda não existe (DP-005) |
| Autorização/PDP da admissão (quem pode aprovar persistência de qual escopo) | **nenhum dono ainda, de fato** | `GovernedAdmissionStore` exige `authorizer` e `governance_resolver` explícitos no host; o contrato (`docs/contracts/memory-admission-v1.md` do GenAKLmm, linha 11-12) declara: "Só um adapter Core0 ratificado poderá fornecer essa porta na composição integrada. Fakes são exclusivamente de teste." Nenhum adapter ratificado existe hoje — mesma lacuna que P05-D05 do GenCore1 (`ADR-GC1-0002`), mas do lado do GenAKLmm, não documentada em nenhum ADR até esta spec |
| Despacho de vetorização/grafo depois da admissão | **nenhum dono ainda, de fato** | `docs/contracts/memory-admission-v1.md` do GenAKLmm, linha 52: "Work/Outbox só pending, sem dispatcher/lease/ack de backend nesta unidade" |

| Pronto para container | Atende | Justificativa | Comando de verificação (planejado; arquivo ainda não existe) |
|---|---|---|---|---|
| Stateless (estado em store externo) | sim | por desenho, a decisão HITL registrada é entregue ao dono real de persistência assim que ele existir; nenhum estado acumulado entre chamadas é previsto além de um registro de auditoria append-only — não medido porque o código ainda não existe | `grep -n "self\._" gencorpchat/hitl_persist.py` → esperado só atribuições dentro de `__init__` |
| Configuração por ambiente; segredos por referência | n/a | este pacote não terá segredo próprio; autenticação contra GenAKLmm, quando o contrato existir, é responsabilidade do adapter GenCore0 citado na seção 3, não deste pacote | `grep -rn "os\.environ\|os\.getenv" gencorpchat/hitl_persist.py` → esperado vazio |
| Um processo por responsabilidade | sim | por desenho, uma responsabilidade (captura de decisão HITL + montagem de payload); não medido porque o código ainda não existe | `grep -n "^class \|^def " gencorpchat/hitl_persist.py` → esperado só as classes/funções desta responsabilidade |
| Health e readiness, encerramento gracioso | não | mesma lacuna já registrada em GCC-P01/P02 | `grep -rniE "health|readiness" gencorpchat/hitl_persist.py` → esperado vazio (gap declarado) |
| Contrato versionado | não | nenhum campo de versão de contrato foi desenhado ainda para o payload de decisão HITL; gap a resolver na fase RED | `grep -n "schema_version" gencorpchat/hitl_persist.py` → esperado vazio até a fase RED decidir o campo |
| Idempotência nas operações com efeito | não | a decisão HITL em si (aprovar/corrigir/rejeitar) é uma operação com efeito local (muda o estado de um rascunho) e ainda não tem idempotência implementada; a idempotência real da persistência remota é do GenAKLmm (`AdmissionStore` já declara idempotência por `IdempotencyKey`, `docs/contracts/memory-admission-v1.md` linha 22-26), mas este pacote ainda não chama essa porta — gap a resolver na fase RED de como a decisão local se torna idempotente ao ser reenviada | `grep -n "idempotency" gencorpchat/hitl_persist.py` → esperado vazio até a fase RED |
| Imagem mínima e versão pinada | não | não existe Dockerfile nem código para empacotar ainda | `test -f Dockerfile && echo encontrado \|\| echo "nao encontrado"` → esperado `nao encontrado` |
| Sem dependência de host | sim | por desenho, este pacote não chama diretamente banco, rede ou subprocess — a verificar de novo quando o código existir | `grep -rn "import socket\|import requests\|import httpx\|import subprocess\|import urllib" gencorpchat/hitl_persist.py` → esperado vazio |

## 4. Requisitos e aceite

**Inspeção de estado (não é verificação de requisito):** `test -f tests/test_gcc_p04_hitl_e_persistencia.py && echo existe || echo "nao existe (draft)"` → esperado e reproduzido nesta sessão: `nao existe (draft)`. Isto só confirma que o pacote está em `draft` — **não verifica nenhum comportamento de nenhum requisito abaixo** (mesma correção de GCC-P02, hash `f3be7387f53d`).

Cada requisito abaixo declara, na coluna "Comando de verificação": o gate funcional como **PENDENTE** (sem código, não executável), e o teste planejado para a fase RED.

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P04-R01 | Rascunho com pelo menos uma claim candidata (de GCC-P01/GCC-P02 e, quando houver, de GCC-P03) gera uma decisão HITL pendente, com todas as claims, seus chunk_ids e a marca `is_external` de cada uma preservada sem perda | válido → decisão pendente criada | gate funcional: **PENDENTE** (sem código, não executável). Planejado para fase RED: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_draft_with_candidate_claims_creates_pending_hitl_decision` | DP-001 |
| GCC-P04-R02 | Rascunho sem nenhuma claim candidata não oferece decisão HITL (não é erro — não há o que validar) | vazio → nenhuma decisão oferecida, sem erro | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_draft_without_candidate_claims_offers_no_hitl_decision` | DP-001 |
| GCC-P04-R03 | Decisão "Validar" (aprovar) registra aprovador, timestamp e escopo exato do que foi aprovado; decisão "Corrigir" cria uma nova versão da claim com trilha para a anterior, sem apagar o rascunho original; decisão "Rejeitar" registra o motivo e marca a claim para nunca ser reutilizada sem nova revisão; decisão "Classificar" registra a classificação humana de confidencialidade e ela vence a automática, com a justificativa — as quatro ações da tabela da seção 20 do documento-fonte (linha 722-728), sem fundir nenhum par | válido → cada ação com o efeito distinto correspondente | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_each_hitl_action_produces_its_distinct_recorded_effect` | DP-001 |
| GCC-P04-R04 | Claim aprovada monta o payload de proveniência completo (conversa como Fonte, chunk(s) validado(s), claim validada, validador humano como atributo) antes de ser entregue ao dono real de persistência; payload incompleto (faltando qualquer um desses quatro campos) nunca é entregue | válido → payload completo; inválido → bloqueado antes da entrega | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_approved_claim_builds_complete_provenance_payload_or_blocks` | DP-001 |
| GCC-P04-R05 | Enquanto o GenAKLmm não expuser rota pública de Ingest→Govern (dependência bloqueante, cabeçalho), a decisão HITL aprovada fica registrada localmente como "aprovada, persistência pendente" — nunca é descartada, nunca é falsamente marcada como persistida | aprovado + dependência externa indisponível → persistência pendente, nunca perdida nem fingida | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_approved_decision_without_downstream_route_stays_pending_never_discarded_never_faked` | DP-005 |
| GCC-P04-R06 | Decisão "Rejeitar" bloqueia reutilização da claim rejeitada em qualquer resposta futura, até nova revisão humana explícita | rejeitado → bloqueado para reutilização | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p04_hitl_e_persistencia.py::test_rejected_claim_blocks_reuse_until_new_review` | DP-001 |

Nenhum requisito acima tem evidência GREEN ainda. Declarar o gate funcional como PENDENTE (nunca a inspeção de estado como se verificasse comportamento) segue a correção já aplicada em GCC-P02.

## 5. Estados e regras de falha

- ausente: rascunho sem nenhum campo de claim (estrutura malformada, não "zero claims") → 422, nenhuma decisão HITL oferecida
- vazio: rascunho válido com zero claims candidatas (R02) → não é erro; nenhuma decisão oferecida, sem bloquear a entrega do rascunho em si (que segue por GCC-P02/formato de entrega, fora de escopo aqui)
- inválido: claim sem `chunk_id` ou sem identificação de quem a propôs (humano ou fonte externa) → rejeitada automaticamente antes de chegar à decisão HITL, nunca oferecida como se fosse válida
- desconhecido: claim cuja fonte não declara `is_external` nem como proprietária (ambíguo) → tratada como externa por padrão (regra de proveniência da seção 20: "Sem fonte, é rascunho, não conhecimento"), nunca promovida a proprietária por omissão
- indisponível: o dono real de persistência (GenAKLmm) está inacessível ou a rota pública simplesmente não existe ainda (estado atual, medido) → decisão HITL aprovada permanece "aprovada, persistência pendente" (R05); decisão HITL em si (Validar/Corrigir/Rejeitar/Classificar) continua funcionando independente da disponibilidade do destino, porque é uma operação local
- negado: quando o adapter de autorização do GenCore0 existir e negar a admissão (PDP) → decisão HITL permanece registrada como aprovada pelo humano, mas a persistência fica marcada "negada pela autorização", com o motivo devolvido pelo PDP, nunca inferido
- zero: claim aprovada mas sem nenhum chunk associado (contradição de schema) → tratada como inválida (acima), nunca como "aprovada sem conteúdo"

Concorrência: duas decisões HITL sobre a mesma claim (ex.: dois revisores) — decisão técnica a tomar na construção (último vence? primeiro vence? exige resolução explícita?), registrada aqui como decisão aberta (seção 13), não resolvida nesta spec. Rollback: "Corrigir" sempre preserva a versão anterior com trilha (R03); nenhuma outra reversão é prevista porque nenhum código existe para reverter.

## 6. Cenários RED → GREEN

Não aplicável neste estado (draft). Cenários previstos para a fase RED: claim de fonte externa (GCC-P03) aprovada preservando `is_external` e `source_url` no payload final; duas correções sucessivas da mesma claim preservando a trilha completa; decisão aprovada quando o GenAKLmm está indisponível, verificando que nada é perdido nem fingido ao reconectar.

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Escopar este pacote só à captura da decisão HITL e à montagem do payload de proveniência, deixando a chamada real de persistência como decisão aberta bloqueada | DP-005 | Medição de 2026-11-22 (seção 1, detalhe em DP-005) confirmou que o GenAKLmm não expõe hoje nenhuma rota pública para a persistência de conhecimento vindo de conversa; especificar a chamada real agora exigiria inventar um contrato que não existe do lado de dentro do GenAKLmm, violando a regra de nunca apresentar arquitetura planejada como implementação comprovada |
| Tratar "autorização/PDP da admissão" como "nenhum dono ainda, de fato" em vez de atribuí-la ao GenCore0 sem ressalva | DP-005 | O próprio contrato do GenAKLmm (`memory-admission-v1.md`) declara que só um adapter Core0 **ratificado** pode prover essa porta, e que hoje só existem dublês de teste; atribuir ao GenCore0 sem essa ressalva inflaria uma composição que ainda não existe de fato — mesma disciplina já aplicada pelo `ADR-GC1-0002` ao declarar D05 como contrato bilateral bloqueado por falta de repositório/API do outro lado |

## 8. Licenciamento, perfil e seat

Não se aplica: pela mesma razão de GCC-P01/P02 — DP-003 decide que Gen-MindChat não tem modelo comercial próprio; perfil/seat é decidido antes da chamada chegar a este pacote.

## 9. Segurança, privacidade e tenancy

Threat model previsto, não medido (pacote ainda não construído): um humano aprovar persistência de dado fora do escopo que deveria ter clearance para validar (mitigação prevista: registrar o escopo exato aprovado, R03, para auditoria posterior — a verificar se o escopo aprovado é checado contra o clearance do aprovador na construção, ou se isso é exclusivamente do PDP futuro do GenCore0); perda silenciosa de uma decisão aprovada quando o destino está indisponível (mitigação: R05, nunca descartar nem fingir). Dado Regulado ou de alto impacto (seção 20 do documento-fonte) exige HITL obrigatório, nunca modo Automático — a verificar na construção como este pacote distingue os dois modos, hoje não especificado (decisão aberta, seção 13). Não medido: tudo — não há código.

## 10. UI/UX (obrigatório se Tipo = UI)

Não se aplica: Tipo = Serviço, sem UI prevista neste pacote — a tela de revisão HITL (onde o humano de fato vê o rascunho e decide) é GCC-P05, consumidora deste serviço.

## 11. Rastreabilidade e evidência

Não aplicável neste estado (draft) — mesma disciplina de GCC-P02 §11. Os seis requisitos (GCC-P04-R01..R06) estão provados como especificação na seção 4; nenhum tem evidência de código, teste ou homologação ainda.

## 12. Rollback e critério de saída

Reversão: não se aplica — nenhum código existe para reverter. Definição de pronto para avançar este pacote de "draft" para a fase RED, verificável por comando: (1) `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md` reproduz o hash registrado no pedido de homologação vigente **e** esse pedido tem veredito `HOMOLOGAR` registrado; (2) o mesmo comando sobre `GCC-P01-nucleo-retrieve-governado.md` também reproduz hash com veredito `HOMOLOGAR` vigente (dependência bloqueante, cabeçalho); (3) **adicionalmente a (1)/(2), este pacote só avança para RED na parte de persistência real quando o GenAKLmm publicar e o owner confirmar a existência de uma rota pública para Ingest→Govern que aceite conversa como Fonte** — até lá, apenas a parte de captura de decisão HITL (R01-R04, R06) pode avançar para RED de forma independente, com R05 mantendo o comportamento "aprovada, pendente"; (4) **o dono/store/contrato do registro durável da decisão HITL (seção 3, achado da homologação rasa rodada 1, 2026-11-22) está decidido e nomeado** — mesmo R01-R04/R06 não avançam para RED sem isso, porque dependem de onde e como a decisão é persistida localmente.

## 13. Decisões abertas

- **DP-005 — persistência real de volta ao GenAKLmm adiada até existir rota pública** (esta spec formaliza a medição; decisão de adiar segue o mesmo padrão de DP-004 para GCC-P02). Revisitar quando o GenAKLmm publicar o contrato de Ingest→Govern para conhecimento originado de conversa, com adapter Core0 ratificado.
- Como este pacote distingue modo Automático de modo HITL Obrigatório (seção 20 do documento-fonte: "informação nova de alto impacto, contrato, finança, dado Regulado" exige HITL obrigatório) — não especificado aqui; candidato a resolução na fase RED ou a uma decisão derivada própria antes dela.
- Concorrência entre dois revisores sobre a mesma claim (seção 5) — não investigado.
- Como o escopo aprovado por um humano (R03) se relaciona com o clearance desse humano — não especificado; pode depender do adapter GenCore0 ainda inexistente (seção 3).
- **Store/schema do registro durável da decisão HITL** (achado da homologação rasa rodada 1, ver seção 3) — banco próprio deste pacote, fila durável ou arquivo append-only; não decidido nesta revisão, gate de saída adicionado (seção 12, item 4).
- Pedido formal de homologação rasa desta spec: rodada 1 (`pedido-homologacao-rasa-GCC-P04.md`, hash `49e4adf1ffdc`) → **PENDENTE** (2026-11-22) — achado único: dono/store do registro HITL local não definido em §3, corrigido nesta revisão. Nova rodada exigida após o hash mudar com esta revisão.
