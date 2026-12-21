#!/usr/bin/env python3
"""Validate public plugin/MCP discovery manifests without third-party dependencies."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REQUIRED_JSON = [
    "server.json",
    "plugin.json",
    "mcp.json",
    ".mcp.json",
    "glama.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/plugin.json",
    ".cursor-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    "gemini-extension.json",
    "kimi.plugin.json",
    ".qoder-plugin/plugin.json",
    "lhm.plugin.json",
    "chatgpt-app-submission.json",
    "npm/package.json",
    "codemeta.json",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}")
    sys.exit(1)


def main() -> None:
    docs = {}
    for rel in REQUIRED_JSON:
        path = ROOT / rel
        if not path.exists():
            fail(f"missing {rel}")
        try:
            docs[rel] = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"invalid JSON in {rel}: {exc}")

    if docs["server.json"].get("name") != "io.github.fod3/kk-stock-mcp":
        fail("server.json name drifted")
    server_description = docs["server.json"].get("description", "")
    if len(server_description) > 100:
        fail("server.json description exceeds Registry 100-character limit")
    if "public depth caps" not in server_description:
        fail("server.json description missing public depth caps disclosure")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for needle in ("最近120行", "最近250个归档交易日", "most recent 120 rows", "most recent 250 archived trading days", "detail_truncated", "market_series_truncated"):
        if needle not in readme:
            fail(f"README missing public-depth disclosure phrase: {needle}")
    if "Full limit-up history of one stock since 2021-10" in readme or "单票全史涨停档案" in readme:
        fail("README reintroduced unqualified full-history wording")
    if docs["plugin.json"].get("$schema") != "https://agent-plugins.org/schemas/1.1.0/plugin.schema.json":
        fail("plugin.json must use Agent Plugins 1.1.0 so MCP server extensions remain valid")
    if docs["mcp.json"].get("$schema") != "https://agent-plugins.org/schemas/1.1.0/mcp.schema.json":
        fail("mcp.json must use Agent Plugins 1.1.0 so MCP server extensions remain valid")
    if docs["mcp.json"]["mcpServers"]["kk-stock"].get("type") != "streamable-http":
        fail("Open Agent Plugins mcp.json must use streamable-http")
    if docs[".mcp.json"]["mcpServers"]["kk-stock"].get("type") != "http":
        fail("Claude-compatible .mcp.json must use http")
    for rel in ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".qoder-plugin/plugin.json", "lhm.plugin.json"):
        if docs[rel].get("version") != docs["server.json"].get("version"):
            fail(f"version drift in {rel}")
        if not docs[rel].get("description"):
            fail(f"missing description in {rel}")
    if docs["lhm.plugin.json"].get("identifier") != "fod3-kk-stock-mcp":
        fail("LobeHub identifier drifted")
    if docs["lhm.plugin.json"].get("cloudEndpoint") != "https://keiicapital.cn/mcp":
        fail("LobeHub cloudEndpoint drifted")
    if len(docs["lhm.plugin.json"].get("tools", [])) != 7:
        fail("LobeHub manifest must expose exactly 7 tools")
    if len(docs["lhm.plugin.json"].get("prompts", [])) != 4:
        fail("LobeHub manifest must expose exactly 4 prompts")
    lhm_tools = {tool.get("name"): tool for tool in docs["lhm.plugin.json"].get("tools", [])}
    list_dates_props = lhm_tools.get("list_trade_dates", {}).get("outputSchema", {}).get("properties", {})
    for key in ("market_series_truncated", "access_tier", "depth_note", "member_url"):
        if key not in list_dates_props:
            fail(f"LobeHub list_trade_dates outputSchema missing public-depth field {key}")
    if "最近120行" not in lhm_tools.get("list_trade_dates", {}).get("description", ""):
        fail("LobeHub list_trade_dates description missing public 120-row boundary")
    stock_props = lhm_tools.get("get_stock_limit_history", {}).get("outputSchema", {}).get("properties", {})
    for key in ("detail_truncated", "requested_window_days", "access_tier", "depth_note", "member_url"):
        if key not in stock_props:
            fail(f"LobeHub get_stock_limit_history outputSchema missing public-depth field {key}")
    stock_desc = lhm_tools.get("get_stock_limit_history", {}).get("description", "")
    if "最近250个归档交易日" not in stock_desc or "member_url" not in stock_desc:
        fail("LobeHub get_stock_limit_history description missing public 250-day/member_url disclosure")
    metadata_texts = [
        ("plugin.json description", docs["plugin.json"].get("description", "")),
        ("plugin.json OpenAI longDescription", docs["plugin.json"]["extensions"]["com.openai"]["interface"].get("longDescription", "")),
        ("plugin.json zh-CN description", docs["plugin.json"]["extensions"]["com.openai"]["publication"]["translations"]["zh-CN"].get("description", "")),
        ("chatgpt app description", docs["chatgpt-app-submission.json"]["app_info"].get("description", "")),
        ("Claude plugin description", docs[".claude-plugin/plugin.json"].get("description", "")),
        ("Claude marketplace description", docs[".claude-plugin/marketplace.json"]["plugins"][0].get("description", "")),
        ("Cursor plugin description", docs[".cursor-plugin/plugin.json"].get("description", "")),
        ("Cursor marketplace description", docs[".cursor-plugin/marketplace.json"]["plugins"][0].get("description", "")),
        ("Codex plugin description", docs[".codex-plugin/plugin.json"].get("description", "")),
        ("Codex longDescription", docs[".codex-plugin/plugin.json"]["interface"].get("longDescription", "")),
        ("Gemini extension description", docs["gemini-extension.json"].get("description", "")),
        ("Kimi longDescription", docs["kimi.plugin.json"]["interface"].get("longDescription", "")),
        ("LobeHub description", docs["lhm.plugin.json"].get("description", "")),
        ("LobeHub zh description", docs["lhm.plugin.json"]["localizations"][0].get("description", "")),
        ("LobeHub zh summary", docs["lhm.plugin.json"]["localizations"][0].get("summary", "")),
        ("Qoder description", docs[".qoder-plugin/plugin.json"].get("description", "")),
        ("npm package description", docs["npm/package.json"].get("description", "")),
    ]
    for label, text in metadata_texts:
        if "per-stock limit-up history" in text or "per-stock history" in text or "单票涨停历史" in text:
            fail(f"{label} reintroduced unqualified per-stock history")
        has_archive_summary = "archive summaries" in text or "档案总貌" in text or "复盘档案" in text or "limit-up review archive" in text
        has_boundary = "public depth caps" in text or "softly capped" in text or "120/250" in text or "深度边界" in text
        if not has_archive_summary or not has_boundary:
            fail(f"{label} missing archive-summary or public-depth-boundary wording")
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    npm_readme = (ROOT / "npm" / "README.md").read_text(encoding="utf-8")
    docs_index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    if "单票涨停历史" in pyproject or "深度边界" not in pyproject:
        fail("pyproject description missing public-depth boundary")
    if "单票涨停历史" in npm_readme or "最近120行" not in npm_readme or "最近250个归档交易日" not in npm_readme:
        fail("npm README missing public-depth boundary")
    if "per-stock limit-up history" in docs_index or "public depth caps" not in docs_index:
        fail("docs/index missing archive-summary/public-depth-cap wording")
    skill = ROOT / "skills" / "kk-stock-mcp" / "SKILL.md"
    if not skill.exists():
        fail("missing skills/kk-stock-mcp/SKILL.md")
    root_skill = ROOT / "SKILL.md"
    if not root_skill.exists():
        fail("missing root SKILL.md")
    skill_text = skill.read_text(encoding="utf-8")
    root_skill_text = root_skill.read_text(encoding="utf-8")
    if skill_text != root_skill_text:
        fail("root SKILL.md and skills/kk-stock-mcp/SKILL.md drifted")
    head = skill_text.split("---", 2)
    if len(head) < 3 or "name: kk-stock-mcp" not in head[1]:
        fail("SKILL.md frontmatter missing matching name")
    if "per-stock limit-up archive summaries" not in head[1] or "public depth caps apply" not in head[1]:
        fail("SKILL.md frontmatter missing archive-summary/public-depth-cap wording")
    if "per-stock limit-up history" in head[1]:
        fail("SKILL.md frontmatter reintroduced unqualified per-stock history")
    for needle in (
        "most recent 120 compact market KPI rows",
        "most recent 250 archived trading days",
        "250 rows and 1500 archived trading days",
        "include_market_series=true",
        "detail_truncated",
        "market_series_truncated",
        "depth_note",
        "member_url",
    ):
        if needle not in skill_text:
            fail(f"SKILL.md missing depth/disclosure phrase: {needle}")
    codemeta = docs["codemeta.json"]
    if codemeta.get("@type") != "SoftwareSourceCode" or codemeta.get("name") != "kk-stock-mcp":
        fail("codemeta.json type/name drifted")
    if codemeta.get("version") != docs["server.json"].get("version"):
        fail("codemeta.json version drifted")
    if codemeta.get("license") != "https://spdx.org/licenses/MIT":
        fail("codemeta.json license drifted")
    if codemeta.get("codeRepository") != "https://github.com/fod3/kk-stock-mcp":
        fail("codemeta.json codeRepository drifted")
    if codemeta.get("identifier") != "https://keiicapital.cn/mcp":
        fail("codemeta.json hosted endpoint identifier drifted")
    codemeta_text = json.dumps(codemeta, ensure_ascii=False)
    for needle in ("archive summaries", "softly capped", "publicDepthBoundary", "does not grant redistribution rights"):
        if needle not in codemeta_text:
            fail(f"codemeta.json missing citation/data-boundary phrase: {needle}")
    citation_path = ROOT / "CITATION.cff"
    if not citation_path.exists():
        fail("missing CITATION.cff")
    citation = citation_path.read_text(encoding="utf-8")
    for needle in (
        "cff-version: 1.2.0",
        "title: \"kk-stock-mcp: KK Capital China A-share Limit-up Review MCP\"",
        "name: KK Capital",
        "version: 0.2.0",
        "license: MIT",
        "repository-code: https://github.com/fod3/kk-stock-mcp",
        "url: https://keiicapital.cn/mcp-server",
        "archive summaries",
        "does not grant redistribution rights",
    ):
        if needle not in citation:
            fail(f"CITATION.cff missing required phrase: {needle}")
    if "per-stock limit-up history" in citation or "CC BY" in citation:
        fail("CITATION.cff reintroduced unqualified history or unintended data-license wording")
    readme_citation = "CITATION.cff" in readme and "codemeta.json" in readme and "不授予底层行情/归因数据的再分发权" in readme
    if not readme_citation:
        fail("README missing machine-citation metadata section")
    print(f"validated {len(REQUIRED_JSON)} JSON manifests plus SKILL.md/CITATION.cff")


if __name__ == "__main__":
    main()
