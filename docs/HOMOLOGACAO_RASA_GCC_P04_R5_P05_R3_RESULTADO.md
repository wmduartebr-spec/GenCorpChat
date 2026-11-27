# Homologação rasa — P04 rodada 5 / P05 rodada 3

SHA avaliado: 6dd8122cde68c85fbafa577fca7618f775677fbd. Hashes de conteúdo (não SHAs Git): P04 4bc9a26b077f; P05 2f051f30dfb3, ambos reproduzidos. Worktree isolada: /tmp/gcc-r5-review.

## I — Investigação

Specs P03/P04/P05 lidas; pedidos v5/v3 lidos. Capturas topo/rodapé abertas e inspecionadas diretamente como imagens: uma tela Main dividida em duas capturas. Não dependi da descrição textual para avaliar o visual.

P04: as correções nas linhas 34, 43 e 109 removem os três achados anteriores. Estado de entrega distinguido do desfecho; enum negada-pela-autorização consistente; grep explicitamente limitado a inspeção do módulo e não prova deployment. A linha 'sim' é intenção de desenho, sem evidência de topologia real. Aceite DP-009 continua gate antes de RED.

P05: RETER. A captura tela-principal-rodape.jpg mostra somente Validar/Corrigir/Rejeitar. GCC-P04-R03 (linha 60) exige Classificar como quarta ação distinta; não há caminho alternativo mostrado nem exceção aprovada ao requisito. Não exige necessariamente um quarto botão na mesma barra: pode ser ação contextual acessível, mas deve ser desenhada, rastreável e coerente com autorização/justificativa. Aprovação estética não constitui dispensa tácita do requisito.

P05 linha 118 ainda mantém DP-006 como aberto ('Revisitar assim que o owner revisar'), apesar do cabeçalho/linha 105 satisfeitos. O diff altera apenas o cabeçalho: a alegação do pedido de correção também em §13 não se confirmou. Achado documental residual, sem indício de adulteração de parecer.

Visual observado: hierarquia clara, separação central/lateral, evidências e trilha identificadas, rótulos textuais além de cor para recomendação/risco. Limites: só uma tela/estado; as capturas não demonstram nove telas × seis estados, jornada por perfil, modais, teclado, leitor de tela, contraste medido ou tipografia/tokens exatos. Isso não prova que interações estejam ausentes no artefato original, apenas não permite homologá-las. Não exigir implementação GREEN para spec draft; registrar cobertura visual parcial e complementar os fluxos de interação relevantes. A ausência visível de Classificar é divergência concreta a resolver nesta rodada, não postergar silenciosamente.

## T — Verificações

lint_spec.py OK nas duas specs; --hash reproduziu valores exatos. git show --check limpo. Diff real contra pai reproduz os três resíduos anteriores de P04 e confirma correções. Contraprova documental: rejeitada não tem entrega (R07), agora a matriz distingue o campo; no visual, revisão que exige mudança de confidencialidade não encontra ação Classificar apresentada. Não há código de pacote a testar; não foram alegados testes de runtime.

## D — Diff e integridade

Commit documental com duas imagens. Parecer anterior incorporado ao Git tem bytes iguais ao arquivo de parecer do checkout canônico nesta revisão; sem achado crítico de integridade. P03 sem alteração neste delta; seu veredito anterior permanece restrito ao hash revisado.

## R — Resultado

P04 HOMOLOGAR rasa no hash 4bc9a26b077f, preservados DP-009 e gates externos. P05 RETER no hash 2f051f30dfb3 por lacuna Classificar e bookkeeping DP-006 residual. Bloqueio de ferramenta de imagem resolvido nesta rodada. Não homologa código, runtime, WCAG, conformidade Mesa de Luz completa, integração, deployment ou release. Revisar mockup/fluxo ou obter decisão explícita de mudança do requisito; atualizar §13 e reenviar conteúdo novo para revisão limitada ao delta.
