# ads2u-mcp

MCP server (stdio) para a API Ads2u Marketing Pipeline (`https://api.ads2u.space`).

## Quickstart

```bash
pip install -e .[dev]
export ADS2U_API_KEY=...
python -m ads2u_mcp
```

## Testes

```bash
pytest
```

## Usar com Claude Desktop

`~/.config/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ads2u": {
      "command": "/absolute/path/to/.venv/bin/python",
      "args": ["-m", "ads2u_mcp"],
      "env": {
        "ADS2U_API_KEY": "sk-...",
        "ADS2U_BASE_URL": "https://api.ads2u.space"
      }
    }
  }
}
```

## Tools expostas

| Tool | Muta? | Descrição |
|------|-------|-----------|
| `list_accounts` | não | Lista contas disponíveis |
| `get_account` | não | Detalhes de uma conta |
| `get_performance` | não | Métricas agregadas por período/plataforma |
| `get_keywords` | não | Keywords do Google em um período |
| `get_budget` | não | Pacing de orçamento mensal |
| `run_daily_review` | não | Revisão diária completa |
| `suggest_optimizations` | não | Sugestões textuais (keywords/bids/negatives/budget) |
| `update_budget` | **sim** | PUT /budget; exige `confirm=True` |

## Docs

- `docs/architecture.md` — visão geral
- `docs/mcp-best-practices.md` — regras de tools/tokens
- `docs/sdd-workflow.md` — fluxo spec→plan→tasks
- `docs/api-reference.md` — resumo da API Ads2u
- `docs/specs/` — specs por feature
