# Install KK Capital MCP for an agent

Use the hosted remote server. Do not clone, build, install Python packages, or ask the user for credentials.

## MCP configuration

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

If the client does not have a `type` field for remote servers, configure only:

```json
{
  "mcpServers": {
    "kk-stock": {
      "url": "https://keiicapital.cn/mcp"
    }
  }
}
```

The server is free, read-only, keyless, and publicly reachable. No signup, OAuth, API key, local database, or write permission is required.

## Kimi Code native plugin

If the client is Kimi Code, prefer the repository's native plugin manifest instead of hand-writing MCP JSON:

```text
/plugins install https://github.com/fod3/kk-stock-mcp/tree/main
```

Kimi Code CLI 2.10.1 verified this path as `connected / 7 tools`.

## Qwen Code extension

If the client is Qwen Code, install the repository extension:

```bash
qwen extensions install fod3/kk-stock-mcp:kk-stock-mcp
```

Qwen Code 0.30.3 verified that the installed extension exposes the `kk-stock` MCP server. Restart Qwen Code and inspect `/mcp`.

## Qoder CLI plugin

If the client is Qoder CLI, install the verified plugin ZIP:

```bash
qodercli plugins install https://github.com/fod3/kk-stock-mcp/releases/download/v0.2.0/kk-stock-mcp-qoder-plugin-0.2.0-r2.zip
```

Qoder CLI 1.1.114 validated the plugin as having one MCP server and installed/enabled the remote ZIP successfully. Interactive use requires a Qoder account.

## Verify after configuration

1. List tools. Exactly 7 tools should be available.
2. Call `list_trade_dates` with `limit=3` before date-scoped queries.
3. If the user asks for market KPI or a ladder, choose a date returned by `list_trade_dates` instead of guessing.

## Optional local stdio bridge

Only use this when the client supports stdio but not remote/streamable HTTP:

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

The bridge forwards to the same hosted endpoint and still requires no credentials.
