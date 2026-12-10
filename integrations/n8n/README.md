# n8n — Metraskeld Quote Intelligence reference workflows

Three independent, manual-trigger JSON workflow templates for n8n. No custom nodes, embedded credentials, webhooks, schedules, or automatic purchases. These are reference templates, not a certified native n8n integration.

## Import and configure

1. Download the JSON files below and import them separately using **Import from File** in the n8n editor.
2. Run the offline preflight first. It needs no credentials.
3. For each HTTP Request node in the other two workflows, select your own **Generic Credential Type → Header Auth** credential. Use header name `Authorization`, value `Bearer YOUR_APIFY_TOKEN` (replace the placeholder inside n8n's credential store). Never place a real token in workflow JSON.
4. Review the [live pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/pricing), storage permissions, and your n8n execution-data settings before submitting any private input.

[Official n8n import instructions](https://docs.n8n.io/workflows/export-import/) · [HTTP Request node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/)

## 01 — Offline preflight

[01-dry-run.json](01-dry-run.json)

Run this workflow as imported. The fictional USD example checks purchase-request structure, quote count, supported currency consistency and recoverable VAT. No HTTP nodes are present. This is a basic preflight, not a full validation against the live Actor schema.

## 02 — Start one comparison

[02-start-comparison.json](02-start-comparison.json)

**Disabled by default:** the approval code throws unless its local `approved` value is explicitly changed to true. Review the input and authorize the charge first. The POST uses Apify's `maxTotalChargeUsd=0.05` and `restartOnError=false`. Separate storage and account usage may still be charged. All HTTP retries are disabled.

Execute once only for a deliberate new comparison. Copy the returned run ID into your own private persistent journal, and immediately restore the approval flag to false. Do not retry the workflow, execute the HTTP node in isolation, or start a new run after a timeout or ambiguous result. Instead reconcile Apify run history.

**Important:** this manual approval is not a durable idempotency lock. Repeating an approved execution can create another paid run. The JSON template is not suitable for unattended or concurrent paid starts without a separately designed, persistent deduplication mechanism. Execution-data saving is disabled by default; record the run ID externally before closing the session. For an example with a persistent local journal, see the [Python client](../python/README.md).

## 03 — Retrieve an existing comparison

[03-retrieve-result.json](03-retrieve-result.json)

Paste the confirmed run ID into the Run ID input Code node. This workflow sends GET requests only. It validates the run ID, Actor ID and successful platform status before retrieving the dataset and separate METRASKELD_BILLING_RECEIPT record. If the run is still in progress, check the same ID again later. It does not create, restart, or poll indefinitely.

The final output includes the structured comparison and billing receipt, with human review required and billing settlement unverified. Inspect `agent_result.status`, comparison completeness, independent arithmetic audit and your Apify usage. A successful Actor execution does not necessarily mean a conclusive business decision.

## Validation and limitations

21 offline checks passed on the JavaScript logic and workflow structure, including blocked default approval, currency mismatch, invalid run/storage IDs, unexpected Actor/status, empty dataset, missing receipt, and GET-only retrieval. The exact public 01-dry-run.json workflow (Git blob a6c32733c9d422004dd0229edad233dc287c7b3e) was imported and executed successfully in n8n 3.4.1 on 2026-12-10 in a network-disabled container; only its test workflow ID was assigned. Output confirmed PASSED, USD, two offers, zero network requests and full_actor_validation=false. The 02 and 03 workflows, actual credential binding and live paid execution remain unvalidated in n8n. No paid Actor run was performed for these templates.

Structured quotes only (2–5 offers, one USD/EUR/GBP currency, recoverable VAT). No PDF/OCR ingestion, supplier discovery, currency conversion or automatic purchases.

[Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [REST API guide](../../docs/rest-api.md) · [Agent quickstart](../../docs/agent-quickstart.md)

## Documented catalog candidate

[Supplier quote input validation template](catalog/README.md) — a credential-free annotated version, independently imported and executed successfully in n8n 3.4.1 with the network disabled. Canvas review and creator submission remain pending; not an approved catalog listing.
