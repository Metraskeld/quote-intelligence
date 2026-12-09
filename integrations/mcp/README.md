# Metraskeld MCP discovery starter kit

Discover the Quote Intelligence Actor directly in your coding assistant before spending anything. These configuration examples connect to **Apify's existing MCP server**, not a separately hosted Metraskeld MCP server. They intentionally expose only Actor discovery and metadata inspection, not execution.

## Install the discovery connection

- VS Code (workspace MCP configuration): merge the server entry from [vscode.mcp.json](vscode.mcp.json) into your project's `.vscode/mcp.json`. Check the [current VS Code configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) for your active harness; other configurations may use different keys.
- Cursor: merge the server entry from [cursor.mcp.json](cursor.mcp.json) into your project's `.cursor/mcp.json`. See [Cursor MCP guide](https://cursor.com/guides/coding-agent-mcp).
- Other remote MCP clients: use the endpoint `https://mcp.apify.com?tools=search-actors,fetch-actor-details` if your client supports it.

Keep existing servers in your configuration. Review the endpoint, approve the connection and sign in with your own Apify account using the client's supported authentication flow if required. Do not paste credentials into chat or commit tokens. These examples contain no credentials.

## Smoke test (no Actor runs)

1. List the MCP tools. Expect search-actors and fetch-actor-details; if any execution tool is exposed, disable it before proceeding with this discovery-only workflow.
2. Search for supplier quote comparison or the exact Actor identifier `hushed_saddlebag/metraskeld-quote-intelligence`.
3. Fetch the exact Actor details. Confirm current price, input schema, limitations, and permission level.
4. Ask the agent to explain which fields from [the fictional example](../../examples/quotes.json) are required. Do not execute anything.

Suggested prompt:

```text
Discover hushed_saddlebag/metraskeld-quote-intelligence on Apify.
Inspect the current input schema, price, and limitations.
Explain whether it fits my structured supplier quote comparison workflow.
Do not start any Actor or authorize spending.
```

## From discovery to a reviewed comparison

See [AI agent quickstart](../../docs/agent-quickstart.md) for a separate explicitly approved execution path, including the event charge cap, run ID and billing receipt. The documented price is USD 0.05 per eligible verified comparison; additional platform charges may apply. Never expose a paid start to an agent without enforceable approval and spending limits. Never retry an uncertain start automatically or purchase without human approval.

Supports 2–5 structured quotes for one purchase request in EUR, USD or GBP (recoverable VAT). No PDF extraction, OCR, FX, supplier discovery, or automatic purchasing.

## Verification and availability

The discovery endpoint and Actor details were previously checked directly over MCP. The two editor configuration examples follow their documented configuration shapes; actual editor import and authentication have not been tested. This kit is a reference integration, not an official editor extension, verified marketplace listing, or independent MCP registry entry.

[Apify MCP documentation](https://docs.apify.com/mcp) · [Actor and live pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [Website](https://metraskeld.com/) · [Integration hub](../README.md)
