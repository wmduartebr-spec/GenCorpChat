# GenCorpChat — superfície web 0.1.0

**Status:** SpecDD aprovada para implementação neste pacote.

## Objetivo

Disponibilizar a superfície corporativa `/app/chat` para um usuário já
autenticado, sem criar uma segunda sessão de identidade. A página é um shell
estático acessível; a resposta governada continua vindo exclusivamente de
`POST /api/mind-chat`.

## Contrato

- `GET /app/chat` retorna HTML local com `Content-Type: text/html`.
- O shell não contém token, tenant, escopo, credencial, segredo ou URL de
  provider. Também não carrega CDN ou script remoto.
- O formulário envia apenas `message`, `purpose` e `schema_version` para a
  rota do host; o browser não envia autoridade de tenant.
- Estados do endpoint (`ok`, `empty`, `unavailable`, `degraded`) são
  apresentados como estado visível e distinto; erro HTTP é apresentado como
  erro estável sem exceção bruta.
- Citações, cobertura e truncamento são renderizados quando presentes.
- A superfície não implementa autenticação, armazenamento, política ou
  inferência; essas capacidades permanecem nos componentes GenCore,
  GenAKLmm e GenLLMGwy, respectivamente.

## Aceite

1. O shell é servido sem chamar o endpoint governado.
2. A página contém formulário, mensagem de estado e regiões acessíveis para
   resposta e citações.
3. O JavaScript faz POST apenas para `/api/mind-chat` e trata erro/estado sem
   inserir HTML recebido como markup executável.
4. Nenhuma dependência externa ou segredo aparece no artefato.

## Não objetivos

Login/OIDC, troca de tenant, streaming, anexos, persistência offline,
provider, deploy e evidência de runtime real continuam fora deste pacote.
