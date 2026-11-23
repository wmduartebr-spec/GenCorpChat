# SpecDD — GCC-P03 Quatro fontes de informação nova, governadas

**Tipo:** Serviço
**Versão/estado:** draft
**Owner:** wduarte
**Data:** 2026-11-22
**SHA do baseline auditado:** não se aplica — nenhum código existe ainda para este pacote
**Origem:** DP-001, DP-002
**Dependências bloqueantes:** GCC-P01 (mesma cadeia de homologação de GCC-P02); **decisão pesada confirmada por consulta a `security-reviewer`** (2026-11-22, seção 7) — este pacote não avança para RED sem (a) ADR de avaliação OSS para qualquer biblioteca de crawling/HTTP/webhook adotada (`references/protocolo-oss.md`) e (b) os gates de segurança da seção 4 (GCC-P03-R02, R03, R05, R07, R08) com evidência GREEN antes de qualquer conector ou crawler real ser ligado a uma fonte de produção.

## 1. Problema, contexto e objetivo

Quem precisa do resultado: a mesma pessoa usuária de GCC-P01/GCC-P02, no Passo 3 do fluxo de sessão do documento-fonte ("Identificar lacuna: verificar o que falta. Se memória não tem, acionar 4 fontes de informação nova, com aprovação do usuário quando necessário" — `docs/sources/genaklmm-corpchat-decisions-v3/document-high-res.md` linha 665). Problema observável: hoje o GenAKLmm só responde com o que já está na memória governada (GCC-P01); quando a memória tem lacuna, não existe nenhum caminho formal e governado para buscar informação nova fora dela.

O documento-fonte (seção 18, tabela "As 4 fontes de informação nova, com COMO", linhas 677-692) nomeia as quatro fontes e o COMO de cada uma: **(1) Internet** — busca web, documentos públicos, notícias, normas, preços, concorrentes; **(2) LLMs e MicroLLMs via GenLLMGwy** — síntese, extração, tradução, análise; **(3) Integration APIs e fontes diretas** — APIs de sistemas, parceiros, governo, bancos externos, webhooks, inclusive escrita de volta (criar ticket, atualizar CRM); **(4) Agent Crawlers** — agentes que navegam, coletam e monitoram fontes autorizadas. Regra de proveniência comum às quatro, inegociável: "Informação externa nunca vira fato proprietário sem validação humana e sem marca de origem... Sem fonte, é rascunho, não conhecimento" (linha 692).

O próprio roteiro do produto já rotula este pacote como **decisão pesada** antes de eu escrever a spec (`docs/specs/gencorpchat.md` linha 72: "Agent Crawlers tocam robots.txt/termos de terceiros; Integration APIs têm escrita externa"). Por isso, antes de redigir esta spec, consultei `security-reviewer` (read-only, 2026-11-22) especificamente sobre os riscos reais das quatro fontes — o resultado está incorporado nos requisitos da seção 4 e citado na seção 7.

## 2. Escopo e não objetivos

**Escopo:** quatro mecanismos de captura governada de informação nova — um por fonte — que produzem claims candidatas com proveniência completa (`is_external=true`, `source_url`, data de coleta, identificação da fonte), prontas para serem submetidas à decisão humana (GCC-P04). Inclui a guarda de segurança comum exigida para qualquer chamada de rede feita por essas fontes (seção 3).

**Não objetivos:** a decisão humana de validar/corrigir/rejeitar o que as 4 fontes capturam (GCC-P04); a persistência do que for aprovado no GenAKLmm (GCC-P04, por sua vez bloqueado por DP-005); a montagem do pacote JIT em si (GCC-P02); qualquer UI de configuração de conector/crawler (GCC-P05); a escolha final da biblioteca de crawling/HTTP (decisão pesada própria, seção 13, exige ADR antes do RED); qualquer disparo automático (mesma razão de DP-004 — este pacote só é acionado quando GCC-P02/sessão identifica lacuna e, nas fontes que exigem, com aprovação explícita do usuário, linha 665 do documento-fonte).

## 3. Composição e dependências

GenCore0 e GenEvent-Fabric não se aplicam diretamente pela mesma razão de GCC-P01/P02 (`AGENTS.md` veta Event Fabric como dependência direta). Banco de dados: não se aplica a este pacote — nenhuma das quatro captura tem estado próprio além do registro append-only de auditoria (dono: mesmo log de GCC-P01, a confirmar na construção).

| Regra de negócio | Dono único | Contrato |
|---|---|---|
| Roteamento e execução de chamada a LLM/MicroLLM | GenLLMGwy (existente) | GenCorpChat nunca chama SDK de modelo diretamente, só via GenLLMGwy — mesmo princípio de GCC-P01/P02 para o retrieval. **Achado do `security-reviewer` (seção 7): a regra do documento-fonte "dado Restrito nunca vai a modelo externo" (seção 17, linha 623) é premissa herdada do documento V3, não confirmada nesta sessão como contrato já testado dentro do `docs/DECISOES.md` do GenLLMGwy — não afirmar aqui como garantia existente; verificar antes do RED (decisão aberta, seção 13)** |
| Custódia de segredo/credencial de conector e de crawler autenticado | GenCore0 (existente, `ClienteDeSegredosPort`/OpenBao — confirmado em `GenCore0/CHANGELOG.md:44` pelo `security-reviewer`) | nenhuma credencial de Integration API ou crawler é armazenada por este pacote; sempre por referência ao vault do GenCore0 |
| Guarda de SSRF (bloqueio de RFC1918, loopback, link-local, metadata de cloud, com proteção a DNS rebinding) para toda chamada de rede feita por Internet, Integration APIs e Agent Crawlers | **nenhum dono ainda, de fato** | achado do `security-reviewer`: é a mesma regra para as três fontes que fazem fetch de rede — "uma regra, um dono" exige um componente único, não triplicado; candidato a pacote reaproveitável, decisão aberta (seção 13), não resolvida aqui |
| Classificação de confidencialidade do conteúdo capturado | GenAKLmm (existente, `classificacao_ingestao.py`/etapa Classify do pipeline) | reaproveitado só quando o conteúdo capturado entrar no pipeline Ingest→Govern (bloqueado por DP-005); até lá, este pacote só registra a classificação declarada pela própria fonte no payload candidato, sem persistir |
| Captura governada por fonte (Internet, LLM/MicroLLM, Integration APIs, Agent Crawlers) | GenCorpChat (este pacote) | novo; ver requisitos seção 4 |

| Pronto para container | Atende | Justificativa | Comando de verificação (planejado; arquivo ainda não existe) |
|---|---|---|---|---|
| Stateless (estado em store externo) | sim | por desenho, cada captura depende só da requisição recebida; cache de resposta de API (TTL) é o único estado previsto, e fica em store externo, não em memória do processo — não medido porque o código ainda não existe | `grep -n "self\._" gencorpchat/fontes_externas.py` → esperado só atribuições dentro de `__init__` |
| Configuração por ambiente; segredos por referência | sim | segredo de conector/crawler é só referência ao vault do GenCore0 (seção 3); nenhum segredo é mantido pelo pacote | `grep -rn "os\.environ\|os\.getenv" gencorpchat/fontes_externas.py` → esperado vazio |
| Um processo por responsabilidade | não | granularidade (quatro módulos/deployables ou um só processo com quatro adaptadores) é decisão técnica ainda não tomada, a decidir na construção respeitando "uma regra, um dono" e evitando monólito distribuído (`reuso-e-servicos-unicos.md` regra 4); não medido porque o código ainda não existe | a definir na fase RED |
| Health e readiness, encerramento gracioso | não | mesma lacuna já registrada em GCC-P01/P02 | `grep -rniE "health|readiness" gencorpchat/fontes_externas.py` → esperado vazio (gap declarado) |
| Contrato versionado | não | nenhum campo de versão de contrato foi desenhado ainda para o payload de claim candidata; gap a resolver na fase RED | `grep -n "schema_version" gencorpchat/fontes_externas.py` → esperado vazio |
| Idempotência nas operações com efeito | não | leitura (Internet, LLM, leitura de Integration API, Crawler) não tem efeito; escrita de Integration API tem efeito e precisa de idempotência amarrada à aprovação HITL (GCC-P03-R04) — ainda não implementada, a fazer na construção | `grep -n "idempotency" gencorpchat/fontes_externas.py` → esperado vazio até a fase RED |
| Imagem mínima e versão pinada | não | não existe Dockerfile nem código para empacotar ainda; também depende da ADR de biblioteca OSS ainda não escrita (seção 13) | `test -f Dockerfile && echo encontrado \|\| echo "nao encontrado"` → esperado `nao encontrado` |
| Sem dependência de host | não | três das quatro fontes (Internet, Integration APIs, Agent Crawlers) fazem chamadas de rede reais por natureza; "sem dependência de host" aqui significa sem caminho absoluto fixo nem `localhost` hardcoded, não "sem rede" — ainda não verificável porque o código não existe | `grep -rn "localhost\|127\.0\.0\.1" gencorpchat/fontes_externas.py` → esperado vazio (exceto teste) |

## 4. Requisitos e aceite

**Inspeção de estado (não é verificação de requisito):** `test -f tests/test_gcc_p03_quatro_fontes.py && echo existe || echo "nao existe (draft)"` → esperado e reproduzido nesta sessão: `nao existe (draft)`. Confirma só que o pacote está em `draft` — **não verifica nenhum comportamento de nenhum requisito abaixo** (mesma disciplina de GCC-P02, hash `f3be7387f53d`).

| ID | Requisito | Estados | Comando de verificação | Origem |
|---|---|---|---|---|
| GCC-P03-R01 | Busca na Internet registra query, fontes retornadas, data de coleta e o que foi usado; toda claim candidata vem marcada `is_external=true`, `source_url`, data de coleta e validador pendente; nunca mistura com claim proprietária no mesmo objeto | válido → claim candidata completa | gate funcional: **PENDENTE** (sem código). Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_internet_search_produces_fully_provenanced_candidate_claim` | DP-001 |
| GCC-P03-R02 | Guarda de SSRF compartilhada bloqueia qualquer fetch (Internet, Integration API, Crawler) para RFC1918, loopback, link-local ou metadata de cloud, inclusive quando o destino só é descoberto depois de um redirecionamento (proteção a DNS rebinding) — achado do `security-reviewer`, seção 7 | bloqueado → negado antes de qualquer conexão de saída real | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_shared_ssrf_guard_blocks_internal_and_metadata_targets_including_after_redirect` | DP-007 |
| GCC-P03-R03 | Síntese via LLM/MicroLLM só ocorre através do GenLLMGwy; teste automatizado por análise estática (AST) comprova ausência de qualquer import de SDK de modelo fora do adaptador do GenLLMGwy, no mesmo padrão já usado pelo GenLLMGwy para comprovar que PII não entra em cache | válido → só GenLLMGwy chamado; violação → teste de AST falha no CI, nunca em runtime silencioso | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_ast_scan_confirms_no_direct_model_sdk_import` | DP-001, DP-007 |
| GCC-P03-R04 | Escrita via Integration API (criar ticket, atualizar CRM, enviar proposta) exige decisão HITL registrada (aprovador, payload exato enviado, resposta da API) antes do envio; retry da mesma escrita, com a mesma chave de idempotência amarrada à aprovação, nunca duplica o efeito externo | válido → escrita única mesmo sob retry; sem aprovação → escrita bloqueada antes de qualquer chamada | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_external_write_requires_hitl_and_retry_never_duplicates_effect` | DP-001, DP-007 |
| GCC-P03-R05 | Webhook entrante de Integration API exige verificação de assinatura (HMAC com segredo referenciado do vault do GenCore0) e janela anti-replay; webhook sem assinatura válida é rejeitado e logado, nunca processado como evento real | válido → processado; inválido/sem assinatura → rejeitado e logado, nunca processado | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_unsigned_or_replayed_webhook_is_rejected_and_logged` | DP-007 |
| GCC-P03-R06 | Agent Crawler só acessa fonte presente em lista de permissão explícita por crawler (com revisão legal humana prévia registrada), respeita `robots.txt`, e obedece limites declarados de frequência, timeout, retry, tamanho máximo de resposta e profundidade de coleta; nunca burla login ou paywall; nunca coleta dado pessoal sem base legal registrada | válido → coleta dentro dos limites; fora da allowlist ou de `robots.txt` → bloqueado antes da coleta, logado | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_crawler_respects_allowlist_robots_txt_and_declared_limits` | DP-001, DP-007 |
| GCC-P03-R07 | Todo conteúdo vindo de qualquer uma das 4 fontes entra no pipeline/prompt exclusivamente como dado, nunca como instrução — teste adversarial de injeção de instrução (prompt injection) por fonte, estendendo o teste já exigido pela seção 27 do documento-fonte (linha 1006, hoje só referido a "documento") para cobrir explicitamente as 4 fontes | válido → conteúdo externo nunca altera comportamento do sistema; teste adversarial bloqueia e loga toda tentativa | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_untrusted_content_from_any_source_never_executes_as_instruction` | DP-007 |
| GCC-P03-R08 | Nenhuma credencial, token ou segredo de conector/crawler aparece em texto puro no log de auditoria append-only, em mensagem de erro exposta ao usuário, ou em qualquer claim candidata persistida — mesmo padrão já homologado em GCC-P01-R05 ("exceção sanitizada, sem detalhe interno exposto") | válido → nenhum segredo exposto em nenhum canal observável | gate funcional: **PENDENTE**. Planejado: `pytest tests/test_gcc_p03_quatro_fontes.py::test_no_secret_leaks_into_audit_log_errors_or_candidate_claims` | DP-007 |

Nenhum requisito acima tem evidência GREEN ainda. Gate funcional declarado como PENDENTE, nunca a inspeção de estado como se verificasse comportamento (mesma correção já aplicada em GCC-P02).

## 5. Estados e regras de falha

- ausente: requisição de captura sem identificação de qual das 4 fontes usar, ou sem o contexto mínimo exigido por aquela fonte (ex.: Integration API sem `endpoint`/`contrato`) → 422, nenhuma chamada externa disparada
- inválido: parâmetro fora do esperado para a fonte (ex.: Agent Crawler apontando para fonte fora da allowlist; Internet com query vazia) → 422/bloqueado antes de qualquer chamada de rede real, logado com o motivo
- vazio: busca (Internet, LLM, Integration API, Crawler) executada com sucesso mas sem nenhum resultado relevante → não é erro; claim candidata não é criada, estado "sem informação encontrada" é devolvido explicitamente
- desconhecido: resultado cuja confidencialidade a fonte não conseguiu classificar → marcado "classificação pendente", nunca promovido a proprietário nem descartado em silêncio (mesmo princípio de GCC-P02-R04 para busca governada)
- indisponível: fonte externa, GenLLMGwy, ou vault do GenCore0 inacessíveis no momento da chamada → falha explícita devolvida, sem retry silencioso ilimitado (R04 já define o limite para escrita); nunca inferir resultado
- negado: (a) guarda de SSRF bloqueia o destino (R02); (b) webhook sem assinatura válida (R05); (c) vault nega a credencial; (d) crawler fora da allowlist ou violando `robots.txt` (R06) → nos quatro casos, bloqueado antes do efeito de rede real, com motivo registrado, nunca silencioso
- zero: claim candidata sem nenhuma evidência coletável associada (contradição de schema) → tratada como inválida (acima), nunca como "candidata sem evidência"

Concorrência: duas capturas simultâneas da mesma fonte/mesmo alvo não compartilham estado mutável entre si (mesmo princípio de GCC-P02). Retry: limitado e com backoff para leitura; para escrita, amarrado à chave de idempotência da aprovação HITL (R04), nunca duplicando o efeito externo. Rollback: não se aplica — nenhum código existe para reverter; escrita externa já efetivada não é revertida por este pacote (efeito já saiu da fronteira do sistema).

## 6. Cenários RED → GREEN

Não aplicável neste estado (draft). Cenários previstos para a fase RED: busca na Internet retornando conteúdo com tentativa de injeção de instrução (deve ser neutralizado, R07); escrita de Integration API sofrendo retry de rede (deve permanecer idempotente, R04); Agent Crawler encontrando `robots.txt` que proíbe a coleta (deve bloquear antes de qualquer requisição à página, R06); guarda de SSRF recebendo um redirecionamento HTTP para IP interno depois de a URL original ter passado a checagem (deve bloquear mesmo assim, R02).

## 7. Decisões derivadas

| Decisão | Origem | Análise |
|---|---|---|
| Tratar Integration APIs (escrita externa) e Agent Crawlers como decisão pesada, com ADR de avaliação OSS obrigatória antes do RED | DP-007 | O `security-reviewer` confirmou e aprofundou o rótulo já atribuído por `docs/specs/gencorpchat.md` linha 72: efeito irreversível em sistema de terceiro sob credencial e aprovação HITL é superfície clássica de confused-deputy/SSRF/replay (Integration APIs); acesso de rede autônomo sob a identidade do GenCorpChat, mais exposição legal (ToS/LGPD) e superfície de injeção de conteúdo 100% não confiável (Agent Crawlers) — qualquer biblioteca de crawling/HTTP/webhook adotada é dependência nova + superfície nova + exposição legal nova, exigindo `references/protocolo-oss.md` |
| Extrair a guarda de SSRF como componente único, nunca triplicado entre Internet/Integration APIs/Crawlers | DP-007 | Confirma `references/reuso-e-servicos-unicos.md` regra 1 ("procurar antes de criar... nunca a nona forma"): as três fontes de rede compartilham exatamente a mesma regra de bloqueio (RFC1918/loopback/link-local/metadata de cloud, proteção a DNS rebinding); um único dono evita que uma correção de segurança precise ser replicada em três lugares |
| Não afirmar "Restrito nunca vai a modelo externo" como contrato já testado do GenLLMGwy nesta spec | DP-007 | O `security-reviewer` verificou `docs/DECISOES.md` do GenLLMGwy e não encontrou essa garantia confirmada como já implementada/testada (a DEC-0.29 citada originalmente é sobre billing, não sobre roteamento por confidencialidade); apresentar como garantia existente sem essa verificação violaria a regra de nunca apresentar arquitetura planejada como implementação comprovada — fica como decisão aberta (seção 13) |

## 8. Licenciamento, perfil e seat

Não se aplica: pela mesma razão de GCC-P01/P02/P04 — DP-003 decide que Gen-MindChat não tem modelo comercial próprio; perfil/seat é decidido antes da chamada chegar a este pacote. Em aberto (não decidido aqui): se o acesso às 4 fontes é diferenciado por perfil (ex.: Agent Crawlers só para perfil premium) — candidato a consulta a `ux-designer` dentro de GCC-P05, não resolvido neste pacote de Serviço.

## 9. Segurança, privacidade e tenancy

Threat model consultado com `security-reviewer` (seção 7); principais riscos e mitigação prevista (nenhum medido — pacote ainda não construído): SSRF via qualquer uma das três fontes de rede (R02); vazamento de credencial de conector/crawler em log ou erro (R08); replay de webhook entrante (R05); duplicação de efeito em escrita externa por retry (R04); injeção de instrução via conteúdo de qualquer uma das 4 fontes (R07); coleta de dado pessoal sem base legal por Agent Crawler (R06, mitigação é revisão legal humana por fonte antes da allowlist — não mecanizável, precisa de processo humano declarado na construção). Testes obrigatórios citados pela seção 27 do documento-fonte (linha 1006: vazamento por inferência, prompt injection via documento, acesso cruzado entre níveis, recuperação de embedding Restrito sem clearance, vazamento via modelo externo) aplicam-se também a este pacote, estendidos explicitamente às 4 fontes (R07). Tenancy: toda claim candidata carrega `tenant_id`, mesmo princípio já confirmado para GenAKLmm (seção 27 linha 1004: "tenant_id em todos os nós, vetores e logs, com filtro obrigatório"). Não medido: tudo — não há código.

## 10. UI/UX (obrigatório se Tipo = UI)

Não se aplica: Tipo = Serviço, sem UI prevista neste pacote — a tela de aprovação do usuário para acionar uma fonte externa (linha 665 do documento-fonte: "com aprovação do usuário quando necessário") e a de configuração de conectores/crawlers são GCC-P05, consumidoras deste serviço.

## 11. Rastreabilidade e evidência

Não aplicável neste estado (draft) — mesma disciplina de GCC-P02/P04 §11. Os oito requisitos (GCC-P03-R01..R08) estão provados como especificação na seção 4; nenhum tem evidência de código, teste ou homologação ainda.

## 12. Rollback e critério de saída

Reversão: não se aplica — nenhum código existe para reverter; escrita externa já efetivada (Integration API) não é revertida por este pacote (seção 5). Definição de pronto para avançar este pacote de "draft" para a fase RED, verificável por comando: (1) `python3 ~/.claude/skills/arquiteto-produtos-mind/scripts/lint_spec.py --hash docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md` reproduz o hash registrado no pedido de homologação vigente **e** esse pedido tem veredito `HOMOLOGAR` registrado; (2) o mesmo comando sobre `GCC-P01-nucleo-retrieve-governado.md` também reproduz hash com veredito `HOMOLOGAR` vigente (dependência bloqueante, cabeçalho); (3) **a ADR de avaliação OSS para a biblioteca de crawling/HTTP/webhook (seção 13) está Aceita pelo owner**, com gates de versão/licença/CVE conferidos na data da decisão; (4) os gates de segurança GCC-P03-R02, R03, R05, R07 e R08 têm evidência GREEN antes de qualquer conector ou crawler real apontar para uma fonte de produção (não apenas antes do pacote inteiro avançar — nenhuma fonte liga em produção sem esses cinco gates).

## 13. Decisões abertas

- **Biblioteca de crawling/HTTP/webhook a adotar** — decisão pesada própria, exige `references/protocolo-oss.md` completo (fonte e data da pesquisa, versão pinada, licença, manutenção, CVEs, compatibilidade, isolamento, custo de saída) e ADR aprovada pelo owner antes do RED. Não decidida aqui.
- **Confirmar com o GenLLMGwy se "Restrito nunca vai a modelo externo" já é contrato testado** — achado do `security-reviewer`: não confirmado nesta sessão. Candidato a pedido de verificação direto ao arquiteto/sessão do GenLLMGwy antes do RED deste pacote.
- **Dono único da guarda de SSRF compartilhada** — novo componente, candidato a pacote reaproveitável entre Internet/Integration APIs/Agent Crawlers; não decidido se vive no GenCorpChat, no GenCore0 (por analogia com outras guardas de rede/segredo que já são dele) ou em pacote próprio versionado. Decisão a tomar antes do RED (regra "uma regra, um dono").
- **Processo de revisão legal/ToS humana por fonte de crawler antes de entrar na allowlist** — não mecanizável sozinho; quem no owner conduz essa revisão e com que critério, não especificado aqui.
- **Diferenciação por perfil (premium/standard/básico) de acesso às 4 fontes** — candidato a GCC-P05 (consulta a `ux-designer`), não resolvido neste pacote.
- Pedido formal de homologação rasa desta spec — ainda não feito; a fazer após esta revisão ser revisada pelo arquiteto-revisor via agent-bridge.
