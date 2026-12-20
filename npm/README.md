# kk-stock-mcp — A股涨停复盘 MCP stdio bridge

`kk-stock-mcp` 是一个真实可用的 Node.js stdio bridge。它把只支持 stdio 的 MCP 客户端桥接到 KK资本托管的 streamable-http MCP 端点：

```text
https://keiicapital.cn/mcp
```

服务免费、只读、免密钥。覆盖 A股涨停复盘、连板天梯、涨停梯队、一进二晋级率、题材归簇、题材生命周期、单票涨停档案总貌；归档自 2021 年 10 月。公共层批量市场KPI序列先返最近120行、单票逐次明细先返最近250个归档交易日。数据仅供研究参考，不构成投资建议。

## 使用

支持 stdio 的 MCP 客户端配置：

```json
{
  "mcpServers": {
    "kk-stock": {
      "command": "npx",
      "args": ["-y", "kk-stock-mcp"]
    }
  }
}
```

如果客户端原生支持 streamable-http，优先直连 `https://keiicapital.cn/mcp`，不需要安装本包。

## 工具

桥接后不定义另一套假工具，而是透传远端 MCP 的 `initialize`、`tools/list` 与 `tools/call` 等 JSON-RPC 消息。当前远端提供 7 个只读工具：`list_trade_dates`、`get_market_overview`、`get_limit_ladder`、`get_stock_limit_history`、`list_theme_lifecycle`、`get_promotion_rate`、`get_theme_clusters`。

## 环境变量

- `KK_STOCK_MCP_URL`：覆盖远端端点，默认 `https://keiicapital.cn/mcp`。

## 文档

中文接入页：https://keiicapital.cn/mcp-server<br>
源代码：https://github.com/fod3/kk-stock-mcp
