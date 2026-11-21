# DP-002 — Escopo da SpecDD do GenCorpChat: visão completa com fatia v1 marcada

**Data:** 2026-11-19
**Decidida por:** owner
**Escopo:** GenCorpChat (Gen-MindChat)

## Decisão

A especificação do GenCorpChat cobre o produto inteiro descrito no documento V3 para este componente (conversação governada, KMS JIT, 4 fontes de informação nova, HITL, persistência de volta), mas cada capacidade é marcada com a fase em que se torna exigível e qual fatia já está construída e homologada hoje (núcleo de recuperação governada + resposta com citações, branch local `feature/gencorpchat-v0.1.0`, SHA `e1b1f62d3b1d36d854e1ea247c04f1e36f88f125`). A construção segue fatiada; a spec não.

## Opções consideradas

- **Só a fatia já construível:** mais rápido de redigir agora, mas obrigaria reabrir a spec a cada fase nova em vez de ter um norte único.
- **Só O QUE e fronteiras, sem fases:** evita comprometer-se com uma ordem, mas não dá ao executor nenhuma sequência de construção.
- **Visão completa + fatia v1 marcada (escolhida):** um documento, todas as capacidades, cada uma com seu estado real (construída/homologada, especificada e não construída, ou ainda não especificada).

## Análise que informou

O próprio documento V3 já propõe um roadmap de 8 fases para o ecossistema inteiro (seção 30), com "GenCorpChat v1" completo (KMS, JIT, 4 fontes, persistência de volta) posicionado na Fase 4, depois de GenAKLmm Core, Governança e Estruturado/Voz existirem. Medição em 2026-11-19: o que existe hoje do GenCorpChat é só o núcleo de recuperação governada (10 testes passando, reproduzidos nesta sessão; homologado em `docs/HOMOLOGACAO_GENCORPCHAT_RESULTADO.md`), nunca publicado em remoto. As demais capacidades (JIT, 4 fontes, HITL, persist-back) ainda não têm uma linha de código.

## Derivadas autorizadas

- O arquiteto decompõe a visão em pacotes SpecDD numerados (`GCC-P01`, `GCC-P02`, ...), cada um citando esta DP como origem e seu próprio estado real.
- Pacotes cuja capacidade ainda não foi medida ou que exigem especialista (UI/UX, segurança, avaliação de ferramenta OSS) entram como item de roteiro na spec-mãe, não como SpecDD completa, até que a consulta correspondente aconteça.

## O que continua em aberto

- Ordem exata de construção das fases 2+ do GenCorpChat (JIT antes das 4 fontes, ou o inverso) ainda não foi decidida; fica registrada como decisão aberta na SpecDD mãe.
- Dependência de maturidade do GenAKLmm (pipeline Ingest→Govern completo) para as fases de persist-back: o estado real do GenAKLmm precisa ser medido no próprio repositório dele antes de comprometer uma data.
