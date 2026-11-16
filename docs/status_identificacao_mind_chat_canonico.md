# Status: identificação do Mind Chat canônico (Task 7 do release 0.1.0 do GenAKLmm)

**Registrado em:** 2026-11-16, pela sessão GenAKLmm, por não haver sessão
GenCorpChat ativa pra receber isto diretamente. Não é uma decisão de
arquitetura própria deste repositório — é um repasse de status, com
verificação direta do estado real do git antes de escrever.

## Contexto

O plano de release do ecossistema GenAKLmm
(`docs/superpowers/plans/2026-11-02-genaklmm-release-0-1-0.md`, Task 7,
"Identify and integrate the canonical Mind Chat") trata este repositório
(`/Users/wduarte/Projetos DEV/GenCorpChat`) como o candidato identificado
pro host canônico do Mind Chat corporativo, citando o SHA `e1b1f62` com
"local WSGI `/api/mind-chat` e `/app/chat` implementados e compostos contra
o endpoint do GenAKLmm numa checagem E2E sintética" (Task 4).

## O que confirmei, verificando o git direto (não só a citação do plano)

- **`main`** está exatamente como `AGENTS.md` descreve: 3 commits, só
  documentação (`05af037`/`98a25d5`/`1539eab`), sem código.
- **A implementação real existe**, mas não está em `main` — vive na branch
  local `feature/gencorpchat-v0.1.0`, na ponta `e1b1f62` (3 commits à frente
  de `main`: `be80e3a` "feat: add governed GenCorpChat WSGI host",
  `b5e90e8` "feat: add local GenCorpChat chat surface", `e1b1f62` "fix:
  normalize transport headers for GenCore resolver"). Arquivos reais:
  `gencorpchat/http.py`, `gencorpchat/frontend.py`,
  `tests/test_runtime_contract.py`, `tests/test_web_surface.py`.
- **Essa branch nunca foi enviada a nenhum remoto** — `git remote -v` não
  lista nenhum; é trabalho só local. Risco explícito: ponto único de falha
  (disco, não há cópia em lugar nenhum).

A citação do plano do GenAKLmm estava correta — não é informação inventada,
só não estava óbvia a partir de `main`/`HEAD`.

## O que o Task 7 do GenAKLmm ainda lista como pendente

- [ ] Identificar formalmente dono, repositório, branch, runtime, callback de
  auth e caminho de deploy do Mind Chat canônico, **registrando antes de
  qualquer mudança de código** — hoje é uso de fato da branch
  `feature/gencorpchat-v0.1.0`, não uma decisão formal registrada aqui.
- [ ] Contrato de requisição de chat só com contexto autenticado; rejeitar
  campos de tenant/escopo vindos do payload do usuário.
- [ ] Renderizar citações e estados degradado/indisponível de forma
  distinta; nunca transformar recusa do broker em resposta vazia que parece
  completa.
- [ ] Testes de tenant A/B, item confidencial, revogação de ACL, revogação
  de linhagem, política vencida, broker indisponível, LLM indisponível e
  orçamento esgotado.
- [ ] Garantir que o chat não tem banco de vetor, grafo, cache de memória ou
  policy store próprios que contornem GenAKLmm/GenCore.
- Homologação independente do host/superfície, prova de OIDC, deploy real e
  E2E contra GenCore/GenLLMGwy **ao vivo** (Task 4) — tudo isso continua
  sem evidência além da composição sintética já registrada.

## Referências

- GenAKLmm: `docs/superpowers/plans/2026-11-02-genaklmm-release-0-1-0.md`
  (Task 4 e Task 7), `docs/MIND_CHAT_CANONICAL_REPO_DECISAO.md`,
  `docs/ACCEPTANCE_MATRIX.md` (linha "Release 0.1.0 / composição local").
