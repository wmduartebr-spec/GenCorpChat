<!-- GEN-WORKFLOW-PRD-V2 BEGIN -->
## Processo vigente Gen* — PRD/SDD (09/12/2026)

Antes de código, ler [../GenMCE/docs/WORKFLOW-EXECUCAO-PROJETOS.md](<../GenMCE/docs/WORKFLOW-EXECUCAO-PROJETOS.md>) e o [índice local de PRDs](docs/prd/PRD-00-visao-geral.md). Esta adoção adapta o SGO-Argus e atualiza somente o processo de desenvolvimento; contratos, restrições de domínio e gates locais continuam válidos.

- PRD/RF/aceite + SDD/SpecDD aprovado para o recorte + tarefa verificável antes de implementar. Pacote/onda deve estar vinculado ao PRD; não renumerar specs existentes.
- Branch/worktree por PRD/recorte para código novo, commits pequenos; preservar dirty/alheio. Transição de branches existentes sem reset/renomeação compulsória. Publicação/merge/limpeza Git não são autorizados por este arquivo.
- RED→GREEN comportamental, gates locais proporcionais, evidência exata e homologação independente. Docs/FAKE/testes não provam integração/operação. UX/configuração e recuperação fazem parte do aceite.
- Produto = William; escopo/arquitetura = Arquiteto Revisor; homologação = homologador independente designado. Roteamento usa designação vigente, não IDs/canais históricos abaixo. Aprovação já dada não se repete entre sessões.
- Nunca overengineering; sem número mínimo artificial de tarefas, novos serviços ou defaults inventados. Infra de teste em Docker isolado; remover somente recursos criados pelo teste ao final e preservar evidências.

Em divergência de **processo** com textos antigos abaixo/snapshots, aplicar a versão2; não usar essa precedência para ignorar segurança, fronteiras ou aceite de domínio. A regra de branch passa a ser explícita por esta solicitação do owner, sem instalar hooks. Atualizar a ADR local de adoção quando a norma mudar.
### Integração ao conjunto Gen*MCE

Aplicar também as [normas comuns](../GenMCE/docs/NORMAS-COMUNS-GEN-MCE.md) e a adaptação no [workflow local](docs/WORKFLOW-EXECUCAO-PROJETOS.md). Padrões comuns são obrigatórios; decisões internas não criam novos contratos públicos. Mudanças externas exigem ratificação apenas dos pares afetados e ADR nos projetos envolvidos.

Manter jornadas corporativas e captura/decisão humana dentro dos contratos aprovados. Consultar/admitir conhecimento pelo GenAKLmm e usar portas de identidade/segredo injetadas conforme desenho local. Ledger próprio de interação não duplica memória autoritativa.

<!-- GEN-WORKFLOW-PRD-V2 END -->

# GenCorpChat

## Escopo atual

Este repositório começa como documentação. Não adicionar código, dependências, serviços ou integrações sem uma entrega autorizada e um plano correspondente.

O GenCorpChat é independente do MCE. As únicas dependências diretas permitidas no escopo atual são:

- **GenCore**: contratos de núcleo, identidade, tenancy, autorização e efeitos governados, conforme os contratos que forem aprovados;
- **GenLLMGwy**: acesso governado a modelos e roteamento de inferência;
- **GenAKLmm**: memória corporativa, recuperação contextual e proveniência.

Não introduzir dependência direta do MCE, de seus módulos, do Event Fabric, RabbitMQ, Redis ou de outro componente legado. As fontes MCE abaixo são somente referência documental e não devem ser importadas, executadas ou tratadas como runtime.

## Fontes canônicas

- `docs/sources/mce/` contém cópias integrais das fontes usadas para iniciar o projeto.
- Essas cópias registram a origem das decisões, mas não tornam o MCE uma dependência do GenCorpChat.
- Não editar manualmente os arquivos dentro de `docs/sources/mce/` para “melhorar” texto, links ou nomenclatura.
- Uma nova captura deve registrar a data, o SHA do MCE, o estado Git relevante e novos hashes no manifesto.
- Conteúdo derivado deve apontar para a fonte; não apresentar arquitetura planejada como implementação comprovada.

## Comandos canônicos

Este commit não possui runtime nem pacote:

- Instalação: não aplicável.
- Desenvolvimento: não aplicável.
- Lint, tipos, testes e build: não aplicáveis; a verificação documental está em `docs/quality.md`.
- Verificação da fundação: `git diff --check` e comparação das fontes com o manifesto.

## Acordos de trabalho

- Ler `PRODUCT.md`, as instruções do MCE e a proveniência antes de alterar escopo.
- Preservar mudanças existentes no MCE; nunca usar o novo repositório para sobrescrever o MCE.
- Separar claramente fonte, interpretação, plano, implementação, teste, deploy e homologação.
- Não versionar credenciais, `.env`, bancos, logs, snapshots ou artefatos locais.
- Antes de afirmar que algo está pronto, verificar o arquivo e o comando que sustentam a afirmação.

<!-- GEN-INVESTIGAR-ANTES-DE-ESCALAR BEGIN -->
## Antes de consultar o Arquiteto

Por determinação de William (09/12/2026), **estude a documentação do projeto e resolva autonomamente dúvidas já respondidas nas fontes antes de perguntar ao Arquiteto**.

- Faça busca dirigida no AGENTS/workflow, STATUS, PRD/SDD do recorte, ADRs e contratos canônicos; confira código/testes quando a pergunta for sobre comportamento implementado. Leia a seção relevante inteira, não conclua só por grep, resumo ou snapshot antigo.
- Verifique checkout/branch, versão, estado da fonte e decisões já aceitas. Ausência na worktree não prova ausência no projeto; confirme a fonte canônica sem copiar mudanças alheias. Diferencie decisão vigente, proposta e evidência histórica.
- Aplique a resposta existente e registre a referência na tarefa. Resolva escolhas rotineiras dentro do escopo autorizado; não peça reaprovação nem terceirize ao Arquiteto pesquisa que a própria sessão pode executar.
- Para fatos/contratos de outro produto, consulte a fonte pública e a sessão responsável diretamente quando autorizado. Não presuma API, claim, owner ou semântica ausentes.
- Escale somente decisão arquitetural nova, conflito real de fontes vigentes, mudança de fronteira/contrato ou lacuna que impeça continuar com segurança. Informe pergunta objetiva, fontes e revisões examinadas, achado concreto, impacto e recomendação mínima. Diga explicitamente o que não conseguiu verificar.
- Investigação deve ser proporcional: não ler o repositório inteiro nem pesquisar indefinidamente. Se a fonte necessária estiver inacessível ou houver contradição não resolvida, reporte o impedimento; não invente resposta. Continue trabalho independente já autorizado.

Esta autonomia não substitui aprovações expressamente exigidas, ratificação bilateral ou homologação independente; não amplia escopo nem autoriza ignorar gates. Não criar relatórios extras quando a tarefa/ADR existente já registra as fontes e a decisão.
<!-- GEN-INVESTIGAR-ANTES-DE-ESCALAR END -->


<!-- GEN-GITHUB-SYNC BEGIN -->
## Sincronização com GitHub

O repositório GitHub correspondente é a cópia remota do histórico versionado local. Após commits do recorte autorizado, enviar a branch correspondente e conferir o SHA remoto. Trabalho em andamento permanece em sua branch; publicar uma branch não homologa nem libera produção. Main recebe somente a consolidação conforme os gates do projeto. Não sobrescrever histórico com force push nem apagar branches remotamente para obter um espelho. Não versionar segredos, .env real, configuração local MCP, bancos, ambientes ou backups. Antes de sincronizar, conferir diff e não misturar trabalho concorrente sem autorização. O arquivo local AGENTS.md e o remoto devem manter as mesmas regras; arquivos ainda não commitados não estão sincronizados.
<!-- GEN-GITHUB-SYNC END -->
