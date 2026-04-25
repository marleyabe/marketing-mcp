# spec: 001-list-accounts

## Contexto

O LLM precisa descobrir quais contas estão disponíveis antes de qualquer operação (revisão, sugestões, budget). Todas as outras tools exigem `account_id` como entrada.

## User story

Como **analista de mídia**, quero **listar contas disponíveis** para **escolher em qual conta vou operar**.

## Superfície MCP

### Nome da tool
`list_accounts`

### Descrição (1 linha)
`List all available accounts with active platforms.`

### Parâmetros
Nenhum.

### Retorno

`list[AccountRef]` onde:

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `account_id` | `str` | ID da conta |
| `account_name` | `str` | Nome de exibição |
| `platforms` | `list[str]` | Plataformas ativas (`google`, `meta`) |

## Critérios de aceite

- [x] Chama `GET /clientes`
- [x] Retorna lista adaptada (sem campos não usados pelo LLM)
- [x] Erro 4xx/5xx da API propaga como erro de tool
- [x] Teste in-memory com `fastmcp.Client` valida shape do retorno

## Fora de escopo

- Paginação (API não oferece).
- Filtros por plataforma (LLM pode filtrar o resultado).
