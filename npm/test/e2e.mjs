import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import path from "node:path";

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const bin = path.join(root, "bin", "kk-stock-mcp.js");
const child = spawn(process.execPath, [bin], { stdio: ["pipe", "pipe", "pipe"] });
const messages = new Map();
let buffer = "";
let stderr = "";

child.stdout.on("data", (chunk) => {
  buffer += chunk.toString("utf8");
  for (;;) {
    const idx = buffer.indexOf("\n");
    if (idx < 0) break;
    const line = buffer.slice(0, idx).trim();
    buffer = buffer.slice(idx + 1);
    if (!line) continue;
    const message = JSON.parse(line);
    if (Object.prototype.hasOwnProperty.call(message, "id")) messages.set(String(message.id), message);
  }
});
child.stderr.on("data", (chunk) => {
  stderr += chunk.toString("utf8");
});

function send(message) {
  child.stdin.write(`${JSON.stringify(message)}\n`);
}

async function waitFor(id, timeoutMs = 15000) {
  const started = Date.now();
  while (Date.now() - started < timeoutMs) {
    if (messages.has(String(id))) return messages.get(String(id));
    await new Promise((resolve) => setTimeout(resolve, 25));
  }
  throw new Error(`timed out waiting for response id ${id}; stderr=${stderr}`);
}

try {
  send({
    jsonrpc: "2.0",
    id: 1,
    method: "initialize",
    params: {
      protocolVersion: "2025-06-18",
      capabilities: {},
      clientInfo: { name: "kk-stock-mcp-npm-e2e", version: "0.2.0" },
    },
  });
  const init = await waitFor(1);
  assert.equal(init.result.serverInfo.name, "kk-stock-mcp");

  send({ jsonrpc: "2.0", method: "notifications/initialized" });
  send({ jsonrpc: "2.0", id: 2, method: "tools/list", params: {} });
  const tools = await waitFor(2);
  const names = tools.result.tools.map((tool) => tool.name);
  for (const name of [
    "list_trade_dates",
    "get_market_overview",
    "get_limit_ladder",
    "get_stock_limit_history",
    "list_theme_lifecycle",
    "get_promotion_rate",
    "get_theme_clusters",
  ]) {
    assert.ok(names.includes(name), `missing tool ${name}`);
  }

  send({
    jsonrpc: "2.0",
    id: 3,
    method: "tools/call",
    params: { name: "list_trade_dates", arguments: { limit: 3 } },
  });
  const call = await waitFor(3);
  assert.ok(call.result, "tools/call returned no result");
  assert.equal(call.result.isError, false);
  assert.ok(JSON.stringify(call.result).includes("trade_dates"), "call result lacks trade_dates");
  console.log(`ok - node bridge initialize/tools/call passed (${names.length} tools)`);
} finally {
  child.kill();
}
