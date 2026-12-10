# ADR-WORKFLOW-PRD-0001 — Desenvolvimento por PRD no GenCorpChat

- Estado: vigente, adoção documental solicitada por William em 09/12/2026.
- Decisão técnica/adaptação: Arquiteto Revisor; sem aprovação nova de funcionalidade.
- Fonte: [workflow vigente](../WORKFLOW-EXECUCAO-PROJETOS.md), versão2 de 09/12/2026.

## Contexto

O owner determinou desenvolver/homologar por PRD e usar o padrão AGENTS/Spec-Driven do SGO-Argus. A revisão dos PRDs constatou que inventário e links não bastam para suficiência executável. Havia ponteiros de workflow antigos e regras de roteamento/sessão históricas.

## Decisão

Adotar PRD/RF/aceite → SDD/SpecDD existente → tarefa verificável → branch isolado → RED/GREEN/gates → revisão → homologação independente → integração/publicação autorizadas. Ondas/pacotes são recortes ligados ao PRD, não backlog paralelo. Regras completas e exceções de transição ficam na fonte única, descoberta por AGENTS.md/CLAUDE.md.

Preservar requisitos, contratos, comandos, stack, dados e gates locais; não importar npm/Node/React/Postgres18/portas ou mínimo3/5tarefas do SGO. Novos fluxos de código evitam main direta; branches anteriores conservam histórico e vínculo ao recorte. Não criar hooks/CI nem apagar branches por esta adoção.

## Autoridades e aceite

William decide produto; Arquiteto decide escopo/arquitetura; homologador independente emite veredito de candidato. Aprovações anteriores persistem. Mudança normativa exige atualização de ADR/SpecDD afetados. Para verificar esta adoção documental: conferir ponteiros válidos, preservação de instruções específicas, estado Git e origem/versão da fonte. Isso não homologa implementação.

## Consequências e limites

Atualizar matriz de execução/status por RF e registrar testes reais e limites; UX/configuração são parte do requisito. Docker de teste é isolado e limpo no fim sem prune global. Sem overengineering. Campos/contratos ainda não definidos não são preenchidos por suposição. Não autoriza novas ondas, dependências, GitHubActions pagos, commit/push/merge ou provisionamento operacional.

## Emenda — composição Gen*MCE (09/12/2026)

Por solicitação adicional de William, adotar o workflow 2.1 e as Normas comuns Gen*MCE referenciadas no workflow local. O conjunto compartilha invariantes de identidade/segurança, UX, ownership, compatibilidade e evidência, preservando stack, dados e release locais. Mudança contratual requer ratificação dos pares afetados e ADR nos respectivos donos, sem aprovação global para alteração interna compatível.

Aplicação a GenCorpChat: Manter jornadas corporativas e captura/decisão humana dentro dos contratos aprovados. Consultar/admitir conhecimento pelo GenAKLmm e usar portas de identidade/segredo injetadas conforme desenho local. Ledger próprio de interação não duplica memória autoritativa.

Esta emenda estabelece regra de desenvolvimento; não homologa integração, resolve contrato em aberto ou autoriza novas ondas.
