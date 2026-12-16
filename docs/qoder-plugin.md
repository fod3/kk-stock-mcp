# KK资本A股涨停复盘 / KK Capital A-share Review

免费、免key、只读的 A 股涨停复盘数据插件。安装后，Qoder 可以通过远程 MCP 服务查询 KK资本（keiicapital.cn）的复盘归档：有效交易日、市场KPI、连板梯队、晋级率、题材生命周期、题材簇和单票涨停履历。

## 使用前提

- Qoder 交互会话需要登录 Qoder 账号。
- 本插件接入的 MCP 服务本身不需要 API key、OAuth、测试账号或本地服务进程。
- 远程 endpoint：`https://keiicapital.cn/mcp`，streamable HTTP，只读。

## 安装后怎么问

```text
用 KK Capital MCP 总结最新归档交易日的A股涨停复盘。
```

```text
查询最近60个交易日一进二晋级率，并保留样本数和窗口。
```

```text
查看 000001 自2021年10月以来的涨停履历。
```

批量历史扫描时，优先让 Agent 使用 `list_trade_dates` 的 `include_market_series=true`，一次取回多天紧凑市场KPI。

## 数据边界

数据归档自 2021-10 起连续覆盖 1200+ 个交易日。内容仅供历史研究参考，不构成投资建议，不提供交易指令、收益承诺或自动交易。

## 链接

- 官网：https://keiicapital.cn/mcp-server
- 仓库：https://github.com/fod3/kk-stock-mcp
- 隐私政策：https://keiicapital.cn/privacy
