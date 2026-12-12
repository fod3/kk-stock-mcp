#!/usr/bin/env node
import readline from "node:readline";

const REMOTE_URL = process.env.KK_STOCK_MCP_URL || "https://keiicapital.cn/mcp";
const PROTOCOL_VERSION = "2025-06-18";
const TIMEOUT_MS = 25_000;

let sessionId = "";
let chain = Promise.resolve();

function writeMessage(message) {
  process.stdout.write(`${JSON.stringify(message)}\n`);
}

function errorMessage(id, message, data) {
  const error = { code: -32000, message };
  if (data !== undefined) error.data = data;
  return { jsonrpc: "2.0", id: id ?? null, error };
}

function parseSseMessages(text) {
  const messages = [];
  let dataLines = [];
  const flush = () => {
    if (!dataLines.length) return;
    const raw = dataLines.join("\n");
    dataLines = [];
    try {
      const parsed = JSON.parse(raw);
      if (Array.isArray(parsed)) messages.push(...parsed);
      else messages.push(parsed);
    } catch {
      // Ignore non-JSON SSE keepalive/comment payloads.
    }
  };
  for (const line of text.split(/\r?\n/)) {
    if (line.startsWith("data:")) {
      dataLines.push(line.slice(5).trimStart());
    } else if (line === "") {
      flush();
    }
  }
  flush();
  return messages;
}

function parseResponseMessages(text, contentType) {
  if (!text.trim()) return [];
  if ((contentType || "").includes("text/event-stream")) return parseSseMessages(text);
  const parsed = JSON.parse(text);
  return Array.isArray(parsed) ? parsed : [parsed];
}

async function postToRemote(message) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  const headers = {
    "accept": "application/json, text/event-stream",
    "content-type": "application/json",
    "user-agent": "kk-stock-mcp-node-bridge/0.2.0",
  };
  if (sessionId) {
    headers["mcp-session-id"] = sessionId;
    headers["mcp-protocol-version"] = PROTOCOL_VERSION;
  }
  try {
    const response = await fetch(REMOTE_URL, {
      method: "POST",
      headers,
      body: JSON.stringify(message),
      signal: controller.signal,
    });
    const nextSession = response.headers.get("mcp-session-id");
    if (nextSession) sessionId = nextSession;
    const text = await response.text();
    if (!response.ok) {
      throw new Error(`remote HTTP ${response.status}: ${text.slice(0, 300)}`);
    }
    if (response.status === 202 || !text.trim()) return [];
    return parseResponseMessages(text, response.headers.get("content-type"));
  } finally {
    clearTimeout(timer);
  }
}

async function handleMessage(message) {
  const hasId = Object.prototype.hasOwnProperty.call(message, "id");
  try {
    const responses = await postToRemote(message);
    for (const response of responses) {
      if (response && typeof response === "object") writeMessage(response);
    }
  } catch (error) {
    if (hasId) {
      writeMessage(errorMessage(message.id, "kk-stock remote bridge failed", String(error?.message || error)));
    }
  }
}

function enqueue(message) {
  chain = chain.then(() => handleMessage(message));
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  if (!line.trim()) return;
  try {
    const parsed = JSON.parse(line);
    if (Array.isArray(parsed)) {
      for (const message of parsed) enqueue(message);
    } else {
      enqueue(parsed);
    }
  } catch (error) {
    writeMessage(errorMessage(null, "invalid JSON-RPC input", String(error?.message || error)));
  }
});

process.on("unhandledRejection", (error) => {
  console.error("kk-stock-mcp bridge error:", error);
});
