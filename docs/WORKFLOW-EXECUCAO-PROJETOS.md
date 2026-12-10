<!-- GEN-WORKFLOW-PRD-V2 POINTER -->
# Processo Gen* vigente — desenvolvimento por PRD

Fonte normativa atual: [GenMCE Workflow v2](<../../GenMCE/docs/WORKFLOW-EXECUCAO-PROJETOS.md>), adotada em 09/12/2026. Ler também AGENTS.md e PRD-00 locais. Reutilizar SDD/SpecDD e gates existentes, sem duplicar a norma. A ADR-WORKFLOW-PRD-0001 registra esta adoção; esta mudança não configura runtime/CI nem publica código.

O detalhamento de produto está em [PRD-00](prd/PRD-00-visao-geral.md).

## Aplicação específica — GenCorpChat

Manter jornadas corporativas e captura/decisão humana dentro dos contratos aprovados. Consultar/admitir conhecimento pelo GenAKLmm e usar portas de identidade/segredo injetadas conforme desenho local. Ledger próprio de interação não duplica memória autoritativa.

- Entrada: [PRDs locais](prd/PRD-00-visao-geral.md), SDD e ADRs do recorte; preservar seus caminhos e gates.
- Comum obrigatório: [Normas Gen*MCE](../../GenMCE/docs/NORMAS-COMUNS-GEN-MCE.md); identificar o impacto externo antes de alterar interface/autoridade/estado público.
- Mudança local compatível segue fluxo local; mudança bilateral informa produtor, consumidores, versão, migração, evidência e ratificação. Não escrever no repo do par sem autorização.
- Autonomia de build/release não dispensa teste da combinação real antes de declarar integração. Não impor todas as dependências do conjunto à execução local.
