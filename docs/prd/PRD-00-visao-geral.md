# PRD-00 · GenCorpChat: visão geral e mapa de capacidades

Revisão 2026-12-09. Conversão documental conforme instrução de William e modelo SGO-Argus. Em revisão; não concede aprovação de arquitetura, construção, homologação ou operação.

## Problema e objetivo

Distribuir conhecimento corporativo no contexto da tarefa e permitir pesquisa e revisão humana quando faltar conhecimento, preservando a autoridade do GenAKLmm. Gen-MindChat é módulo incorporado, não oferta independente.

## Perfis e cadeia principal

Pessoa consumidora consulta e verifica; curador/revisor corrige somente no escopo autorizado; administrador configura políticas de seu domínio; operador acompanha falhas e recupera. Personas são hipóteses de trabalho, não concessão de permissão. Core0 fornece identidade/tenant/autorização. William decide produto, Arquiteto decide arquitetura e homologador avalia candidato exato.

Consulta citada e contexto JIT → Pesquisa de conhecimento novo e modelos → Revisão humana, classificação e retorno ao AKL → Jornada gráfica e histórico protegido

## Capacidades e estado

| PRD | RF do consolidado | Documento par | Estado |
|---|---|---|---|
| [Consulta citada e contexto JIT](PRD-01-consulta-jit.md) | PRD-01, PRD-02, PRD-03 | [docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md](../../docs/specs/packages/GCC-P02-sintese-pacote-jit-sob-requisicao.md) | Documentado; aceite funcional/integrado não reexecutado |
| [Pesquisa de conhecimento novo e modelos](PRD-02-fontes-novas.md) | PRD-04, PRD-09 | [docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md](../../docs/specs/packages/GCC-P03-quatro-fontes-de-informacao-nova.md) | Documentado; aceite funcional/integrado não reexecutado |
| [Revisão humana, classificação e retorno ao AKL](PRD-03-revisao-persistencia.md) | PRD-05, PRD-06, PRD-08 | [docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md](../../docs/specs/packages/GCC-P04-hitl-e-persistencia-de-volta.md) | Documentado; aceite funcional/integrado não reexecutado |
| [Jornada gráfica e histórico protegido](PRD-04-experiencia-historico.md) | PRD-07, PRD-10 | [docs/specs/packages/GCC-P05-ui-ux-completa.md](../../docs/specs/packages/GCC-P05-ui-ux-completa.md) | Documentado; aceite funcional/integrado não reexecutado |

## Evidência e limites

| Capacidade | Estado sustentado | Limite da evidência |
|---|---|---|
| GCC-P01 | Implementação em branch local; homologações registradas | main documental; não reproduzidos testes nesta consolidação |
| GCC-P02 | green reportado em spec, baseline 3720d07 | Branch local existe; a spec explicitamente retirou alegação de integrada |
| GCC-P03 | Spec presente | Não tratar texto do PRODUCT antigo não especificado como estado vigente |
| GCC-P04 | Homologação rasa no hash 4bc9a26b077f | Não é runtime; DP-009 e contratos externos permanecem gates próprios |
| GCC-P05 | Draft com correção textual de Classificar | Parecer RETER em hash 2f051f30dfb3 não homologa a revisão posterior |
| Produto comercial | Módulo incorporado aos pacotes existentes | DP-003: sem preço ou produto próprio; não lançar oferta separada |

Um parecer citado vale para seu objeto/hash e escopo. Testes reportados nas fontes não foram reproduzidos nesta consolidação. Artefatos locais não demonstram operação em cliente.


## Cobertura, fontes e dependências

[COBERTURA.json](COBERTURA.json) registra hashes, classificação, destinação, IDs originais, unidades integrais do legado e exclusões. [Inventário de módulos](INVENTARIO-MODULOS.md) registra superfície estática; nomes não são prova de comportamento. O grafo não estava disponível entre as ferramentas desta sessão: fallback por leitura/indexação local. [Consolidado](../product/PRD-CONSOLIDADO-2026-12-09.md) permanece origem histórica dos RF.

Todas as fontes próprias indexadas têm destino de capacidade ou contexto transversal em PRD-00. A indexação de títulos/IDs não equivale a auditoria semântica integral de cada linha de implementação. Nenhuma capacidade é homologada por hash ou contagem. Fontes históricas, evidências e decisões propostas conservam limites próprios; conflitos não viram requisitos aprovados.

## Requisitos transversais e métricas

Aplicar [PU-01–15](../../../GenMCE/design-system/CRITERIOS-PRD-UX-OPERACAO.md): Mesa Única/Mesa de Luz, temas claro/escuro/sistema, tenant visível, idiomas entregues declarados, locale/fuso/moeda independentes, acessibilidade e recuperação. Biblioteca sem UI depende de superfície autorizada; ausência de superfície é pendência e não N/A. Medir sucesso/tempo/erros de cada jornada com baseline e tarefa real, sem meta inventada. Instantes UTC com apresentação IANA; moeda decimal somente nas capacidades financeiras.

Flywheel é visão de aprendizado com experiência e conhecimento: AKL conserva autoridade da memória, produtores conservam seus estados e Cores seus estados de aprendizado. Captura, admissão, feedback e Onda 5 não são sinônimos de aprendizado implementado.


## Conflitos, diferenças temporais e fechamento entre produtos

- AGENTS/PRODUCT registram origem documental, mas specs P01/P02 e evidências de branch avançaram; não usar a frase antiga “sem runtime” como diagnóstico atual universal. P03/P04/P05 têm specs, mesmo onde PRODUCT antigo diz “não especificado”.
- GCC-P04 decide ledger próprio do projeto + outbox local/transacional. Desfecho humano (`validada/corrigida/rejeitada/classificada`) e entrega (`aprovada-pendente/negada-pela-autorização/persistida`) são campos independentes. Schema/retenção/idempotência e binding público AKL mantêm as pendências da spec.
- Event Fabric é proibido como dependência direta aqui e obrigatório na composição canônica; reconciliação arquitetural permanece explícita. Contrato GenCorpChat consumidor de Memo do GenDecisions está pendente; não inverter dependência nem ativar integração por redação.
