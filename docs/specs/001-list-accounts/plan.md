# plan: 001-list-accounts

## Endpoints consumidos

| Método | Path | Quando |
|--------|------|--------|
| GET | `/clientes` | Sempre |

## Módulos tocados

| Arquivo | Mudança |
|---------|---------|
| `src/ads2u_mcp/schemas/account.py` | novo: `AccountRef` |
| `src/ads2u_mcp/adapters/account_adapter.py` | novo: `to_account_ref`, `to_account_refs` |
| `src/ads2u_mcp/tools/list_accounts.py` | novo: `register(mcp, client)` |
| `src/ads2u_mcp/server.py` | registrar tool |
| `tests/tools/test_list_accounts.py` | novo |

## DTO final

```python
class AccountRef(BaseModel):
    account_id: str
    account_name: str
    platforms: list[str]
```

## Riscos / decisões

- API retorna `platforms` como lista de strings; normalizamos para `list[str]` mesmo que venha vazio/None.
- Sem cache — chamada é barata e a listagem muda raramente.
