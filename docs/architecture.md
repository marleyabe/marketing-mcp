# Arquitetura

## Fluxo

```
LLM (Claude) ──stdio──▶ FastMCP server
                          │
                          ├─ tools/*           (registra @mcp.tool)
                          │     │
                          │     ├─▶ adapters/*  (API dict → DTO leve)
                          │     └─▶ logic/*     (regras puras, sem I/O)
                          │
                          └─▶ http/Ads2uClient ──HTTPS──▶ api.ads2u.space
```

## Camadas e regras de dependência

| Camada | Pode importar de | Não pode importar de |
|--------|------------------|----------------------|
| `tools` | `adapters`, `logic`, `schemas`, `http`, `errors` | — |
| `adapters` | `schemas` | `tools`, `http` |
| `logic` | `schemas` | `tools`, `http`, `adapters` |
| `http` | `config`, `errors` | `tools`, `adapters`, `logic` |
| `schemas` | — | qualquer outra camada |

## Dependency Injection

`server.py` é o único lugar que instancia o `Ads2uClient`:

```python
settings = Settings()
client = Ads2uClient(base_url=settings.base_url, api_key=settings.api_key, timeout_s=settings.timeout_s)
mcp = FastMCP("ads2u")
register_list_accounts(mcp, client)
register_get_performance(mcp, client)
# ...
```

Cada módulo em `tools/` exporta `register_<name>(mcp, client)` que cria a tool por closure.

## Erros

- `Ads2uError(status, path, body)` — envelopa falhas HTTP (4xx/5xx, timeouts).
- `ValidationInputError(field, value, expected)` — entrada inválida antes de chamar a API.
- Tools **não capturam** `Ads2uError`: deixam propagar; FastMCP serializa como erro de ferramenta para o LLM.

## Logs

- JSON estruturado em **stderr** (stdout é reservado ao protocolo stdio).
- Nível via `LOG_LEVEL` (default `INFO`).
- Campos padrão: `ts, level, logger, msg`; requisições HTTP logam `method, path, status, elapsed_ms`.

## Config

Env vars (`.env.example`):

| Var | Default | Descrição |
|-----|---------|-----------|
| `ADS2U_API_KEY` | — (obrigatório) | Header `X-API-Key` |
| `ADS2U_BASE_URL` | `https://api.ads2u.space` | Base URL |
| `ADS2U_TIMEOUT_S` | `20` | Timeout de cliente HTTP |
| `LOG_LEVEL` | `INFO` | Nível de log |

## Timeouts / retries

- Timeout global configurável (padrão 20s).
- Retries **apenas em GET** (até 2 tentativas em 5xx/timeout). Nenhum retry em `PUT`.
- Sem cache: cada chamada do LLM vai à API (simplicidade primeiro; otimizar se virar problema).
