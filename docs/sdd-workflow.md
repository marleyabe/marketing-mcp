# SDD Workflow (leve)

## Objetivo

Specs como fonte-de-verdade do comportamento. Código é expressão da spec. Baixo atrito: 3 arquivos por feature, sem tooling externo.

## Estrutura

```
docs/specs/
├── _templates/{spec.md, plan.md, tasks.md}
└── NNN-slug/
    ├── spec.md   # O QUÊ / POR QUÊ
    ├── plan.md   # COMO
    └── tasks.md  # checklist granular
```

`NNN` = número sequencial zero-padded (`001`, `002`, ...). `slug` = kebab-case descritivo.

## Ciclo

1. **spec.md** — escrito primeiro. Congelado antes de avançar.
2. **plan.md** — mapeia spec → módulos, endpoints, DTOs, riscos.
3. **tasks.md** — checklist granular (schema, adapter, logic, tool, teste, docs).
4. **Código** — implementa seguindo tasks. Nenhuma task marcada sem teste correspondente.
5. **PR** — só abre com tasks 100% e `pytest` verde. PR referencia `docs/specs/NNN-slug/`.

## Quando abrir nova spec

- Toda tool MCP nova.
- Toda mudança de contrato de uma tool existente (campos, semântica).
- Toda mudança de camada transversal com impacto em >1 tool (ex: cliente HTTP, logging).

## Não precisa de spec

- Refactor interno sem mudança de contrato.
- Bugfix pontual com teste de regressão.
- Ajuste de formatação / typo.

## Links cruzados

- Cada `plan.md` lista os arquivos `src/…` que serão tocados.
- Cada arquivo de código não-trivial referencia a spec que o originou como comentário no topo:
  `# spec: docs/specs/007-daily-review/spec.md`
