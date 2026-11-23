# DP-007 — GCC-P03 é decisão pesada: gates de segurança obrigatórios antes do RED

**Data:** 2026-11-22
**Decidida por:** arquiteto (derivada; síntese de consulta a especialista, sem escolha de valor do owner)
**Escopo:** GenCorpChat; pacote GCC-P03

## Decisão

Confirmar e detalhar, com base em consulta a `security-reviewer` (2026-11-22, read-only), o rótulo "decisão pesada" que `docs/specs/gencorpchat.md` linha 72 já atribuía a GCC-P03 (Integration APIs com escrita externa; Agent Crawlers). A spec `GCC-P03-quatro-fontes-de-informacao-nova.md` incorpora os gates concretos que o especialista apontou como faltantes no documento-fonte original (guarda de SSRF compartilhada, idempotência de escrita amarrada à aprovação HITL, autenticação de webhook entrante, teste de não-bypass do GenLLMGwy, custódia de credencial, teste de injeção adversarial estendido às 4 fontes) como requisitos formais (GCC-P03-R02 a R08), não apenas como nota de risco.

## Achados do security-reviewer incorporados

1. A regra do documento-fonte "Restrito nunca vai a modelo externo" (seção 17) **não foi confirmada** como contrato já testado dentro de `docs/DECISOES.md` do GenLLMGwy — é premissa herdada do documento V3, não garantia verificada. GCC-P03 não afirma isso como fato já resolvido por outro módulo (decisão aberta no próprio pacote).
2. A guarda de bloqueio de SSRF (RFC1918, loopback, link-local, metadata de cloud, com proteção a DNS rebinding) é a MESMA regra para as três fontes que fazem fetch de rede (Internet, Integration APIs, Agent Crawlers) — "uma regra, um dono" exige um componente único, não triplicado.
3. Integration APIs com escrita externa e Agent Crawlers justificam objetivamente o protocolo de avaliação de ferramenta OSS (`references/protocolo-oss.md`) para qualquer biblioteca de crawling/HTTP/webhook adotada, por efeito irreversível em sistema de terceiro sob credencial e aprovação HITL (confused-deputy/SSRF/replay) e por acesso de rede autônomo com exposição legal (ToS/LGPD) e superfície de injeção de conteúdo não confiável, respectivamente.

## Opções consideradas

- **Incorporar os gates do especialista como requisitos formais da spec (escolhida):** torna os achados verificáveis (gate funcional + comando de verificação planejado), não apenas uma nota de risco que se perde.
- **Manter só o rótulo "decisão pesada" sem detalhar gates:** descartada — deixaria a fase RED sem critério objetivo de quando os requisitos de segurança estão satisfeitos, o que o próprio kernel do owner já identifica como falha recorrente ("sem isso o revisor adversarial nunca termina").

## Derivadas autorizadas

- GCC-P03 não avança para RED sem ADR de avaliação OSS para a biblioteca de crawling/HTTP/webhook e sem evidência GREEN dos gates de segurança GCC-P03-R02, R03, R05, R07 e R08 (seção 12 da spec).
- A guarda de SSRF compartilhada fica registrada como componente sem dono ainda, decisão aberta (seção 13 da spec), não resolvida por esta DP.

## O que continua em aberto

- Confirmar com o GenLLMGwy se "Restrito nunca vai a modelo externo" já é contrato testado (achado 1).
- Decidir o dono único da guarda de SSRF compartilhada (achado 2).
- Escolher a biblioteca de crawling/HTTP/webhook (ADR própria, protocolo OSS completo).
