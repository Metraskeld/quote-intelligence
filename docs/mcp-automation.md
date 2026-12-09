# MCP & automation integration

## MCP

See the [AI agent quickstart](agent-quickstart.md) for a discovery-only connection and explicit `callOptions.maxTotalChargeUsd` guidance for `call-actor`. Include the `runs` and `storage` tools to retrieve results and receipts. 

Use the [official Apify MCP integration](https://docs.apify.com/mcp) in a compatible client with your own account. Discover the Actor using its exact identifier:

`hushed_saddlebag/metraskeld-quote-intelligence`

Use the discovered input schema and [fictional example](../examples/quotes.json). Verify that the client supports spending controls before authorizing a run. If it cannot enforce the intended limit, use the REST integration instead.

Suggested agent instructions:

- Compare only verified structured offers for one purchase request.
- Never invent missing information or silently change amounts.
- Request explicit spending approval before starting a run.
- Start once, preserve the run ID, retrieve the dataset and receipt.
- Inspect completeness, independent audit and business status.
- For PARTIEL, request clarification. For ties, preserve human decision authority.
- Never place an order automatically.

## n8n / Make

Suggested workflow (recipe, not a native Metraskeld connector):

Manual trigger → validated JSON → authenticated HTTP POST with spending cap → persist run ID → poll run status → retrieve dataset and receipt → inspect result → human review.

Use a credential store for your token and disable automatic retries on the start step. A timeout is not permission to submit another run. Review storage permissions and avoid sensitive data in tests.

See [REST API](rest-api.md) for endpoints. This recipe has not been validated end-to-end in n8n or Make in the current release.

## n8n reference workflows

[Importable JSON templates and guide](../integrations/n8n/README.md) — offline preflight, manual paid start disabled by default, and GET-only retrieval for an existing run. Offline logic and structure checked; actual n8n import and end-to-end execution remain unvalidated. Manual approval is not durable idempotency; do not retry an uncertain start.

## Integration Hub

[Integration catalog](../integrations/README.md) — REST, MCP, Python, n8n and [Make HTTP configuration](../integrations/make/README.md), with transparent validation status. The Make recipe passed static checks; it is not an importable blueprint or a tested native connector.
