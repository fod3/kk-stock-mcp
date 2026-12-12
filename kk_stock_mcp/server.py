"""kk-stock-mcp — stdio bridge for the KK Capital A-share review MCP service.

Exposes the seven read-only tools locally over stdio and forwards calls to the
hosted streamable-http endpoint https://keiicapital.cn/mcp. Facts only, not
investment advice.
"""
from __future__ import annotations

import asyncio
import json
from typing import Any

from mcp import ClientSession
from mcp.server.fastmcp import FastMCP

try:  # Current Python SDK spelling
    from mcp.client.streamable_http import streamable_http_client
except ImportError:  # Older SDK spelling kept for compatibility
    from mcp.client.streamable_http import streamablehttp_client as streamable_http_client

REMOTE_URL = "https://keiicapital.cn/mcp"

mcp = FastMCP(
    "kk-stock-mcp",
    instructions=(
        "KK Capital A-share limit-up review data (bridge). Facts only; not investment advice. "
        "A股涨停复盘数据桥。数据仅供研究参考，不构成投资建议。"
    ),
)

_TIMEOUT = 25


async def _call(tool: str, args: dict[str, Any]) -> dict[str, Any]:
    try:

        async def _run() -> dict[str, Any]:
            async with streamable_http_client(REMOTE_URL) as streams:
                read, write = streams[0], streams[1]
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    result = await session.call_tool(tool, args)
                    text = result.content[0].text if result.content else "{}"
                    try:
                        return json.loads(text)
                    except (ValueError, TypeError):
                        return {"raw": text}

        return await asyncio.wait_for(_run(), timeout=_TIMEOUT)
    except Exception as exc:  # noqa: BLE001 — 桥必须把远端错误变成可读输出而不是死进程
        return {
            "error": f"remote call failed: {type(exc).__name__} {exc}",
            "hint": "check network access to keiicapital.cn / 检查到 keiicapital.cn 的网络",
            "disclaimer": "数据仅供研究参考，不构成投资建议。",
        }


@mcp.tool(
    name="list_trade_dates",
    description=(
        "List recent A-share trading dates that have finalized limit-up review archives. "
        "Use this first before date-scoped tools. 列出有复盘归档的A股交易日（倒序）。"
        "数据仅供研究参考，不构成投资建议。"
    ),
)
async def list_trade_dates(limit: int = 30) -> dict[str, Any]:
    return await _call("list_trade_dates", {"limit": limit})


@mcp.tool(
    name="get_market_overview",
    description=(
        "Market-level A-share limit-up review facts for one trading day: limit-up count, "
        "broken-limit count, seal rate, consecutive-limit count, max board height. "
        "A股单日市场级涨停复盘事实。数据仅供研究参考，不构成投资建议。"
    ),
)
async def get_market_overview(date: str = "") -> dict[str, Any]:
    return await _call("get_market_overview", {"date": date})


@mcp.tool(
    name="get_limit_ladder",
    description=(
        "Consecutive limit-up ladder for one trading day: stocks grouped by board height "
        "with code/name/streak/reason. A股连板天梯。数据仅供研究参考，不构成投资建议。"
    ),
)
async def get_limit_ladder(date: str = "", max_names_per_tier: int = 8) -> dict[str, Any]:
    return await _call("get_limit_ladder", {"date": date, "max_names_per_tier": max_names_per_tier})


@mcp.tool(
    name="get_promotion_rate",
    description=(
        "Historical promotion-rate statistics for A-share consecutive limit-up stocks: "
        "the ratio of N-board stocks reaching N+1 on the next trading session, with sample counts. "
        "A股连板晋级率统计。数据仅供研究参考，不构成投资建议。"
    ),
)
async def get_promotion_rate(board_level: int = 1, lookback_days: int = 60) -> dict[str, Any]:
    return await _call("get_promotion_rate", {"board_level": board_level, "lookback_days": lookback_days})


@mcp.tool(
    name="get_theme_clusters",
    description=(
        "Theme clusters of limit-up stocks for one trading day, grouped by primary driving theme "
        "and ranked by member count. A股单日涨停题材归簇梯队。数据仅供研究参考，不构成投资建议。"
    ),
)
async def get_theme_clusters(date: str = "", max_clusters: int = 12) -> dict[str, Any]:
    return await _call("get_theme_clusters", {"date": date, "max_clusters": max_clusters})


@mcp.tool(
    name="get_stock_limit_history",
    description=(
        "Full limit-up history archive for a single A-share stock by 6-digit code: every limit-up day "
        "with consecutive-streak count and reason since 2021-10. 单票全史涨停档案。"
        "数据仅供研究参考，不构成投资建议。"
    ),
)
async def get_stock_limit_history(code: str, days: int = 120) -> dict[str, Any]:
    return await _call("get_stock_limit_history", {"code": code, "days": days})


@mcp.tool(
    name="list_theme_lifecycle",
    description=(
        "A-share theme lifecycle stages: active themes with stage, member counts, peak, and leader stock. "
        "A股题材生命周期。数据仅供研究参考，不构成投资建议。"
    ),
)
async def list_theme_lifecycle(days: int = 10) -> dict[str, Any]:
    return await _call("list_theme_lifecycle", {"days": days})


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
