# Pedido de homologação (rodada 3) — spec GCC-P05-ui-ux-completa

**Tipo:** rasa (spec)
**Pedido por:** arquiteto (sessão `wduarte · sessão fcf8d672`)
**Homologador:** Codex, sessão "Arquiteto Revisor do Gen* MCE" (`01a1fd98-99aa-7d41-806e-4f743a7bf0df`)
**Alvo:** `docs/specs/packages/GCC-P05-ui-ux-completa.md`
**Data:** 2026-11-24
**Hash do conteúdo:** `2f051f30dfb3` (saída de `lint_spec.py --hash`, reproduzida nesta sessão, já incluindo a correção da referência a DP-006 descrita no item 3 abaixo).

## O que mudou

Rodada 2 (hash `bb523cffcfdd`) → **PENDENTE visual**: a ferramenta de navegação do homologador não conseguiu abrir o Artifact (host de browser indisponível do lado dele, não é bloqueio de privacidade). Corrigido nesta revisão:

1. Capturas de tela reais do mockup, tiradas nesta sessão (worktree não precisa de browser): `docs/specs/packages/assets/GCC-P05-mockup-2026-11-24/tela-principal-topo.jpg` e `.../tela-principal-rodape.jpg` (a mesma tela única, "Main", dividida em topo/rodapé — o canvas só tem um artboard, não dois como o DP-006 sugeria).
2. Descrição textual completa do que as capturas mostram (abaixo), para o caso de a ferramenta de leitura de imagem também não estar disponível.
3. §13 e cabeçalho corrigidos: a referência a DP-006 como bloqueio aberto estava desatualizada (contradizia a linha 105, que já tem a aprovação do owner) — DP-006 está satisfeita, só a inspeção visual do homologador ficou pendente, por limitação de ferramenta dele, não da spec.

## Descrição do conteúdo visual (tela única "Main")

Topo: cabeçalho "GenCorpChat — Tarefa: Preparar proposta de renovação, cliente Acme", com dois selos à direita: "Modo: HITL Obrigatório" e "Clearance: Confidencial" (eixo de confidencialidade da Mesa de Luz, tratamento monocromático, não cor saturada). Abaixo, cartão "Objeto de decisão — validado pelo usuário": pergunta ("Propor renovação do contrato Acme com suporte 24h?"), prazo, responsável, critério de sucesso. Uma bolha de chat com a pergunta do usuário ("Devemos propor a renovação com suporte 24h ou sem?").

Cartão central "Decision Memo — GenDecisions": confiança `0.74` no canto superior direito (eixo de incerteza); recomendação em negrito; tabela comparando duas alternativas (valor esperado, custo, risco, reversibilidade, selo "eliminada"/"recomendada"); seções Evidências (com referência a `chunk_8812`/`chunk_6031`, rastreável), Contradições, Dados bloqueados ("Margem individual do cliente — Restrito, regra REG-012" — confidencialidade aplicada a um dado específico), Incertezas; cenários Monte Carlo (pessimista/base/otimista); Próximos passos; rodapé com "prova simbólica" (hash truncado) e link "Ver trilha de auditoria completa".

Abaixo do memo: texto "Decisão de alto risco — exige validação humana antes de registrar e aprender (Passo 9)." com três botões: **Validar**, **Corrigir**, **Rejeitar**. **Achado meu, não corrigido (fora do escopo de quem só lê o mockup aprovado): não há um quarto botão "Classificar"**, embora GCC-P04-R03 exija as quatro ações (Validar/Corrigir/Rejeitar/Classificar). Registro isso para o homologador avaliar — não editei o mockup já aprovado pelo owner, só sinalizo a divergência entre o visual e a spec de GCC-P04.

Campo de entrada "Pergunte, descreva uma tarefa ou peça um Decision Memo…" com botão "Enviar".

Barra lateral direita: "Pacote JIT" ("Entregue automaticamente ao abrir esta tarefa — subgrafo visível ao seu papel e propósito"), com subseções Precedentes, Contrato vigente, Decisão passada, Risco (cada uma linkando documento real) — isto é a superfície de GCC-P02. Abaixo, "Fontes novas nesta sessão": "Preço de concorrente (web)" com selo "aguarda HITL", e "Síntese via GenLLMGwy" com selo "autorizada" — isto é a superfície de GCC-P03.

## Escopo

Avaliação visual do conteúdo acima contra os critérios já descritos na spec (seção 10: jornada por perfil, estados de tela, eixos Mesa de Luz, acessibilidade).

## Evidências entregues

Capturas de tela reais, caminho absoluto acima, tiradas nesta sessão via navegador real no Artifact aprovado.

## Veredito esperado

HOMOLOGAR, RETER ou PENDENTE. Responder via agent-bridge à sessão `fcf8d672-dcbb-4aae-a5ae-00ff26a12759`.
