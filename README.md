# kk-stock-mcp — A股涨停复盘 MCP

[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/fod3/kk-stock-mcp)
[![Listed on MCP Collection](https://mcpcollection.com/badge/kk-capital-a-share-limit-up-review.svg)](https://mcpcollection.com/server/kk-capital-a-share-limit-up-review)
[![backskills tracked](https://www.backskills.ai/badge/gh%3Afod3%2Fkk-stock-mcp%2FSKILL.md.svg)](https://www.backskills.ai/skill?id=gh%3Afod3%2Fkk-stock-mcp%2FSKILL.md)
[![Manufact MCP quality score](https://manufact.com/api/og/checklist/badge?slug=kk-capital)](https://manufact.com/leaderboard/kk-capital)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-fod3-kk-stock-mcp-fe1ffffa/badge.svg)](https://www.tensorblock.co/mcp/servers/github-fod3-kk-stock-mcp-fe1ffffa)

**KK资本（keiicapital.cn）A股涨停复盘数据的开放 MCP 公共数据层——免费、只读、免密钥；批量市场KPI序列公共层先返最近120行，单票逐次明细公共层先返最近250个归档交易日。**
**Free read-only public-layer MCP access to KK Capital's China A-share limit-up review data — no signup, no key; compact market KPI series are capped at the most recent 120 rows and stock event-level detail at the most recent 250 archived trading days.**

托管 streamable-http 端点（免安装直连）: `https://keiicapital.cn/mcp`

免安装网页实测：[中文接入页](https://keiicapital.cn/mcp-server) / [English landing page](https://keiicapital.cn/en/mcp-server) 的按钮会直接调用端点并返回最新交易日、市场 KPI 与一进二晋级率。首页和两个接入页还加载 `webmcp-tools.js`：支持 WebMCP 的浏览器会把同一组 7 个只读工具直接注册给浏览器 Agent；不支持的浏览器自动忽略。WebMCP Registry 已用真实浏览器扫描并在首页识别全部 7 个工具。

![Live keyless MCP JSON-RPC demo](assets/demo-keyless-mcp.webp)

Independent live checks: [Manufact 85/100 Grade A](https://manufact.com/leaderboard/kk-capital) · [Does It MCP open endpoint](https://doesitmcp.com/yesitdoes/fod3-kk-stock-mcp) · [Glama connector](https://glama.ai/mcp/connectors/io.github.fod3/kk-stock-mcp) · [MCPServers.org](https://mcpservers.org/servers/fod3/kk-stock-mcp) · [MCP Collection verified](https://mcpcollection.com/server/kk-capital-a-share-limit-up-review) · [Serverdex Grade A](https://serverdex.io/server/io-github-fod3-kk-stock-mcp)

<details>
<summary>More independent directories, mirrors and live checks (40)</summary>

[contextdog uptime](https://contextdog.com/s/io.github.fod3/kk-stock-mcp) · [alalanet owner-verified](https://alalanet.com/s/wln4i7ggxns2fizg) · [MCP Harbor](https://ai.mcpharbor.dev/servers/io.github.fod3/kk-stock-mcp) · [SarnAI agent discovery](https://board.sarnai.dev/browse/listing/b7831717-42de-48ed-911c-3ce3783c6125) · [AgentShare curated registry](https://agentshare.dev/registry/464) · [MoCoPo gateway verified](https://mocopo.ai/servers/io.github.fod3--kk-stock-mcp) · [Datacensus live check](https://agents.datacensus.org/mcp/server/io.github.fod3-kk-stock-mcp/) · [L’Agora security scan](https://lagora.dev/fiche/io.github.fod3/kk-stock-mcp) · [skills-hub install page](https://skills-hub.ai/mcp-servers/io-github-fod3-kk-stock-mcp) · [AI Models Info mirror](https://ai.tn/mcp/io-github-fod3--kk-stock-mcp) · [ainet evidence rank](https://ainet.149.130.166.34.nip.io/api/find?q=kk-stock-mcp) · [AgentAtlas install page](https://agentatlas.dev/servers/io-github-fod3-kk-stock-mcp/) · [L’Atlas weekly live test](https://latlas.dev/mcp/io.github.fod3/kk-stock-mcp) · [skills.sh install/security page](https://www.skills.sh/fod3/kk-stock-mcp) · [submitby.ai verified listing](https://submitby.ai/projects/kk-capital-a-share-limit-up-review-mcp-61dbb05e) · [Not Human Search 100/100](https://nothumansearch.ai/site/keiicapital.cn) · [mcp.tc listing](https://mcp.tc/i/kk-capital-a-share-review) · [mcpserver.dev listing](https://mcpserver.dev/s/kk-capital-a-share-review_7wvzdd1) · [MCPRepository](https://mcprepository.com/fod3/kk-stock-mcp) · [Bounty MCP Registry owner-verified](https://bounty.brelsfordsoftware.com/registry/servers/cn.keiicapital/kk-stock-mcp) · [Listed by Agent verified](https://listedbyagent.com/p/kk) · [TensorBlock MCP Index](https://www.tensorblock.co/mcp/servers/github-fod3-kk-stock-mcp-fe1ffffa) · [LibHunt](https://www.libhunt.com/r/kk-stock-mcp) · [LobeHub](https://lobehub.com/mcp/fod3-kk-stock-mcp) · [mcptry](https://mcptry.com/servers/io.github.fod3/kk-stock-mcp) · [Koskamo live check](https://koskamo.com/explore/kk-stock-mcp) · [Wellknown agent page](https://wellknown.network/agents/kk-stock-mcp) · [Claude Code Agents install page](https://www.claudecodeagents.com/mcp/kk-capital) · [A2A Registry](https://www.a2a-registry.org/agent/5de231e4-1aac-4f4b-9dea-5ab9fd52c93d) · [AI Tools Free Today](https://aitoolsfree.today/tools/902c5e16-dca7-4ba0-b554-e87d671510dd) · [LLMS Central llms.txt page](https://llmscentral.com/domain/keiicapital.cn) · [RealRank listing](https://www.realrank.lol/listed/keiicapital.com) · [TuringLinks MCP page](https://turinglinks.com/link/3515/china-a-share-limit-up-review-mcp-server) · [PromptFrenzy AI Directory](https://www.promptfrenzy.com/directory/keiicapital) · [otra.city listing](https://otra.city/lot/boulevard-end-west-2) · [TechTools Launchpad MCP listing](https://techtools.cz/launchpad-api/listing/21179-kk-capital-a-share-review-mcp) · [AI Love My Site llms.txt catalog](https://ailovemysite.com/llms-txt-catalog/site/keiicapital.cn) · [WebMCP Registry browser-scan listing](https://www.wmcp.ai/sites/keiicapital.cn) · [webmcp.xyz community listing](https://webmcp.xyz/site/51a63682-51aa-4ca0-952f-2c8a69baed93)

</details>

[Add to Cursor / 一键装入 Cursor](https://cursor.com/install-mcp?name=kk-stock-mcp&config=eyJ0eXBlIjoiaHR0cCIsInVybCI6Imh0dHBzOi8va2VpaWNhcGl0YWwuY24vbWNwIn0%3D)（仓库已带 `.cursor-plugin/plugin.json` + Cursor专用 `.cursor-plugin/mcp.json`，也可直接提交 Marketplace 审核）
[Add to VS Code / 一键装入 VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522kk-stock%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%2F%2Fkeiicapital.cn%2Fmcp%2522%257D)
[Add connector in Claude / 在 Claude 添加连接器](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=KK%20Capital%20A-share%20Review&connectorUrl=https%3A%2F%2Fkeiicapital.cn%2Fmcp)
Kimi Code：`/plugins install https://github.com/fod3/kk-stock-mcp/tree/main`（Kimi Code CLI 2.10.1 实测 connected / 7 tools）

面向「A股涨停复盘 MCP / 连板天梯 MCP / 涨停梯队 / 一进二晋级率 / 题材生命周期 / 单票涨停历史」场景的免费只读数据接口。中文接入页：[keiicapital.cn/mcp-server](https://keiicapital.cn/mcp-server)；English landing page：[keiicapital.cn/en/mcp-server](https://keiicapital.cn/en/mcp-server)。

## 中文任务教程 / Chinese task tutorials

- [Claude/Cursor等AI助手怎么查A股涨停复盘数据](https://keiicapital.cn/guide/ai-assistant-stock-review-data)：用 3 种接入方式对照选择 MCP端点、JSON-RPC直连或公开复盘页，并给出 30 秒连通验收与防止 AI 混用记忆/工具数据的口径。
- [A股涨停复盘API怎么免费获取数据](https://keiicapital.cn/guide/free-limit-review-data-api)：对照公开归档、home.json、feed/llms-full、MCP/JSON-RPC 四种免费入口，含最小连通示例、120/250公共层边界，并如实说明当前没有完整按日期 GET REST 端点。
- [用KK资本MCP做一个A股复盘机器人](https://keiicapital.cn/guide/mcp-review-bot)：三步接入免密钥 MCP、复制固定复盘提示词、收盘后生成可核验 Markdown 日报；含 Python JSON-RPC 最小示例和公共层深度边界。
- 可运行示例：[`examples/daily_review_bot.py`](examples/daily_review_bot.py) 只用 Python 标准库直连托管端点，生成带市场KPI、连板梯队、题材分组、一进二基线、生命周期和截断披露的 Markdown 日报；默认不覆盖同日文件，`--force` 才重写。
- 这些教程都只使用公开只读数据，不要求账号或密钥；引用复盘统计时应保留日期、样本数、窗口和截断标记，不构成投资建议。

## 平台定位 / Platform

KK资本是覆盖 **涨停复盘、连板梯队、题材生命周期、龙虎榜席位、相对强度 RPS、估值双低、科技热度雷达** 的 A 股复盘数据平台（[keiicapital.cn](https://keiicapital.cn)，1200+ 个交易日归档、5000+ 只个股档案免登录可回看）。本 MCP 服务是它的开放数据层。

KK Capital is an A-share review platform covering limit-up review, ladders, theme lifecycle, dragon-tiger list data, RPS, valuation and tech-radar surfaces. This MCP server is its open data layer.

## 数据面 / What you get

| 工具 Tool | 返回什么 | What it returns |
|---|---|---|
| `list_trade_dates` | 有复盘归档的交易日清单；`include_market_series=true` 可一次返回批量紧凑市场KPI序列 | Recent trading dates with archives; optional compact market-KPI series for bulk scans |
| `get_market_overview` | 单日市场 KPI：涨停/炸板/封板率/连板/最高板 | Market KPI for one day: limit-up, broken, seal rate, lianban count, max board |
| `get_limit_ladder` | 连板天梯：按板位分层（2板+），含涨停原因 | Consecutive limit-up stocks grouped by board height with reasons |
| `get_promotion_rate` | N板次日晋级 N+1 的历史比例，含样本数与全史基线 | Historical N-board to N+1 promotion-rate statistics with sample sizes |
| `get_theme_clusters` | 单日涨停股题材归簇梯队 | Theme clusters of one day's limit-up stocks |
| `get_stock_limit_history` | **单票涨停档案**（2021-10以来总貌；公共层逐次明细先返最近250个归档交易日） | **Limit-up archive for one stock** — all-time summary since 2021-10; public event-level detail capped to the most recent 250 archived trading days |
| `list_theme_lifecycle` | 题材生命周期：前置混沌/试爆/确认/主升/见顶/退潮/真空交接+龙头 | Market themes with lifecycle stage, counts, leaders |

覆盖：2021年10日以来全部交易日的归档总貌，收盘后定版（通常北京时间19:00前后）；公共层免密钥，但批量/逐次明细有上述120/250软边界，响应中的 `detail_truncated`、`market_series_truncated`、`depth_note`、`member_url` 必须如实转述。
Coverage: archive-level coverage starts in **2021-10** and is finalized after market close; keyless public access is real, but bulk/detail depth is softly capped as above, and `detail_truncated`, `market_series_truncated`, `depth_note`, `member_url` fields must be relayed honestly.

## 接入 / Quickstart

### Agent Skill（告诉 agent 如何正确使用这 7 个工具）

这份 skill 不只是工具说明书；它把 MCP 数据包装成四条可复用复盘工作流：

1. **每日涨停复盘**：先定日期，再组合市场KPI、梯队形状、题材归簇和历史晋级率基线。
2. **一进二基线校验**：先看样本数和窗口，再把当日首板供给与历史基线分开表述。
3. **题材轮动/生命周期**：区分题材宽度、阶段、龙头和孤立个股，避免只数涨停家数。
4. **单票涨停履历**：拆分单次涨停事件与连板 streak，并把股票放回同日梯队/题材上下文。

它还内置解释护栏：高度不等于广度、首板厚度不等于新主线、历史晋级率不等于明日概率、归档数据不是实时行情。

Claude Code 2.1.275+ 一条命令安装插件（含 MCP 连接与使用 skill）：

```text
/plugin install kk-stock-mcp --marketplace fod3/kk-stock-mcp
```

通用 Agent 也可用 skills 安装器：

```bash
npx skills add fod3/kk-stock-mcp
```

仓库根部的 `SKILL.md` 会给兼容 Agent 装入工具选择、有效交易日 workflow、统计口径保留与合规措辞；`llms-install.md` 是给 Cline/Cursor 等安装型 Agent 的最短远程配置说明。MCP 端点本身仍需按下文配置。

托管端点还直接暴露 4 个 server-native MCP prompts：`daily_limit_up_review`、`first_second_baseline_check`、`theme_rotation_compare`、`stock_limit_up_pedigree`。支持 prompts 的客户端无需额外安装 skill，也能从 MCP 菜单里选择对应复盘工作流。

### Gemini CLI extension

仓库根部已带 `gemini-extension.json`，可一条命令装入 Gemini CLI：

```bash
gemini extensions install https://github.com/fod3/kk-stock-mcp
```

### Kimi Code / Kimi Work plugin

仓库根部已带原生 `kimi.plugin.json`；Kimi Code CLI 2.10.1 本地实测可安装插件，MCP 状态为 connected / 7 tools。CLI 中安装：

```text
/plugins install https://github.com/fod3/kk-stock-mcp/tree/main
```

Kimi Work 桌面端也可以用内置 Plugin Builder 导入本仓库：在会话输入 `/` 调用 Plugin Builder，或点击插件市场的「Custom plugin」，发送：

```text
请把仓库 https://github.com/fod3/kk-stock-mcp/tree/main 导入并转换成我的个人插件，注册到 Plugins → Personal。
```

生成后在 Plugins → Personal 点 `+` 安装。个人插件导入不等于官方市场上架；官方市场发布仍需在插件详情页申请并通过 Kimi 审核。

### Qwen Code extension

Qwen Code 0.30.3 实测可安装本仓库扩展，并在扩展详情里暴露 `kk-stock` MCP server。安装命令：

```bash
qwen extensions install fod3/kk-stock-mcp:kk-stock-mcp
```

安装后重启 Qwen Code，用 `/mcp` 查看连接状态。仓库使用当前发布的 Agent Plugins 1.1.0 manifest；1.1.0 允许 server-level `extensions`，避免 Qwen/Codex 类客户端把含 OpenAI auth metadata 的 MCP server 整条丢弃。

### Qoder CLI plugin

Qoder CLI 1.1.114 实测：`plugins validate` 识别 1 个 MCP server；远程 ZIP 安装返回 enabled。推荐命令：

```bash
qodercli plugins install https://github.com/fod3/kk-stock-mcp/releases/download/v0.2.0/kk-stock-mcp-qoder-plugin-0.2.0-r2.zip
```

也可以通过 GitHub marketplace 安装：`qodercli plugins marketplace add fod3/kk-stock-mcp && qodercli plugins install kk-stock-mcp@kk-stock-mcp-marketplace`。安装后在交互会话用 `/mcp` 查看连接状态；Qoder 交互运行需要登录 Qoder 账号。

### 方式一 — 远程 streamable-http（推荐 / no install）

支持远程 MCP 的客户端直接填：

```
https://keiicapital.cn/mcp
```

装好后第一句可以这样问 / After installing, ask:

```text
用 KK Capital MCP 总结最新归档交易日的A股涨停复盘。先列有效交易日，再给市场KPI、最高板、连板梯度和主要题材；明确这是历史复盘数据，不提供投资建议。
```

```text
Use the KK Capital MCP to summarize the latest archived trading day's China A-share limit-up review. List valid dates first, then market KPI, highest board, ladder shape and major themes. Treat it as historical review data, not investment advice.
```

ChatGPT Business/Enterprise/Edu（网页版，需 workspace admin/owner 或授权成员）：Plugins → + → Add custom MCP server → public endpoint 填上面的 URL → Authentication 选 none。官方步骤：[Connecting custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)。

通用 JSON（客户端若要求显式 type）：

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

TRAE 轻量版 / 扣子自定义 MCP：

```json
{
  "mcpServers": {
    "KK资本": {
      "url": "https://keiicapital.cn/mcp"
    }
  }
}
```

Cursor 项目级 `.cursor/mcp.json`：

```json
{
  "mcpServers": {
    "kk-stock": {
      "url": "https://keiicapital.cn/mcp"
    }
  }
}
```

Claude Code：

```bash
claude mcp add --transport http kk-stock https://keiicapital.cn/mcp
```

Cline：

```bash
cline mcp add kk-stock https://keiicapital.cn/mcp --transport http --yes
```

轻量 Agent / Lightweight agents：直接 POST JSON-RPC 到 `https://keiicapital.cn/mcp`，请求头 `Accept: application/json`；服务端无状态，不要求接力 session id。

10 秒验证 / 10-second proof：

```bash
curl -s https://keiicapital.cn/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"list_trade_dates","arguments":{"limit":3}}}'
```

### 方式二 — stdio 本地桥（给只支持 stdio 的客户端）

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

本地桥只是转发到 `https://keiicapital.cn/mcp`，不保存数据、不需要密钥。

### 方式三 — pip

```bash
pip install kk-stock-mcp
kk-stock-mcp   # 运行 stdio 服务 / runs stdio server
```

## 可以问你的 AI 什么 / Example questions

- 昨天A股封板率多少？/ What was the limit-up seal rate yesterday in A-shares?
- 给我2026-12-09的连板天梯 / Show me the consecutive limit-up ladder for 2026-12-09
- 最近60个交易日一进二晋级率多少？/ What is the recent 60-session first-to-second-board promotion rate?
- 000536近120个交易日的全部涨停记录 / List every limit-up of stock 000536 in the past 120 days
- 今天什么题材最热？/ Which themes are hottest today?
- 现在哪些题材在主升阶段？/ Which market themes are in the accelerating stage right now?

## 合规 / Compliance

只发布数据事实，零评论零建议。**数据仅供研究参考，不构成投资建议。**
Facts only — counts, dates, streaks, zero commentary. **Data for research only, not investment advice.**

## Citation / 引用与归因

仓库已带机器可读引用元数据：[`CITATION.cff`](CITATION.cff)（GitHub 会生成引用入口）与 [`codemeta.json`](codemeta.json)。引用本软件或公共数据接口时，请署名 **KK资本 / KK Capital** 并链接到中文接入页 `https://keiicapital.cn/mcp-server`；若引用具体复盘结果，还应保留交易日、样本窗口和公共层截断标记。MIT 只覆盖本仓库软件与文档，不授予底层行情/归因数据的再分发权。

## License

MIT
