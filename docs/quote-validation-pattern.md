# A safer pattern for supplier-quote automation

An upstream extraction step is not a purchasing decision. Before a workflow compares supplier offers, separate data-shape validation from price arithmetic, completeness and human review.

## 1. Normalize the input

Use one purchase request, a list of requested references and quantities, and two to five structured offers. Keep supplier identifiers, units, prices and delivery terms as explicit fields. Do not silently convert currencies, match incompatible units or infer missing prices.

For a concrete fictional schema, see [the sample input](../examples/quotes.json).

## 2. Run an offline preflight

Import the [documented n8n workflow](../integrations/n8n/catalog/validate-supplier-quote-inputs.json). Its built-in Code node checks basic input structure, offer count, supported currency consistency and recoverable VAT. No custom node, API token or network request is required.

The expected report is:

```json
{
  "preflight": "PASSED",
  "currency": "USD",
  "offers": 2,
  "network_requests": 0,
  "full_actor_validation": false
}
```

A preflight pass is not a price audit. It does not prove that the quotations cover the requested quantities, that the products are technically equivalent, or that the supplier is trustworthy.

## 3. Treat comparison as a distinct operation

Once the input is reviewed, use a comparison engine that can distinguish a conclusive result from an incomplete comparison and a price tie. Include delivery charges and applicable terms. Preserve the audit evidence for the reviewer.

In Metraskeld, the fictional example contains USD 1,300 and USD 1,170 offers before tax: a potential USD 130 difference if the offers are comparable. This is not a customer outcome. The actual engine is a separate Apify service; see the [REST guide](rest-api.md) for its API and the [agency evaluation guide](agency-evaluation.md) for scope and pricing.

## 4. Separate start from retrieval

A paid start is not a read operation. Store a durable operation identifier and the returned run ID. If the start response is ambiguous, reconcile the platform run history instead of retrying automatically. Retrieve results and billing evidence for that same run.

An approval switch alone is not durable deduplication. Use persistent reservations and concurrency control for production. The [local Budget Guard reference](../integrations/payments/README.md) illustrates this pattern in a single local environment, not a distributed guarantee.

## 5. Retain the human decision

A workflow should present evidence, flag missing items, and route ambiguous or incomplete outcomes to a reviewer. Never convert an uncertain output into an automatic order. Keep credentials server-side, test with fictional data, and review execution-data retention before using real quotations.

This guide is authored by Metraskeld, which provides a paid supplier-quote comparison API. The offline template is free to evaluate; n8n hosting and any separately authorized platform usage are independent costs. The native n8n connector is a private development candidate, not an approved marketplace listing.
