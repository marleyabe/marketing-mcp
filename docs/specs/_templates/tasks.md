# tasks: <NNN-slug>

- [ ] schema em `src/ads2u_mcp/schemas/<file>.py`
- [ ] adapter em `src/ads2u_mcp/adapters/<file>_adapter.py` + teste unit
- [ ] regra de negócio em `src/ads2u_mcp/logic/<file>.py` + teste unit (se aplicável)
- [ ] tool em `src/ads2u_mcp/tools/<file>.py` + teste in-memory
- [ ] atualizar `docs/architecture.md` (se tocar camadas/regras)
- [ ] medir token budget da tool (`fastmcp inspect`) — alvo < 300
- [ ] `pytest` verde
