# KK Capital MCP — China A-share limit-up review data for AI agents

KK Capital MCP is a free, read-only, keyless streamable HTTP MCP server. It gives AI agents structured access to China A-share limit-up review archives since October 2021.

- Hosted endpoint: `https://keiicapital.cn/mcp`
- Human setup guide: <https://keiicapital.cn/en/mcp-server>
- Chinese guide: <https://keiicapital.cn/mcp-server>
- Repository: <https://github.com/fod3/kk-stock-mcp>

![Live keyless MCP JSON-RPC demo](https://raw.githubusercontent.com/fod3/kk-stock-mcp/main/assets/demo-jsonrpc.png)

## Quick install

```bash
# Claude Code
claude mcp add --transport http kk-stock https://keiicapital.cn/mcp

# Cline
cline mcp add kk-stock https://keiicapital.cn/mcp --transport http --yes

# Agent Skill
npx skills add fod3/kk-stock-mcp

# Gemini CLI
gemini extensions install https://github.com/fod3/kk-stock-mcp
```

The README also has one-click links for Cursor, VS Code, and Claude custom connectors. Lightweight agents can POST plain JSON-RPC with `Accept: application/json`; the endpoint is stateless and does not require session-id relay logic.

## Data surface

Seven read-only tools cover:

1. valid archived trading dates
2. daily market KPI: limit-ups, broken limits, consecutive-board count, maximum board height
3. consecutive-board ladders
4. promotion rates with sample counts
5. theme lifecycle stages
6. theme clusters
7. per-stock limit-up archive summaries since October 2021, with public depth caps on compact series and event-level detail

## Machine discovery

- MCP server card: <https://keiicapital.cn/.well-known/mcp/server-card.json>
- Registry server description mirror: <https://keiicapital.cn/server.json>
- RFC 9727 API catalog: <https://keiicapital.cn/.well-known/api-catalog>
- ARD manifest: <https://keiicapital.cn/.well-known/ard.json>
- Agent Skills discovery index: <https://keiicapital.cn/.well-known/agent-skills/index.json>
- Public agent instructions: <https://keiicapital.cn/AGENTS.md>
- agents.txt: <https://keiicapital.cn/agents.txt>
- llms.txt: <https://keiicapital.cn/llms.txt>

Data is historical research material only, not investment advice.
