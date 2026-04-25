# Ads2u API — Referência

Base URL: `https://api.ads2u.space`
Versão: `0.4.0` (OpenAPI em `/openapi.json`).
Auth: header `X-API-Key`. Marcado como opcional no schema, mas tratar como **obrigatório em prod**.

## Endpoints

### Health / Clientes / Users

| Método | Path | Resposta |
|--------|------|----------|
| GET | `/health` | `HealthOut{status, postgres, schemas}` |
| GET | `/clientes` | `list[ClienteOut{account_id, account_name, platforms}]` |
| GET | `/clientes/{account_id}` | `ClienteOut` |
| GET | `/users` | `list[UserOut]` |
| POST | `/createuser` | `UserOut` (fora do escopo inicial do MCP) |

### Google — performance

| Método | Path | Query | Resposta |
|--------|------|-------|----------|
| GET | `/google/yesterday` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/google/lastweek` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/google/lastmonth` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/google` | `start-date` (req), `end-date?`, `account_id?` | `list[DailyMetricsRow]` |
| GET | `/google/keywords` | `start-date` (req), `end-date?`, `account_id?` | `list[KeywordRow]` |

### Meta — performance

| Método | Path | Query | Resposta |
|--------|------|-------|----------|
| GET | `/meta/yesterday` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/meta/lastweek` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/meta/lastmonth` | `account_id?` | `list[DailyMetricsRow]` |
| GET | `/meta` | `start-date` (req), `end-date?`, `account_id?` | `list[DailyMetricsRow]` |

### Budget

| Método | Path | Body | Resposta |
|--------|------|------|----------|
| GET | `/budget/{account_id}` | — | `list[ClientBudgetOut]` |
| GET | `/budget/{account_id}/{platform}` | — | `ClientBudgetOut` |
| PUT | `/budget/{account_id}` | `ClientBudgetIn{platform, monthly_budget, currency, active}` | `ClientBudgetOut` |

### Review

| Método | Path | Query | Resposta |
|--------|------|-------|----------|
| GET | `/review/{account_id}` | `start-date?`, `end-date?` | `AccountReview` |

## Schemas-chave

- `AccountPerformance`: `impressions, clicks, spend, conversions, conversion_value, ctr, cpc, cpa, roas`
- `DailyMetricsRow`: linhas diárias por plataforma com métricas + `date, account_id, account_name`
- `BudgetPacing`: `monthly_budget, currency, spent_mtd, pct_consumed, days_elapsed_pct, pace_flag`
- `CampaignRow`: `campaign_name, status, spend, conversions, conversion_value, roas`
- `KeywordRow` (reviews): `keyword_text, match_type, campaign_name, ad_group_name, impressions, clicks, spend, conversions, conversion_value, roas, quality_score`
- `SearchTermRow`: `search_term, campaign_name, ad_group_name, matched_keyword_text, matched_keyword_match_type, status, impressions, clicks, spend, conversions, roas`
- `SearchTermBuckets`: `top_by_spend_no_conv, high_roas`
- `NegativesCoverage`: `total_negatives, campaigns_without_negatives`
- `ReviewSignal`: `code, severity, message`
- `AccountReview`: `account, period, performance, campaigns, keywords_top, search_terms, negatives, budget, signals`

## Gaps conhecidos

- Sem endpoint para criar/pausar keywords.
- Sem endpoint para aplicar negativas.
- Sem ajuste de lance (bid).
- Sem histórico de mudanças em `/budget`.
- Sem dry-run em `PUT /budget`.
- Sem paginação em `/google/keywords`.
- Sem comparação período-sobre-período em `/review`.
- Sem pausar/ativar campanha.
- Sem webhook de alertas.
- `X-API-Key` marcado como opcional — confirmar política real.
