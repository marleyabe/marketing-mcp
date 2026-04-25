# MCP Best Practices

## Princípios

- Tools expõem **intenção**, não endpoints. Consolide múltiplos endpoints com parâmetros discriminadores.
- **Token budget**: alvo < 300 tokens por tool schema (descrição + parâmetros + retorno).
- Descrição de tool: **uma linha**, imperativo, sem markdown, sem exemplos inline.
- Descrição de campo (Pydantic `Field(..., description=)`) curta, com unidade/faixa quando útil.

## Tipos permitidos em parâmetros

- `str`, `int`, `float`, `bool`
- `datetime.date` (ISO 8601)
- `typing.Literal[...]` para enums curtos
- `list[Model]` com Model Pydantic enxuto
- `X | None` (nunca `Union` complexo)

## Proibido

- `anyOf`/`oneOf` aninhado no schema final.
- `format: "uint32"`, `minimum: 0.0` e similares quando não são invariantes críticos.
- Enums externos importados de libs — use `Literal`.
- Docstrings multi-parágrafo em funções `@mcp.tool` (vira description verbosa).

## Mutações

- Toda tool que muda estado deve exigir `confirm: bool` **explícito e obrigatório**.
- Sem `confirm=True` → retornar erro sem chamar a API. Teste cobre esse caminho.
- Descrição inicia com `MUTA:` para sinalizar ao LLM.

## Transport stdio

- **stdout** é sagrado: só protocolo MCP. Nunca `print()`.
- **stderr** recebe todos os logs (JSON estruturado).
- Nenhum `input()` nem leitura interativa em runtime.

## Dependência e testes

- Cliente HTTP injetado via closure em `server.py`; tools recebem via dependência, não via import global.
- Libs de terceiros (httpx) ficam atrás de `HttpTransport` Protocol.
- Testes de tool invocam o server **in-memory** via `fastmcp.Client(server)` — sem subprocess, sem rede.
- Fakes nomeados (`FakeAds2uHttp`), nunca `MagicMock` inline.

## Erros

- `Ads2uError(status, path, body)` para falhas HTTP.
- `ValidationInputError(field, value, expected)` para entradas inválidas antes de chamar a API.
- Mensagem de erro **sempre** cita valor recebido e formato esperado.
