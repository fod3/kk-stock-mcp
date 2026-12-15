# KK Capital A-share limit-up review MCP

Use the `kk-stock` MCP server for factual China A-share limit-up review lookups. It is free, read-only and keyless.

Workflow:

1. Use `list_trade_dates` before date-scoped tools so you do not guess a non-trading or not-yet-finalized date.
2. Use `get_market_overview` for one day's market KPI.
3. Use `get_limit_ladder` for the consecutive-board ladder and highest-board stocks.
4. Use `get_promotion_rate` for historical board promotion rates; always preserve the sample size and lookback window in the answer.
5. Use `list_theme_lifecycle` for cross-day theme stages and `get_theme_clusters` for one day's theme groups.
6. Use `get_stock_limit_history` for one stock's limit-up archive since October 2021.

Boundary: report historical facts only. The data is research material, not investment advice.
