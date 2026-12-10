# Evaluate Metraskeld in your procurement automation

For automation agencies, procurement software teams and AI-agent developers. Evaluate the existing Apify service independently of the native n8n connector, which is still a private development candidate.

## 1. Check fit before integrating

Metraskeld compares 2–5 structured supplier offers against one purchase request. It checks declared arithmetic and completeness and identifies comparable offers in USD, EUR or GBP with recoverable VAT.

Best fit: an existing document extraction, RFQ or ERP workflow that can provide normalized line items, quantities, units, prices and a requested-items list. No PDF extraction, OCR, supplier discovery, FX conversion, source authenticity verification or automatic purchasing.

## 2. Try the free offline example

No Metraskeld account or Apify token is needed for this structural preflight in an existing n8n instance. Your n8n hosting costs are separate.

- Download [01-dry-run.json](../integrations/n8n/01-dry-run.json) and import it into n8n.
- Run the manual workflow with the included fictional data.
- Expected output: `preflight: PASSED`, `currency: USD`, `offers: 2`, `network_requests: 0`, `full_actor_validation: false`.

This checks the shape of the input only; it is not the paid comparison engine. See the [n8n guide](../integrations/n8n/README.md) for its exact validation status.

## 3. Plan one reviewed comparison

Use the [fictional quote input](../examples/quotes.json) and [REST API quickstart](rest-api.md), or the [manual n8n reference workflows](../integrations/n8n/README.md).

The documented event price is USD 0.05 per eligible verified comparison, including verified ties; check [live pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/pricing) and other Apify account fees. Authorize one comparison explicitly and persist its run ID. A timeout is not permission to retry; reconcile run history. The supplied manual workflows are not durable deduplication mechanisms.

Expected fictional comparison: USD 1,300 vs USD 1,170 before tax, with USD 130 potential savings if offers are comparable. This is a demonstration, not a measured customer saving or guarantee.

## 4. Evaluate business outcomes

| Test | Review criterion |
| --- | --- |
| Complete comparable offers | Correct arithmetic and lowest comparable price |
| Missing requested item | Missing line identified; no unsupported winner |
| Equal comparable totals | Tie reported; no arbitrary winner |
| Ambiguous start | Existing run history reconciled; no blind retry |
| Human review | Decision status, audit, completeness and receipt checked independently |

Inspect `agent_result.status`, `all_offers_comparable`, `independent_audit` and `can_auto_purchase`. Run success does not prove a conclusive business decision or billing settlement.

## 5. Design a small pilot

Use fictional or de-identified quotes first. Agree on a normalization mapping, expected results, review responsibility, budget, retention and acceptance criteria before any production data or unattended execution. For persistent local budget reservations see the [Budget Guard](../integrations/payments/README.md); distributed production idempotency remains your integration responsibility.

The native n8n connector is being developed separately; it is not currently a verified marketplace integration or publicly installable npm package. Existing HTTP workflows and reference integrations are available today.

Questions about a procurement integration? Contact [founder@metraskeld.com](mailto:founder@metraskeld.com) with your use case, approximate comparison volume, supported currencies and source-data format. Do not send confidential quotations, credentials or customer personal data in the first message.

[Integration hub](../integrations/README.md) · [Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [Website](https://metraskeld.com/)
