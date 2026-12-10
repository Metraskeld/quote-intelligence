# Metraskeld Integration Hub

Choose the integration that fits your workflow. All paths use the same public Quote Intelligence Actor and its live input schema.

| Integration | Resources | Verified scope |
|---|---|---|
| REST API | [Quickstart](../docs/rest-api.md) | Documented live endpoints; recipe not retested end to end |
| MCP | [Agent quickstart](../docs/agent-quickstart.md) | Live search and Actor details verified; paid execution not retested |
| Python | [Client, tests and guide](python/README.md) | 14 offline unit tests and fictional input preflight passed |
| n8n | [Three JSON workflow templates](n8n/README.md) | 21 offline logic/structure checks; offline template 01 imported and executed in n8n 3.4.1; templates 02/03 and live execution pending |
| Make | [HTTP configuration recipe](make/README.md) | 12 static checks; actual scenario configuration and execution pending |
| LangChain | [Reference adapter](agents/README.md) | Shared offline logic tested; framework runtime pending |
| CrewAI | [Reference adapter](agents/README.md) | Shared offline logic tested; framework runtime pending |
| Agentic payments | [Budget Guard and prepaid-token guide](payments/README.md) | Permission compatibility verified; 15 local tests; live payment pending |

No integration requires a Metraskeld subscription outside Apify. Review current [pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/pricing) and your own platform charges. The documented price is USD 0.05 per eligible verified comparison; additional storage and other platform fees may apply.

Start with fictional structured quotes. Authorize a paid run explicitly, keep its run ID and retrieve that run rather than blindly retrying the start. Never buy automatically. Manual approval is not distributed idempotency.

These are reference resources, not certifications or native marketplace connectors.

[Product](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [Website](https://metraskeld.com/) · [Fictional JSON](../examples/quotes.json)

## n8n procurement starter kit

[Three documented catalog candidates](n8n/catalog/README.md) cover supplier readiness, comparison and review reporting. Readiness and reporting executed offline in n8n 3.4.1; comparison imported and ran six cases with mocked HTTP responses. The first is submitted for human review; no catalog acceptance confirmed. Live authenticated API execution and native connector publication remain pending.

## MCP discovery starter kit

[VS Code and Cursor configuration examples](mcp/README.md) — discovery-only access to the existing Apify MCP server. Inspect Quote Intelligence before authorizing any paid execution. Editor import and authentication remain untested.

## Automation agency evaluation

[Evaluate Metraskeld in a procurement workflow](../docs/agency-evaluation.md) — free offline preflight, reviewed comparison, pilot acceptance criteria and integration contact. The native n8n connector remains a private development candidate; the HTTP reference workflows are available separately.
