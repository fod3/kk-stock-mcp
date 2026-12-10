# kk-stock-mcp

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-fod3-kk-stock-mcp-fe1ffffa/badge.svg)](https://www.tensorblock.co/mcp/servers/github-fod3-kk-stock-mcp-fe1ffffa)

**KK资本（keiicapital.cn）A股复盘数据平台的开放 MCP 数据层——免费、只读、标准协议、免安装免密钥。**
**The open MCP data layer of KK Capital, a comprehensive China A-share review data platform — free, read-only, no auth.**

托管 SSE 端点（免安装直连）: `https://keiicapital.cn/mcp/sse`

## 平台定位 / Platform

KK资本是覆盖 **涨停复盘、连板梯队、题材生命周期、龙虎榜席位、相对强度 RPS、估值双低、科技热度雷达** 的全面 A 股复盘数据平台（[keiicapital.cn](https://keiicapital.cn)，1200+ 个交易日归档、5000+ 只个股档案免登录可回看）。本 MCP 服务是它的开放数据层——**首发涨停复盘系工具矩阵，后续持续开放更多数据面**。

KK Capital is a comprehensive A-share review platform (limit-up review, ladder, theme lifecycle, dragon-tiger list, RPS, valuation, tech radar). This MCP server is its open data layer — the limit-up toolset ships first, more surfaces follow.

## 数据面 / What you get

| 工具 Tool | 返回什么 | What it returns |
|---|---|---|
| `list_trade_dates` | 有复盘归档的交易日清单（导航件，先用它选日期） | Recent trading dates with archives (use first) |
| `get_daily_review` | 单日涨停复盘：涨停/炸板/封板率/连板/最高板 | Limit-up count, broken count, seal rate, lianban count, max board for one day |
| `get_limit_ladder` | 连板天梯：按板位分层（2板+），含涨停原因 | Consecutive limit-up stocks grouped by board height with reasons |
| `get_stock_limit_history` | **单票全史涨停档案**（2021-10 以来每次涨停/连板与原因）——本服务最深独家数据面 | **Full limit-up history of one stock since 2021-10** — every limit-up day, streak count, reason |
| `list_theme_lifecycle` | 题材生命周期：萌发/主升/分歧/见顶/退潮+龙头 | Market themes with lifecycle stage, counts, leaders |

覆盖：2021年10月以来全部交易日，收盘后定版（约北京时间15:30）。
Coverage: every trading day since **2021-10**, finalized after market close.

## 接入 / Quickstart

### 方式一 — 远程 SSE（免安装 / no install）

任何支持远程 SSE 的 MCP 客户端，直接填地址：
Any MCP client that supports remote SSE servers:

```
https://keiicapital.cn/mcp/sse
```

### 方式二 — stdio 本地桥（uvx）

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

适用于 Claude Desktop / Cursor 及一切支持 stdio 的 MCP 宿主。
Works in Claude Desktop, Cursor, and any MCP host with stdio servers.

### 方式三 — pip

```bash
pip install git+https://github.com/fod3/kk-stock-mcp
kk-stock-mcp   # 运行 stdio 服务 / runs stdio server
```

## 可以问你的 AI 什么 / Example questions

- 昨天A股封板率多少？/ What was the limit-up seal rate yesterday in A-shares?
- 给我2026-12-09的连板天梯 / Show me the consecutive limit-up ladder for 2026-12-09
- 000536近120个交易日的全部涨停记录 / List every limit-up of stock 000536 in the past 120 days
- 现在哪些题材在主升阶段？/ Which market themes are in the accelerating stage right now?
- 最高板是几板、是谁？/ What is the highest board height today and which stock holds it?

## 合规 / Compliance

只发布数据事实，零评论零建议。**数据仅供研究参考，不构成投资建议。**
Facts only — counts, dates, streaks, zero commentary. **Data for research only, not investment advice.**

## License

MIT
