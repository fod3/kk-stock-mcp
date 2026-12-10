"""kk-stock-mcp — stdio bridge for the KK Capital A-share review MCP service.

Exposes the five read-only tools locally over stdio and forwards calls to the
hosted endpoint https://keiicapital.cn/mcp/sse. Facts only, not investment advice.
"""
from __future__ import annotations

import asyncio
import json
from typing import Any

from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.server.fastmcp import FastMCP

REMOTE_SSE = "https://keiicapital.cn/mcp/sse"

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
            async with sse_client(REMOTE_SSE) as (read, write):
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
        "List recent A-share trading dates that have limit-up review archives. "
        "Use this first to pick a valid date for daily_review or ladder. "
        "列出有复盘归档的A股交易日（倒序），是调用其他工具前的导航件。"
        "数据仅供研究参考，不构成投资建议。"
    ),
)
def list_trade_dates(limit: int = 30) -> dict[str, Any]:
    return asyncio.run(_call("list_trade_dates", {"limit": limit}))


@mcp.tool(
    name="daily_review",
    description=(
        "A-share daily limit-up review facts for one trading day: limit-up count, "
        "broken-limit count, seal rate, consecutive-limit (lianban) count, max board height. "
        "A股单日涨停复盘事实：涨停家数/炸板家数/封板率/连板家数/最高板位。"
        "覆盖自2021-10全部交易日。数据仅供研究参考，不构成投资建议。"
    ),
)
def daily_review(date: str = "") -> dict[str, Any]:
    return asyncio.run(_call("daily_review", {"date": date}))


@mcp.tool(
    name="ladder",
    description=(
        "Consecutive limit-up ladder for one trading day: stocks grouped by board height "
        "(2nd consecutive limit-up and above), with names and limit reasons. "
        "A股连板天梯：按板位分层的连板股票清单（2板及以上），含涨停原因。"
        "数据仅供研究参考，不构成投资建议。"
    ),
)
def ladder(date: str = "", max_names_per_tier: int = 8) -> dict[str, Any]:
    return asyncio.run(_call("ladder", {"date": date, "max_names_per_tier": max_names_per_tier}))


@mcp.tool(
    name="stock_limit_history",
    description=(
        "Full limit-up history archive for a single A-share stock by 6-digit code: "
        "every limit-up day with consecutive-streak count and reason, covering 2021-10 to present. "
        "单票全史涨停档案：按6位代码查一只A股自2021-10以来的每次涨停/连板记录与原因——"
        "这是本服务覆盖最深的独家数据面。数据仅供研究参考，不构成投资建议。"
    ),
)
def stock_limit_history(code: str, days: int = 120) -> dict[str, Any]:
    return asyncio.run(_call("stock_limit_history", {"code": code, "days": days}))


@mcp.tool(
    name="theme_lifecycle",
    description=(
        "A-share theme lifecycle stages: for each active market theme, its stage "
        "(emerging/accelerating/divided/topping/fading), today's limit-up count, peak, and leader stock. "
        "A股题材生命周期：各活跃题材的阶段判定（萌发/主升/分歧/见顶/退潮）、当日涨停家数、峰值与龙头。"
        "数据仅供研究参考，不构成投资建议。"
    ),
)
def theme_lifecycle(days: int = 10) -> dict[str, Any]:
    return asyncio.run(_call("theme_lifecycle", {"days": days}))


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
