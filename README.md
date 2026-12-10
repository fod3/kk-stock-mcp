# kk-stock-mcp

**A-share (China) limit-up review data as a standard MCP server — free, read-only.**
**A股涨停复盘数据的 MCP 服务——免费、只读、标准协议。**

Hosted SSE endpoint（免安装直连）: `https://keiicapital.cn/mcp/sse`

## What you get / 数据面

| Tool | What it returns | 说明 |
|---|---|---|
| `list_trade_dates` | Recent trading dates with archives (use first) | 有复盘归档的交易日清单，导航件 |
| `get_daily_review` | Limit-up count, broken count, seal rate, lianban count, max board for one day | 单日涨停复盘：涨停/炸板/封板率/连板/最高板 |
| `get_limit_ladder` | Consecutive limit-up stocks grouped by board height (2板+) with reasons | 连板天梯：按板位分层，含涨停原因 |
| `get_stock_limit_history` | **Full limit-up history of one stock since 2021-10** — every limit-up day, streak count, reason | **单票全史涨停档案**——每次涨停/连板与原因，本服务最深独家数据面 |
| `list_theme_lifecycle` | Market themes with lifecycle stage (emerging/accelerating/divided/topping/fading), counts, leaders | 题材生命周期：萌发/主升/分歧/见顶/退潮+龙头 |

Coverage: every trading day since **2021-10**, finalized after market close.
覆盖：2021年10月以来全部交易日，收盘定版。

## Quickstart / 接入

### Option 1 — remote SSE (no install / 免安装)

Any MCP client that supports remote SSE servers:

```
https://keiicapital.cn/mcp/sse
```

### Option 2 — stdio via uvx / 本地桥

```json
{
  "mcpServers": {
    "kk-stock": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/fod3/kk-stock-mcp", "kk-stock-mcp"]
    }
  }
}
```

Works in Claude Desktop, Cursor, and any MCP host with stdio servers.
适用于 Claude Desktop / Cursor 及一切支持 stdio 的 MCP 宿主。

### Option 3 — pip

```bash
pip install git+https://github.com/fod3/kk-stock-mcp
kk-stock-mcp   # runs stdio server
```

## Example questions to ask your AI / 可以问什么

- "What was the limit-up seal rate yesterday in A-shares?" / 昨天A股封板率多少
- "Show me the consecutive limit-up ladder for 2026-12-09" / 给我2026-12-09的连板天梯
- "List every limit-up of stock 000536 in the past 120 trading days" / 000536近120个交易日的全部涨停记录
- "Which market themes are in the accelerating stage right now?" / 现在哪些题材在主升阶段

## Compliance / 合规

Facts only — this service publishes market data facts (counts, dates, streaks)
with zero commentary and zero recommendations.
只发布数据事实，零评论零建议。**数据仅供研究参考，不构成投资建议。
Data for research only, not investment advice.**

## License

MIT
