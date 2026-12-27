# 02 · Tool design and MCP integration (18%)

**Estimated time:** 9–12 hours. **Objectives:** D2.1–D2.5.

## What is MCP?
Model Context Protocol lets an AI host connect to servers exposing capabilities in a standard format. Host coordinates the application, MCP clients connect to servers, servers publish tools, resources and prompts. Tools perform actions or computation; resources expose named content; prompts provide reusable interaction templates. Resources may be read via host features rather than automatically offered to every model. MCP is not a database or authorization mechanism.
```mermaid
flowchart LR
    H[Claude Code / custom host] --> C[MCP client]
    C <-->|Protocol messages| S[Local MCP server]
    S --> T[Tool: find training order]
    S --> R[Resource: credit policy]
```
A client-tool in the Messages API is just a schema and code you run. An MCP server offers capabilities through a standardized discovery and invocation protocol; the host integrates tool descriptions and results into the agent loop.

## D2.1 — Design tools that are easy to choose
Model-facing descriptions are a decision surface. Avoid ambiguous names like process_data and handle_data. Give each a purpose, required formats, when to use and when NOT to use, and meaningful results. Use narrow tools where operations have different contracts or risks. A generic dispatch tool may reduce discoverability and explicitly defined permissions.
```json
{"name":"find_training_order","description":"Read a synthetic order by exact O-NNN identifier. Does not change an order or request credit.","input_schema":{"type":"object","properties":{"order_id":{"type":"string"}},"required":["order_id"],"additionalProperties":false}}
```
Don't trust the schema alone. Validate actual arguments and authorization server-side. Test ambiguous requests ("I need my old order and a credit") and inspect which tool was selected.

## D2.2 — Error contract and recovery
Distinguish categories. An MCP tool execution error can set protocol-level `isError: true` with explanatory content. In Messages API tool results use `is_error`. An application can additionally return structured business metadata:
```json
{"ok":false,"errorCategory":"transient","isRetryable":true,"description":"Catalog service temporarily unavailable"}
```
| Type | Example | Response |
|---|---|---|
| Transient | Temporary timeout | Bounded retry with backoff; idempotent actions only |
| Validation | Missing identifier | Repair request or ask user |
| Business | Policy prohibits operation | Explain or escalate |
| Permission | Wrong owner | Deny; no blind retry |
In the example MCP server, expected unknown-order errors are structured application data; a production server may use protocol isError for tool execution failures and an explicit business result for denied outcomes. Don't conflate transport success with business success. Avoid exposing internal stacks or secrets. When specialist retry fails, return attempted query, partial result, category and relevant context to coordinator.

## D2.3 — Scope and tool choice
Provide a specialist only capabilities required for its task. Research needs read-only retrieval, synthesis may need no tools, a mutation agent gets an approved operation. More tools increase ambiguity; remove overlapping ones. For Messages API tool choice, auto lets the model decide; any requires some tool; tool selects a named tool; none prevents calls (where supported). Force the extraction tool when a typed result is expected; don't force an arbitrary action on each turn. Current SDK options distinguish tool availability and approval. Critical sequencing still requires code gates.

## D2.4 — MCP local lab
Open [mcp_server.py](../examples/mcp_server.py). It declares one read-only function and one policy resource; FastMCP maps type hints/docstrings into tool metadata. With optional packages installed:
```bash
cp .mcp.json.example .mcp.json
# Activate your virtual environment, then:
claude
```
Inspect the MCP servers in Claude Code (e.g. /mcp) and approve just the local training server if prompted. Ask "Use learning-catalog to find O-100." Resource discovery may depend on the host UI. A stdio server communicates via stdin/stdout; do not print logs to stdout. Stop the client to end the session. A project .mcp.json may be shared; user-scoped servers are personal, local-scoped project configuration is personal to that project. A remote server needs authentication, network protections and trust review. If credentials are needed, configure variable expansion:
```json
{"mcpServers":{"example":{"type":"http","url":"https://example.invalid/mcp","headers":{"Authorization":"Bearer ${TRAINING_MCP_TOKEN}"}}}}
```
This is intentionally non-working placeholder configuration, not a real endpoint. Don't commit credentials or trust unreviewed MCP servers. Keep multiple servers named distinctly.

## D2.5 — Claude Code built-in tools
Read reads a file, Glob finds paths by patterns, Grep searches content, Edit makes targeted changes, Write creates/replaces content, Bash executes shell commands. Prefer structured built-ins over broad shell commands when possible. Inspect relevant files before editing; use targeted Edit for a small patch, Write for a new file, run a narrow approved test command in Bash. Do not grant unrestricted shell for a read-only review.

## Lab
Write a third local tool `check_training_policy` that returns whether a synthetic amount needs human review; do not add credit execution to an MCP server. Add a boundary description, validate negative amounts, and note whether it is a tool or resource. **Solution:** a computed eligibility decision is a tool; the static text is a resource. For non-negative input, return an explicit boolean and reason. The actual credit gate remains independent in the backend.
