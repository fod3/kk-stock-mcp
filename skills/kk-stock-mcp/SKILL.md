---
name: kk-stock-mcp
description: Query KK Capital's free read-only China A-share limit-up review MCP for daily market KPI, consecutive-board ladders, promotion rates, theme lifecycle, and per-stock limit-up history. Use when the user asks about A股涨停复盘, 连板天梯, 一进二/晋级率, 题材生命周期, 龙虎榜 context, or a Chinese stock's limit-up history.
license: MIT
---

# KK Stock MCP

Use this skill to answer factual questions about China A-share limit-up review data through KK Capital's free read-only MCP endpoint.

## Connect the MCP server

If the client does not already have KK Capital configured, use the hosted streamable-http endpoint:

```json
{
  "mcpServers": {
    "kk-stock": {
      "type": "streamable-http",
      "url": "https://keiicapital.cn/mcp"
    }
  }
}
```

No signup, API key, or authentication is required. The endpoint is read-only.

## Available tools

- `list_trade_dates`: recent trading dates that have finalized review archives.
- `get_market_overview`: one day's market KPI — limit-up count, broken-limit count, seal rate, consecutive-board count, highest board.
- `get_limit_ladder`: one day's consecutive-board ladder grouped by board height, with limit-up reasons.
- `get_promotion_rate`: historical promotion-rate statistics from N board to N+1 board, with sample size and baseline.
- `get_theme_clusters`: one day's limit-up stocks grouped into theme clusters.
- `get_stock_limit_history`: a stock's limit-up history since 2021-10, including streaks and reasons.
- `list_theme_lifecycle`: recent market themes with lifecycle stage, counts, and leaders.

## Required workflow

1. For date-scoped questions, call `list_trade_dates` first unless the user supplied a date you know has an archive. `get_market_overview`, `get_limit_ladder`, and `get_theme_clusters` error on dates without finalized archives.
2. Treat empty `date` as the latest finalized trading day, not necessarily today's intraday state.
3. Use the narrowest tool that answers the question:
   - market breadth or sentiment KPI → `get_market_overview`
   - named stocks in the ladder → `get_limit_ladder`
   - first-to-second-board or other promotion-rate questions → `get_promotion_rate`
   - hot themes or theme structure → `get_theme_clusters` or `list_theme_lifecycle`
   - one stock's prior limit-ups → `get_stock_limit_history`
4. Preserve sample size, lookback window, board level, and timezone/date when reporting statistics. Do not turn a historical rate into a prediction.
5. If a tool returns an error object or hint, say the archive is unavailable for that date and choose a valid archived date instead of guessing.

## Answer style

- Lead with the direct factual answer, then the evidence fields.
- Keep Chinese market terms precise: 涨停, 炸板, 封板率, 连板, 一进二, 晋级率, 题材生命周期.
- For promotion rates, always include the window and sample size when present.
- For stock histories, distinguish individual limit-up events from consecutive-board streaks.
- Do not recommend buying, selling, position sizing, or future price targets. If the user asks for trading advice, provide only the factual data and state: 数据仅供研究参考，不构成投资建议。

## Source and attribution

Data source: KK Capital（keiicapital.cn）A股涨停复盘工作台. Archives start in 2021-10 and are finalized after market close, normally around 19:00 Asia/Shanghai. When reusing the data in public output, attribute it as「KK资本 keiicapital.cn」.
