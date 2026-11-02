# ADR-053 - Todo provider openai-style passa pelo mesmo handler governado — nunca um segundo caminho

Status: aceito

Data: 2026-08-17

Módulo: Core · LLM Intelligent Routing (`llm-proxy`)
Decorre de: bug real em produção — `openrouter_chat` era um passthrough cru
separado, sem cache/orçamento/audit/custo/correlação ELO, causando 404
genuíno em `LLMGatewayCostClient.collect()` (não "incompleto" — inexistente)
e falhas do OpenRouter que desapareciam sem deixar rastro nenhum.
Relaciona-se com: ADR-052 (normalização de resposta), ADR-011 (ELO native
runtime).

## Contexto — achado real, não hipotético

Auditei as 10 rotas dedicadas de chat-completions do proxy
(`openai_chat`, `grok_chat`, `perplexity_chat`, `qwen_chat`, `deepseek_chat`,
`groq_chat`, `cerebras_chat`, `ollama_chat`, `custom_chat` genérico, e
`openrouter_chat`). Nove delas chamam `_handle_openai_style(...)` — o único
lugar que decide cache semântico, checagem de orçamento, guardrails de
PII/injection, retry+fallback cross-provider, cálculo de custo real,
gravação no audit log e correlação com o invocation_id do ELO.

`openrouter_chat` era a única exceção: resolvia a credencial, repassava o
corpo cru pro OpenRouter, devolvia a resposta crua. Nenhuma das
responsabilidades acima acontecia. Consequência observada ao vivo: o ELO1
promoveu OpenRouter a modelo primário do papel de Delegação (SPECIFY/PLAN) e
toda chamada bem-sucedida ficava sem nenhum registro de custo —
`cost_receipt()` retornava `not_found` (zero linhas no audit_log, não uma
linha incompleta), e o gate fail-closed do ELO bloqueava a fase
corretamente, mas pela razão errada aparente ("gateway não tem o recibo")
quando a causa real era "o gateway nunca soube que essa chamada aconteceu".
Uma falha do OpenRouter nessa rota também não deixava rastro algum além da
linha de log — nem um StepReceipt do lado do ELO.

## Decisão

1. **Um único handler governa todo provider openai-style.** `_handle_openai_style`
   é a única função que decide cache, orçamento, guardrails, retry/fallback,
   custo e audit log — nenhuma rota de chat-completions dedicada pode
   reimplementar ou pular qualquer parte disso.
2. **A única variação legítima entre providers é DADO, nunca um segundo
   caminho de código.** Criada `_PROVIDER_EXTRA_HEADERS` — uma tabela
   pequena e centralizada pra necessidades reais e específicas (ex.:
   `HTTP-Referer`/`X-Title` que o OpenRouter usa pra atribuição em seu
   próprio analytics). Consultada dentro do único handler, nunca fora dele.
3. **`openrouter_chat` foi reescrito** pra chamar `_handle_openai_style`
   como as outras nove rotas — a implementação bespoke anterior foi
   deletada, não mantida como fallback.
4. **Toda rota futura de novo provider openai-style DEVE seguir o mesmo
   padrão de uma linha** (`return await _handle_openai_style(request, "<provider>", <url>, <key>)`)
   — uma rota que não segue esse padrão é, por definição, um bug de
   arquitetura a ser corrigido antes de ir a produção, não uma variação
   aceitável.

## Consequências

- Cache, orçamento, guardrails, custo real e correlação com o ELO agora
  funcionam identicamente pra OpenRouter e pra qualquer outro provider —
  verificado ao vivo: chamada real ao OpenRouter agora aparece com custo
  correto em `/api/elo/cost-receipts/{id}` (`"healthy"`, custo calculado do
  preço real registrado).
- Uma falha do OpenRouter agora fica gravada no audit log como qualquer
  outra falha de provider — resolve o gap de observabilidade como efeito
  direto da unificação, não como fix isolado.
- Streaming (`stream: true`) do OpenRouter agora também passa pelo caminho
  único de streaming (`_stream_or_fallback`) — antes era ignorado
  silenciosamente pela rota bespoke (latente, não estava sendo exercitado
  pelo ELO hoje, mas era um bug esperando acontecer).
- Nenhum risco novo introduzido nos outros 9 providers — nenhum deles foi
  tocado; a mudança é estritamente a remoção de uma exceção.

## Alternativas rejeitadas

- **Adicionar cache/audit/custo manualmente dentro de `openrouter_chat`,
  mantendo a rota separada**: rejeitada — duplicaria a mesma lógica que já
  existe em `_handle_openai_style`, criando dois lugares pra manter em
  sincronia (e checar novamente quando o classe de bug reaparecesse por
  causa de drift entre os dois). Esta é exatamente a classe de decisão que
  este ADR existe pra prevenir.
- **Corrigir só o cost-receipt (adicionar um audit_insert pontual na rota
  bespoke)**: rejeitada — trataria o sintoma (custo não registrado) sem
  tratar a causa (existência de um segundo caminho de código), deixando o
  mesmo padrão de bug disponível pra se repetir em qualquer feature futura
  que passe pela rota bespoke (guardrails, retry/fallback, etc. continuariam
  ausentes ali).

## Decisões pendentes

Nenhuma — a mudança é imediata e completa. Uma auditoria periódica (ex.:
antes de cada release) deveria confirmar que toda nova rota de provider
segue o padrão de uma linha deste ADR; não há automação disso ainda.
