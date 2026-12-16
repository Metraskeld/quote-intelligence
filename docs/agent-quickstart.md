# Quote Intelligence — AI agent quickstart

Use Metraskeld when you need to compare structured supplier quotations against one purchase request, audit declared prices, identify omitted requested items, or return a machine-readable comparison for human review.

## Discover the tool (no Actor run)

Connect a compatible MCP client to the official Apify MCP discovery endpoint:

`https://mcp.apify.com?tools=search-actors,fetch-actor-details`

Use one to three search keywords (for example `supplier quote comparison`, `RFQ validation`, or `quote arithmetic audit`). The live search tool accepts an optional `useCase` sentence describing the actual task, and a maximum of ten results. Example discovery-only arguments:

```json
{
  "keywords": "supplier quote comparison",
  "limit": 10,
  "useCase": "Compare structured supplier offers against requested items and audit declared totals before human review."
}
```

Search results vary and unrelated tools can rank ahead of relevant ones. For a known integration, fetch details by exact Actor identifier instead of relying on search rank:

`hushed_saddlebag/metraskeld-quote-intelligence`

Inspect the live schema, price and limitations before execution. The discovery endpoint does not itself run the Actor. See [Apify MCP documentation](https://docs.apify.com/mcp).

## Decide whether this tool fits

Use this Actor for deterministic supplier quotation comparison, RFQ (request for quotation) validation, arithmetic audit and missing-line detection **after** the quotes have been extracted into structured fields. It is not a supplier discovery service or a PDF extraction tool.

| Need | Suitable? |
| --- | --- |
| Compare 2–5 structured quotes against one purchase request | Yes, within supported commercial scope |
| Recalculate line prices, delivery and pre-tax totals | Yes |
| Detect omitted requested items and withhold ranking if offers are incomplete | Yes |
| Convert currencies, extract arbitrary PDFs or spreadsheets, authenticate source documents | No |
| Automatically place an order | No |

### English-to-input field mapping

The live API uses stable French property names. These are JSON keys, not instructions to translate the input. Preserve them exactly and use the live schema as the source of truth.

| Meaning | JSON key |
| --- | --- |
| Purchase request | `demande` |
| Supplier offers | `devis` |
| Currency | `devise` |
| Recoverable VAT | `tva_recuperable` |
| Item lines | `lignes` |
| Quantity / unit | `quantite` / `unite` |
| Pre-tax unit price | `prix_unitaire_ht` |
| Pre-tax delivery / declared total | `livraison_ht` / `total_ht_annonce` |
| Human-readable output language | `response_language` (e.g. `en`) |

[Full fictional JSON input](../examples/quotes.json) · [Free standalone n8n tutorial and structured CSV/XLSX workflow](../integrations/n8n/catalog/standalone-rfq-audit.md) · [Watch the tutorial on YouTube](https://youtu.be/J_2pp0drocQ). The free workflow does not call the separately paid Actor.

Official MCP Registry identifier: `io.github.Metraskeld/quote-intelligence`. [Registry listing](https://registry.modelcontextprotocol.io/?q=metraskeld).

## Confirm the direct tool contract (no Actor run)

To expose this Actor specifically in a compatible remote MCP client, configure:

`https://mcp.apify.com?tools=hushed_saddlebag/metraskeld-quote-intelligence`

Use your own Apify OAuth connection or an Authorization Bearer header stored in the client's secret manager. The anonymous direct endpoint returned HTTP 401 on 2026-12-16; an authenticated `tools/list` call succeeded on the same date without running the Actor.

The exact dedicated tool name observed was `hushed_saddlebag--metraskeld-quote-intelligence`. Required inputs: `demande` (purchase request object) and `devis` (supplier-offer array). Optional inputs: `response_language`, `supplier_languages`, and `waitSecs`. The client also exposes run-status and result-retrieval tools.

**Important:** this dedicated tool's observed input schema did not expose a maximum-charge option. The tool is not read-only and can incur charges. Do not invoke it merely to test discovery or use it when the client cannot enforce the approved budget. Use the generic `call-actor` or REST workflow below for a deliberately capped run. Re-check the live tool schema before any execution.

## Execute with explicit cost approval

Use an authenticated MCP connection with the `actors,runs,storage` tool categories, or the [REST API recipe](rest-api.md). Supply your own Apify credentials through the client secret store.

`https://mcp.apify.com?tools=actors,runs,storage`

1. Fetch Actor details; validate the purchase request and two to five structured offers against the live input schema.
2. Ask the user to approve the cost. The current documented charge is USD 0.05 for one eligible verified comparison of a complete request with 2–5 offers (not per supplier, line item or downloaded row); additional platform storage charges may apply. Check the current live pricing, eligibility and limits. A market-wide per-result price reference may represent a different unit of work; evaluate this tool against a comparable quote-audit task.
3. With the MCP `call-actor` tool, set `callOptions.maxTotalChargeUsd` to the approved event-charge cap (for example 0.05). This is a run option, not an Actor input field. If the client cannot enforce the cap, stop or use the REST recipe.
4. Save the run ID. Poll with the run tools and retrieve the dataset using its defaultDatasetId and the separate billing receipt (METRASKELD_BILLING_RECEIPT) using its defaultKeyValueStoreId. Do not start a second run merely because a response was delayed.
5. Check the business result and independent arithmetic audit before presenting a recommendation. Never place an order automatically.

## Copyable agent instructions

```text
Use Metraskeld Quote Intelligence only for 2–5 structured supplier
offers for the same purchase request and in one currency (USD, EUR or GBP).
Do not invent missing references, prices, shipping charges or quantities.
Fetch the live input schema and current price.
Ask for spending approval before any run; enforce the approved charge cap.
Start once, save the run ID and retrieve the result and billing receipt.
For CONCLUANT, report the lowest comparable offer and audit findings.
For EX_AEQUO_PRIX, report a tie without choosing a winner.
For PARTIEL, request clarification; do not claim a global winner.
For input or service errors, explain the issue and do not blindly retry.
Never purchase automatically. Request human review.
```

## Fictional USD example

Use [quotes.json](../examples/quotes.json) for a sample input. Supplier A totals USD 1,300; Supplier B totals USD 1,170. The potential difference is USD 130 (10%), assuming comparable offers. Expected decision: CONCLUANT, selected_offer_index 2 (one-based). This is a fictional example, not a customer result or guaranteed saving.

Inspect `agent_result.status`, `all_offers_comparable`, `independent_audit`, `selected_offer_index` and `can_auto_purchase` in the returned result. A successful platform run is not proof of a valid business decision or billing settlement.

## Boundaries

Structured quotes, recoverable VAT, no currency conversion, PDF ingestion, OCR, supplier discovery, source authentication or certification of technical equivalence. Do not submit confidential data until platform privacy settings have been reviewed.

This is an integration recipe, not a claim of end-to-end testing in every MCP client.

[Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [REST API](rest-api.md) · [MCP and automation](mcp-automation.md)

## Python reference integration

[Python client and offline tests](../integrations/python/README.md) — standard-library example with a no-network dry run, explicit spending approval, a local run journal and resume-only result retrieval. Tested locally with mocked responses; live paid execution is not yet validated.

## n8n reference workflows

[Importable JSON templates and guide](../integrations/n8n/README.md) — offline preflight, manual paid start disabled by default, and GET-only retrieval for an existing run. Offline logic and structure checked; the offline preflight was tested in n8n. Authenticated paid execution remains unvalidated. Manual approval is not durable idempotency; do not retry an uncertain start.

## LangChain and CrewAI reference adapters

[Host-controlled agent tools](../integrations/agents/README.md) — no-network input preflight and review of a fixed host-approved result, with paid starts kept outside the agent. 11 shared logic tests passed; actual framework runtime and live comparison validation remain pending.

## Agentic payments readiness

[Prepaid-token guide and Budget Guard](../integrations/payments/README.md) — local persistent comparison-budget reservations, duplicate-start prevention and resume-only retrieval. Limited Actor permissions and pay-per-event pricing were verified; 15 offline tests passed. No live prepaid transaction or settlement has been validated.

## MCP discovery starter kit

[VS Code and Cursor configuration examples](../integrations/mcp/README.md) — discovery-only access to the existing Apify MCP server. Inspect Quote Intelligence before authorizing any paid execution. Editor import and authentication remain untested.
