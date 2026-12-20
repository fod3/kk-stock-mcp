---
name: kk-stock-mcp
description: Query KK Capital's free read-only China A-share market-data MCP for daily market KPI, consecutive-board ladders, promotion-rate baselines, theme lifecycle, and per-stock limit-up archive summaries; public depth caps apply. Use when the user asks for A股涨停复盘, 连板天梯, 一进二/晋级率校验, 题材轮动/生命周期, 龙头涨停履历, or a factual daily limit-up review workflow. Do NOT use for realtime quotes, intraday trading advice, buy/sell recommendations, or non-A-share markets.
license: MIT
---

# KK Stock MCP

Use this skill to produce disciplined, factual China A-share limit-up review analysis through KK Capital's hosted read-only MCP endpoint. The skill's value is the workflow: it tells the agent how to combine the tools, which comparisons matter, and which interpretations are invalid.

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

No signup, API key, or authentication is required for the public layer. The endpoint is read-only. Public-layer depth is capped at the most recent 120 compact market KPI rows and event-level stock detail for the most recent 250 archived trading days. Members may optionally use a Bearer data key to extend those windows to 250 rows and 1500 archived trading days, but never require users to provide one for ordinary public-layer queries.

## Tool map

- `list_trade_dates`: trading dates with finalized review archives. Set `include_market_series=true` when scanning many days; it returns compact market KPI rows in one call instead of requiring one `get_market_overview` call per day.
- `get_market_overview`: market KPI for one day — limit-up count, broken-limit count, seal rate, consecutive-board count, highest board.
- `get_limit_ladder`: one day's consecutive-board ladder grouped by board height, with limit-up reasons.
- `get_promotion_rate`: historical promotion-rate statistics from N board to N+1 board, with sample size and baseline.
- `get_theme_clusters`: one day's limit-up stocks grouped into primary theme clusters.
- `list_theme_lifecycle`: active themes with lifecycle stage, member counts, peaks, and leaders.
- `get_stock_limit_history`: one stock's limit-up archive, with all-time summary since 2021-10 plus event details inside the effective returned window.

## Non-negotiable data discipline

1. For date-scoped questions, call `list_trade_dates` first unless the user supplied a date you know has an archive. `get_market_overview`, `get_limit_ladder`, and `get_theme_clusters` error on dates without finalized archives.
2. Empty `date` means the latest finalized trading day, not today's intraday state. Never present archived data as realtime market data. For multi-day market breadth scans, prefer `list_trade_dates` with `include_market_series=true`; use single-day `get_market_overview` calls only when full single-day fields such as `limit_down` are needed.
3. Preserve the exact trade date, lookback window, board level, sample size, and timezone when reporting statistics.
4. If the user asks about today before the archive is finalized, say that only finalized data is available and use the latest archived day instead of guessing.
5. If a tool returns an error object or hint, choose a valid archived date; do not fill gaps with inference.
6. If a response contains `detail_truncated`, `market_series_truncated`, `depth_note`, `requested_window_days`, or `member_url`, disclose the effective window and those fields honestly. Never describe a softly truncated detail window as complete event-level history since 2021-10.
7. Do not recommend buying, selling, position sizing, or price targets. For trading-advice requests, provide only factual data and state: 数据仅供研究参考，不构成投资建议。

## Workflow A — daily limit-up review brief

Use this when the user asks for 今日复盘, 昨日涨停复盘, market sentiment, or a daily factual summary.

1. Resolve the target date with `list_trade_dates`.
2. Call `get_market_overview` for that date. Extract:
   - 涨停家数 and 炸板家数 for breadth/friction;
   - 封板率 for completion quality;
   - 连板家数 and 最高板位 for height.
3. Call `get_limit_ladder` for the same date. Do not just repeat names; compare the shape:
   - Is height concentrated in one isolated high-board stock or spread across multiple board levels?
   - Are lower levels thick enough to supply future candidates?
   - Which stocks are new entrants versus continuing streaks?
4. Call `get_theme_clusters` to explain where the breadth is concentrated. Separate the largest cluster from isolated one-stock themes.
5. Optionally call `get_promotion_rate` for the relevant board level to compare the current ladder with the historical baseline. Always include window and sample size.
6. Answer in this order: direct conclusion → market KPI → ladder shape → theme structure → what cannot be concluded.

Suggested Chinese output skeleton:

```text
截至{date}收盘定版：涨停{x}家、炸板{y}家、封板率{z}%，连板{n}家，最高板位{h}。
结构上，{一句话说明高度是集中还是扩散}。
题材上，{最大题材/集群}贡献最明显；{孤立/低位现象}。
对照历史，{board}到{board+1}在{window}窗口样本{sample}次中的晋级率为{rate}，这只能作为历史基线，不代表明日概率。
以上不构成投资建议。
```

## Workflow B — first-board to second-board reality check

Use this when the user asks whether yesterday's first boards can continue, 一进二成功率, or whether a theme is becoming a main line.

1. Call `get_promotion_rate` for one-board to two-board over the requested or a clearly stated lookback window.
2. Report the sample size before the rate. Small samples must be called unstable.
3. Call `get_limit_ladder` for the latest finalized day to see how many first-board stocks actually entered the two-board layer.
4. Call `get_theme_clusters` and/or `list_theme_lifecycle` to distinguish:
   - one broad theme producing many candidates;
   - scattered individual stocks with no shared theme;
   - a theme that has many first boards but no continuing leader.
5. Never convert a historical promotion rate into a prediction. Phrase it as a baseline: “历史窗口内发生过多少次”，not “明天会/不会”。

## Workflow C — theme rotation and lifecycle comparison

Use this when the user asks which theme is strongest, whether a theme is rising/fading, or how themes rotated across days.

1. Call `list_theme_lifecycle` for the recent window.
2. Compare lifecycle stage, member count, peak, and leader; do not rank by member count alone.
3. For the specific target date, call `get_theme_clusters` to verify whether the theme is still producing limit-up stocks.
4. If the user names a leader stock, call `get_stock_limit_history` to check whether it is a first-time mover, a repeat leader, or a stock with prior failed streaks.
5. State what evidence is missing: archived limit-up data cannot measure intraday capital flow, turnover quality, or tomorrow's continuation.

## Workflow D — single-stock limit-up pedigree

Use this when the user asks about a stock's 涨停基因, prior limit-ups, streak history, or whether it is a repeat leader.

1. Call `get_stock_limit_history` with the exact six-digit code and first compare `requested_window_days` with `window_days`.
2. Separate individual limit-up events from consecutive-board streaks.
3. Report the date, board height when available, and stated limit-up reason; do not invent a reason missing from the data.
4. If `detail_truncated` is present, say exactly which detail window was returned and preserve `member_url` as the deeper-data path instead of implying the events are complete.
5. If the user asks why it moved today, use the archived reason as the factual answer and label any broader interpretation as inference.
6. Put the stock back into market context only when needed: same-day ladder via `get_limit_ladder`, same-day theme structure via `get_theme_clusters`.

## Interpretation guardrails

- 最高板位 alone does not prove broad market strength; it can be one isolated high-board stock.
- 涨停家数 rising does not prove high-quality completion if 炸板家数 also rises and 封板率 weakens.
- A thick first-board layer is only candidate supply, not proof of a new main line.
- A theme cluster is a grouping of that day's primary limit-up drivers, not a complete industry classification.
- Historical promotion rates are descriptive statistics, not probabilities for a specific stock or the next trading day.
- Archived reasons are factual labels in the archive, not a complete causal explanation.

## Answer style

- Lead with the direct factual answer, then the evidence fields.
- Keep Chinese market terms precise: 涨停, 炸板, 封板率, 连板, 一进二, 晋级率, 题材生命周期.
- Prefer comparisons over raw dumps: breadth vs friction, height vs thickness, theme concentration vs dispersion, current count vs historical baseline.
- Mention when evidence is insufficient. A correct “数据不能证明” answer is better than a confident narrative.

## Source and attribution

Data source: KK Capital（keiicapital.cn）A股涨停复盘工作台. Archives start in 2021-10 and are finalized after market close, normally around 19:00 Asia/Shanghai. When reusing the data in public output, attribute it as「KK资本 keiicapital.cn」.
