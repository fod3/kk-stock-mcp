# Security Policy

## Reporting a vulnerability

Please report security vulnerabilities through GitHub private security advisories for this repository. Do not open a public issue for a vulnerability until a fix or mitigation is available.

The hosted MCP endpoint is read-only and keyless. Reports about unintended writes, data exposure beyond the public archive, request-smuggling, authentication confusion, or supply-chain compromise are especially important.

## Scope

In scope:

- `https://keiicapital.cn/mcp` remote MCP behavior
- the stdio bridge package in this repository
- repository manifests and install instructions that could cause clients to connect to an incorrect endpoint

Out of scope:

- market-data accuracy disputes (use a normal GitHub issue)
- denial-of-service reports that require no vulnerability beyond sending ordinary high-volume traffic

We aim to acknowledge valid reports within 72 hours.
