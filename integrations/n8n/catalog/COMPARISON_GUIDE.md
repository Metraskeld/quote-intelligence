# Compare supplier quotes with Metraskeld and review audit results

**Catalog candidate — not yet submitted or accepted by n8n.**

[Workflow JSON](supplier-quote-comparison-audit.json)

## Overview

Compare normalized supplier quotations through Metraskeld on Apify, with separate manual modes for a fictional report, a cost-approved new run, and retrieval of an existing result. Review business status, the raw audit evidence and a separate billing receipt without automatically ordering or blindly retrying a paid start.

## Setup

1. Import the JSON into an existing n8n instance. Keep the workflow inactive and manual; do not attach a schedule, webhook or AI tool.
2. Open **Choose mode and review cost**. The default `demo` mode uses a simplified fictional response, not a real API comparison or actual price audit.
3. For live operation, configure a Header Auth credential in n8n with header name Authorization and value Bearer followed by your own Apify API token. Assign it to all four HTTP Request nodes. Never put a real token in workflow JSON, Git or a public template. Some n8n configurations may require valid credential bindings even for the demo branch.
4. Review the current [Actor input schema and pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence). Use only normalized, non-confidential test data initially: one request, two to five offers, one USD/EUR/GBP currency, recoverable VAT.
5. In `start` mode, review the exact input and set `approved` to true only for one intended new run, with an empty `existing_run_id`. Run the full workflow manually, never the paid HTTP node in isolation. Save the returned run ID in a durable external record, and immediately reset approval. If the POST outcome is uncertain, reconcile Apify run history; never blindly repeat a paid start.
6. In `retrieve` mode, supply the saved run ID and reset approval to false. The workflow checks Actor identity and successful run status, retrieves a single result and a separate billing receipt, then prepares a review report.

## Cost and security

The start uses a USD 0.05 event-charge cap, restartOnError=false and no node retries. Other platform fees may apply. This is not a persistent idempotency lock: replaying a start, running the HTTP node directly, or executing concurrently can create additional charges. For production, enforce durable deduplication and budget reservations in the surrounding application. A receipt is not evidence of final billing settlement. Review execution-data retention, access control and service privacy before using real quotes.

## Expected report

| Business status | Review action |
| --- | --- |
| CONCLUANT, comparable with valid candidate index | Review the lowest comparable offer |
| EX_AEQUO_PRIX | Review the price tie without selecting a winner |
| PARTIEL | Request clarification without choosing a winner |
| Other or inconsistent status | Review without choosing a winner |

The report preserves the original result, audit field and separate receipt. It always requires human review, never authorizes automatic purchasing, and never claims verified settlement. The simplified demo fixture is explicitly marked FICTIONAL_DEMO and does not establish actual API compatibility.

## Scope and evidence

Metraskeld does not extract PDFs, perform OCR or currency conversion, discover suppliers, certify source authenticity or technical equivalence, or place orders. The API service remains separate from the public workflow.

Twelve mocked workflow scenarios passed locally, including three demonstration statuses, blocked starts, invalid retrieval, an approved simulated start, GET-only retrieval, wrong Actor, incomplete run, empty dataset, missing receipt and replay protection when an existing run ID is present. No actual HTTP calls were made. On 2026-12-10, GitHub Actions run 48519106951 successfully imported the original workflow and executed six n8n scenarios with HTTP nodes replaced by simulated responses, in a network-disabled container. Live credential binding, genuine API response compatibility, and a paid end-to-end execution are not yet verified. Creator Portal submission is pending: the account is limited to one template under review at a time.

[REST API guide](../../../docs/rest-api.md) · [Agency evaluation](../../../docs/agency-evaluation.md) · [Website](https://metraskeld.com/)
