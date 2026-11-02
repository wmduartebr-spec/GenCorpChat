# GenCorpChat — contrato executável do host 0.1.0

**Status:** SpecDD aprovada para implementação neste pacote.

## Objetivo

Entregar um host HTTP mínimo para o GenCorpChat que exponha a superfície de
chat sem criar uma segunda autoridade de identidade, política, memória ou
inferência. O host recebe uma composição já construída e apenas traduz a
requisição HTTP para o contrato do endpoint do GenAKLmm.

## Fronteiras obrigatórias

- **GenCore** resolve a autenticação e o contexto autorizado por meio do
  `authentication_resolver` injetado; o corpo JSON nunca é fonte de tenant,
  escopo ou identidade autoritativa.
- **GenAKLmm** fornece o endpoint governado de Mind Chat, que aplica busca,
  proveniência, confidencialidade e recibos.
- **GenLLMGwy** permanece atrás do endpoint do GenAKLmm; o host não chama
  provider/modelo nem implementa fallback local.
- **GenCorpChat** só transporta JSON, método, caminho, request ID e contexto
  de transporte até a composição injetada.
- **MCE, Event Fabric, RabbitMQ e Redis** não são dependências do host.

## Contrato HTTP

`POST /api/mind-chat` com `Content-Type: application/json` e corpo objeto.
`X-Request-ID` é obrigatório e limitado a identificadores ASCII de até 128
caracteres. O corpo tem limite de 1 MiB antes de ser decodificado como JSON.

Respostas permitidas: `200`, `403`, `422` e `503`, sempre com objeto JSON.
Falha de método, caminho, JSON, content type, tamanho ou request ID retorna
`422` com `{"error":"MIND_CHAT_REQUEST_INVALID"}`. Falha de integração ou
composição ausente retorna `503` com código estável, sem `str(exception)`.

## Cenários de aceite

1. Requisição válida é encaminhada ao endpoint injetado com o payload intacto,
   `request_context` derivado apenas do transporte, request ID e timestamp.
2. O resolver de autenticação recebe o contexto de transporte; o host não
   inventa tenant nem transforma campos do JSON em autoridade.
3. Método, caminho, content type, JSON inválido, corpo acima do limite e
   request ID inválido falham antes da chamada ao endpoint.
4. Exceção do resolver ou endpoint vira erro estável `503`, sem mensagem da
   exceção no corpo.
5. Resposta fora do contrato (status ou body não permitidos) falha fechado
   com `503`, sem serializar objetos arbitrários.
6. Nenhum cenário escreve em banco, chama rede, lê `.env` ou acessa o MCE.

## Não objetivos

Este pacote não implementa autenticação GenCore, provider GenLLMGwy,
persistência, frontend, deploy, TLS, OIDC ou operação real. Esses gates
continuam dependentes dos respectivos repositórios e evidências de runtime.
