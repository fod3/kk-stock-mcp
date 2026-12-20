#!/usr/bin/env python3
"""Generate a verifiable A-share limit-up review Markdown report via KK Capital MCP.

Stdlib-only example. It reads the free public endpoint and never writes trading
instructions. Usage:

    python3 examples/daily_review_bot.py --out-dir reports
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_ENDPOINT = "https://keiicapital.cn/mcp"
SOURCE_LINE = "数据来源：KK资本 keiicapital.cn；数据仅供研究参考，不构成投资建议。"


def call_tool(endpoint: str, name: str, arguments: dict[str, Any] | None = None, timeout: float = 20.0) -> dict[str, Any]:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments or {}},
    }
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(f"MCP endpoint unreachable: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise RuntimeError("MCP endpoint returned non-JSON response") from exc

    if body.get("error"):
        raise RuntimeError(f"JSON-RPC error from {name}: {body['error']}")
    result = body.get("result") or {}
    if result.get("isError"):
        raise RuntimeError(f"tool {name} returned isError=true")

    structured = result.get("structuredContent")
    if isinstance(structured, dict) and structured:
        if structured.get("error"):
            raise RuntimeError(f"tool {name} error: {structured.get('error')} {structured.get('hint') or ''}".strip())
        return structured

    content = result.get("content") or []
    if content and isinstance(content[0], dict) and content[0].get("text"):
        try:
            parsed = json.loads(content[0]["text"])
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"tool {name} returned non-JSON text content") from exc
        if isinstance(parsed, dict):
            if parsed.get("error"):
                raise RuntimeError(f"tool {name} error: {parsed.get('error')} {parsed.get('hint') or ''}".strip())
            return parsed
    raise RuntimeError(f"tool {name} returned no structuredContent")


def fmt(value: Any, suffix: str = "") -> str:
    if value is None or value == "":
        return "—"
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return f"{value}{suffix}"


def stock_line(stock: dict[str, Any]) -> str:
    code = stock.get("code") or "------"
    name = stock.get("name") or "未命名"
    reason = stock.get("reason")
    ident = stock.get("ident")
    parts = []
    if reason:
        parts.append(str(reason))
    if ident is not None:
        parts.append(f"辨识度{fmt(ident)}")
    suffix = f"（{'；'.join(parts)}）" if parts else ""
    return f"- `{code}` {name}{suffix}"


def render_report(
    trade_date: str,
    overview: dict[str, Any],
    ladder: dict[str, Any],
    promotion: dict[str, Any],
    clusters: dict[str, Any],
    lifecycle: dict[str, Any],
    coverage_note: str,
) -> str:
    lines: list[str] = [
        f"# A股涨停复盘日报（{trade_date}）",
        "",
        "> 由 KK资本 MCP 公共只读数据生成；所有数字来自工具返回。归档是收盘定版历史事实，不是实时行情。",
        "",
        "## 市场KPI",
        "",
        "| 指标 | 数值 |",
        "|---|---:|",
        f"| 涨停家数 | {fmt(overview.get('limit_up'))} |",
        f"| 跌停家数 | {fmt(overview.get('limit_down'))} |",
        f"| 炸板家数 | {fmt(overview.get('broken_limit'))} |",
        f"| 封板率 | {fmt(overview.get('seal_rate_pct'), '%')} |",
        f"| 炸板率 | {fmt(overview.get('zhaban_rate_pct'), '%')} |",
        f"| 最高板 | {fmt(overview.get('max_board'))} |",
        f"| 连板家数 | {fmt(overview.get('lianban'))} |",
        "",
        "## 连板梯队",
        "",
    ]

    tiers = ladder.get("tiers") or []
    if not tiers:
        lines.append("当日无2板及以上连板梯队记录。")
    for tier in tiers:
        lines.append(f"### {fmt(tier.get('board'))}板（{fmt(tier.get('count'))}只）")
        lines.append("")
        for stock in tier.get("stocks") or []:
            lines.append(stock_line(stock))
        if tier.get("omitted_count"):
            lines.append(f"- …另省略 {tier.get('omitted_count')} 只；完整数量以工具返回 count 为准")
        lines.append("")

    lines.extend(["## 题材分组", ""])
    cluster_items = clusters.get("clusters") or []
    if not cluster_items:
        lines.append("当日工具未返回题材分组。")
    for item in cluster_items[:10]:
        members = item.get("members") or []
        member_names = "、".join(f"{m.get('name', '')}({m.get('code', '')})" for m in members[:8])
        lines.append(
            f"- **{item.get('theme') or '未命名题材'}**：{fmt(item.get('member_count'))}只，"
            f"最高{fmt(item.get('max_streak'))}板；{member_names or '成员明细未返回'}"
        )
    if clusters.get("omitted_count"):
        lines.append(f"- …另省略 {clusters.get('omitted_count')} 个题材；本报告只列工具返回前段")
    lines.extend(["", "## 一进二基线", ""])

    window = promotion.get("window") or {}
    baseline = promotion.get("all_time_baseline") or {}
    latest = promotion.get("latest_day") or {}
    lines.extend([
        "| 口径 | 样本 | 晋级/比例 |",
        "|---|---:|---:|",
        f"| 近{fmt(promotion.get('lookback_days'))}个归档交易日窗口 | {fmt(window.get('sample'))} | {fmt(window.get('promoted'))} / {fmt(window.get('rate_pct'), '%')} |",
        f"| 全史基线 | {fmt(baseline.get('sample'))} | {fmt(baseline.get('rate_pct'), '%')} |",
        f"| 最新定版日 {latest.get('date_iso') or '—'} | — | {fmt(latest.get('rate_pct'), '%')} |",
        "",
    ])
    notes = [
        f"相对全史基线差值：{fmt(promotion.get('delta_pp_vs_baseline'), '个百分点')}",
        f"近120交易日分位：{fmt(promotion.get('latest_rate_percentile_120d'), '%')}",
        promotion.get("confidence_note"),
        promotion.get("method_note"),
    ]
    for note in [x for x in notes if x]:
        lines.append(f"- {note}")
    lines.extend(["", "## 题材生命周期", "", "| 题材 | 阶段 | 当日数量 | 峰值 | 龙头 |", "|---|---|---:|---:|---|"])
    themes = lifecycle.get("themes") or []
    if not themes:
        lines.append("| — | — | — | — | — |")
    for theme in themes[:12]:
        leader = theme.get("leader") or {}
        leader_text = f"{leader.get('name', '—')}（{fmt(leader.get('board'))}板）" if leader else "—"
        lines.append(
            f"| {theme.get('name') or '—'} | {theme.get('stage') or '—'} | "
            f"{fmt(theme.get('count_today'))} | {fmt(theme.get('peak'))} | {leader_text} |"
        )
    if lifecycle.get("omitted_count"):
        lines.append(f"\n另省略 {lifecycle.get('omitted_count')} 个题材；本报告只列工具返回前段。")

    truncations: list[str] = []
    for label, payload in (("题材分组", clusters), ("题材生命周期", lifecycle)):
        if payload.get("truncated"):
            truncations.append(f"{label}返回truncated={payload.get('truncated')}")
    if (
        clusters.get("total_cluster_count") is not None
        and clusters.get("returned_cluster_count") is not None
        and clusters.get("returned_cluster_count") != clusters.get("total_cluster_count")
    ):
        truncations.append(f"题材分组返回{clusters.get('returned_cluster_count')}/{clusters.get('total_cluster_count')}个")

    lines.extend(["", "## 数据口径与验收", ""])
    lines.extend([
        f"- 交易日：{trade_date}；{coverage_note or '归档自2021年10月起连续覆盖'}。",
        f"- 题材生命周期窗口：{lifecycle.get('window_start') or '—'} 至 {lifecycle.get('window_end') or '—'}；data_asof={lifecycle.get('data_asof') or '—'}。",
        "- 晋级率只陈述历史相关性，不构成任何成因判断或预期承诺。",
    ])
    for item in truncations:
        lines.append(f"- 截断披露：{item}。")
    lines.extend([
        f"- {SOURCE_LINE}",
        "",
    ])
    return "\n".join(lines)


def build_report(endpoint: str, timeout: float, lookback_days: int, lifecycle_days: int) -> tuple[str, str]:
    dates_payload = call_tool(endpoint, "list_trade_dates", {"limit": 1}, timeout)
    trade_dates = dates_payload.get("trade_dates") or []
    if not trade_dates:
        raise RuntimeError("list_trade_dates returned no trade dates")
    latest_date = str(trade_dates[0])
    trade_date = latest_date
    coverage_note = str(dates_payload.get("coverage_note") or "")

    overview = call_tool(endpoint, "get_market_overview", {"date": trade_date}, timeout)
    ladder = call_tool(endpoint, "get_limit_ladder", {"date": trade_date}, timeout)
    promotion = call_tool(endpoint, "get_promotion_rate", {"board_level": 1, "lookback_days": lookback_days}, timeout)
    clusters = call_tool(endpoint, "get_theme_clusters", {"date": trade_date}, timeout)
    lifecycle = call_tool(endpoint, "list_theme_lifecycle", {"days": lifecycle_days}, timeout)
    return trade_date, render_report(trade_date, overview, ladder, promotion, clusters, lifecycle, coverage_note)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a Markdown A-share limit-up review report from KK Capital MCP.")
    parser.add_argument("--endpoint", default=DEFAULT_ENDPOINT, help=f"MCP endpoint, default {DEFAULT_ENDPOINT}")
    parser.add_argument("--out-dir", default="reports", help="Output directory, default reports")
    parser.add_argument("--lookback-days", type=int, default=60, help="Promotion-rate lookback window, default 60")
    parser.add_argument("--lifecycle-days", type=int, default=10, help="Theme lifecycle lookback window, default 10")
    parser.add_argument("--timeout", type=float, default=20.0, help="Per-tool HTTP timeout seconds, default 20")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing report for the same date")
    parser.add_argument("--print-only", action="store_true", help="Print report instead of writing a file")
    args = parser.parse_args(argv)

    try:
        trade_date, report = build_report(
            endpoint=args.endpoint,
            timeout=args.timeout,
            lookback_days=args.lookback_days,
            lifecycle_days=args.lifecycle_days,
        )
    except RuntimeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.print_only:
        print(report)
        return 0

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{trade_date}.md"
    if out_path.exists() and not args.force:
        print(f"exists: {out_path} (use --force to overwrite)")
        return 0
    out_path.write_text(report, encoding="utf-8")
    print(f"wrote: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
