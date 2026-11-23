# DP-005 — Persistência real de volta ao GenAKLmm (Ingest→Govern) adiada até existir rota pública

**Data:** 2026-11-22
**Decidida por:** arquiteto (derivada; medição técnica, sem escolha de valor do owner)
**Escopo:** GenCorpChat; pacote GCC-P04

## Decisão

GCC-P04 especifica a captura da decisão HITL (Validar/Corrigir/Rejeitar/Classificar) e a montagem do payload de proveniência (conversa como Fonte, chunks validados, claims validadas, validador humano), mas **não especifica a chamada real de persistência contra o pipeline Ingest→Govern do GenAKLmm**, porque essa rota não existe hoje do lado do GenAKLmm. A decisão HITL aprovada, enquanto essa lacuna não fechar, fica registrada localmente como "aprovada, persistência pendente" (GCC-P04-R05) — nunca descartada, nunca falsamente marcada como persistida.

## Medição que sustenta a decisão (2026-11-22)

Comando `docs/specs/gencorpchat.md` §7 exigia medir o estado real do pipeline Ingest→Govern no repositório GenAKLmm antes de especificar GCC-P04. Medição feita nesta sessão, no repositório `/Users/wduarte/Projetos DEV/GenAKLmm`:

1. **Existe código interno** para a extremidade "Govern": `memory_admission_store.py` (`AdmissionStore` — ledger idempotente de admissão, com `authorizer` e `clock` injetáveis) e `memory_governance_store.py` (`GovernedAdmissionStore` — exige também `governance_resolver`, faz o binding de um `GovernanceSnapshot`). Ambos têm testes offline e SQL (`tests/c1_sql/test_memory_admission_store.py`, `test_memory_governance_store.py`).
2. **Não existe rota pública que os consuma.** `grep -rln "memory_admission\|memory_governance" integracoes/` no repositório GenAKLmm devolveu vazio; `grep -n "admission\|governance" context_broker.py` (o módulo que GCC-P01 já consome via `ContextBroker`/`build_mind_chat_endpoint`) também devolveu vazio. Os únicos consumidores de `AdmissionStore`/`GovernedAdmissionStore` fora de `tests/` são outros módulos internos do próprio GenAKLmm (`memory_lifecycle_store.py`, `memory_restore_admission.py`, `memory_recovery_store.py`) — nenhum deles expõe uma API externa.
3. **Não existe adapter de autorização real do GenCore0.** O próprio contrato (`docs/contracts/memory-admission-v1.md`, linhas 11-12, do GenAKLmm) declara: "Approval é retorno da porta confiável, não campo aceito no payload. Só um adapter Core0 ratificado poderá fornecer essa porta na composição integrada. Fakes são exclusivamente de teste." Não há, até esta data, nenhum ADR ou código do GenCore0/GenAKLmm ratificando esse adapter.
4. **O despacho de vetorização/grafo não tem backend.** Mesmo contrato, linha 52: "Work/Outbox só pending, sem dispatcher/lease/ack de backend nesta unidade."
5. **O resultado mais avançado hoje é `recorded_locally`/`pending_replica`.** `docs/contracts/governance-snapshot-v1.md` (GenAKLmm), linha 85: "O resultado permanece `recorded_locally` / `pending_replica`; nada libera consulta pública ou release." Ou seja, mesmo quando algo é admitido com sucesso nessas unidades internas, ele não fica disponível para busca/uso por outros usuários, agentes ou GenDecisions — a própria "liberação" que fecharia o pipeline em "Govern" ainda não existe.

## Opções consideradas

- **Adiar (escolhida):** especificar só a parte sob responsabilidade do GenCorpChat (GCC-P04-R01 a R04, R06) e declarar R05 como o comportamento correto enquanto a lacuna existir; revisitar quando o GenAKLmm publicar a rota pública e o adapter Core0 ratificado.
- **Especular o contrato agora:** escrever como se a rota pública já existisse ou fosse trivial de adicionar. Custo: inventaria uma API de outro repositório sem autoridade para isso (violaria a mesma regra que `AGENTS.md` do GenCorpChat e `ADR-GC1-0002` do GenCore1 já respeitam em casos análogos) e produziria uma spec que não passaria no comando de verificação exigido pelo lint.
- **Bloquear GCC-P04 inteiro até a lacuna fechar:** descartada porque parte real do pacote (a captura de decisão HITL) não depende da lacuna e pode avançar isoladamente, trazendo valor sem esperar outro repositório.

## Derivadas autorizadas

- GCC-P04 especifica R01-R04 e R06 como specificáveis e potencialmente avançáveis para RED de forma independente; R05 formaliza o comportamento correto diante da lacuna (nunca perder, nunca fingir).
- Nenhuma spec de contrato de Ingest→Govern é escrita neste repositório até o GenAKLmm publicar o seu.

## O que continua em aberto

- Quando o GenAKLmm publicar a rota pública, revisitar esta decisão e escrever o requisito de chamada real de persistência em GCC-P04 (ou em revisão dele).
- Quem no ecossistema Gen* é owner de ratificar o adapter Core0 citado no contrato do GenAKLmm — não é decisão deste repositório; candidato a escalar ao owner se o atraso bloquear roadmap real.
