# Make — Quote Intelligence HTTP integration

This is a manual configuration recipe for Make HTTP v4, not a native connector or importable Make blueprint. No Make account or paid scenario is required to read it.

## Before you start

Use the [fictional USD example](../../examples/quotes.json), [HTTP configuration reference](http-recipe.json) and [live Actor pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/pricing).

In Make, create two separate scenarios with scheduling off. Use HTTP > Make a request (v4). In its API key authentication settings create a keychain that sends the Authorization header with the value Bearer followed by your own Apify token. Store the credential in Make, never in the JSON file or URL. Use JSON response parsing, disable redirects, and stop on HTTP errors. Do not configure automatic retries or incomplete-execution automatic recovery for the paid start. Review Make's execution history and data retention before supplying confidential data.

[Official HTTP module documentation](https://apps.make.com/http) · [Scenario blueprints](https://help.make.com/blueprints)

## Scenario A — start one approved comparison

1. Keep scheduling off; verify two to five structured offers, one shared USD/EUR/GBP currency, recoverable VAT, and the live input schema.
2. Review costs and authorize one new comparison explicitly. Make operations and Apify storage may cost extra.
3. Configure one HTTP POST to:

```text
https://api.apify.com/v2/actors/hushed_saddlebag~metraskeld-quote-intelligence/runs?maxTotalChargeUsd=0.05&restartOnError=false
```

Set JSON body to the content of examples/quotes.json. Use Run once only after approving the expense. Save response data.id to a private persistent journal. If the response is ambiguous or times out, reconcile Apify run history; never repeat the POST automatically. Keep scheduling off. Manual approval does not prevent duplicate manual starts; use durable deduplication before unattended execution.

## Scenario B — retrieve an existing run

Enter the saved run ID (letters, digits, underscore or hyphen only). Use GET:

```text
https://api.apify.com/v2/actor-runs/{RUN_ID}
```

Before proceeding, use a filter requiring data.id to match the supplied run ID, data.actId to equal stsgs7sqvZF9Hj9R1, and data.status to equal SUCCEEDED. Require valid nonempty defaultDatasetId and defaultKeyValueStoreId containing only letters, digits, underscores or hyphens. If still running, check the same ID later; failed runs require investigation, not a new POST.

Map the validated storage IDs into these separate GET modules:

```text
https://api.apify.com/v2/datasets/{DATASET_ID}/items?limit=2
https://api.apify.com/v2/key-value-stores/{STORE_ID}/records/METRASKELD_BILLING_RECEIPT
```

Inspect the dataset: require exactly one result object with agent_result.status and a separate nonempty billing receipt. For CONCLUANT, review comparison completeness and the independent audit; for EX_AEQUO_PRIX, report a tie; for PARTIEL, request clarification. Never purchase automatically. A recorded receipt is not proof of settlement; verify Apify account usage.

## Validation status

The request recipe passed 12 offline static checks for methods, charge cap, approval defaults, Actor ID, status and result-retrieval safeguards. No actual Make scenario import, credential binding or live run has been tested. This is a documented HTTP recipe, not a verified executable blueprint. For an executable reference with a local journal, see [Python](../python/README.md). For importable workflow candidates, see [n8n](../n8n/README.md).

Scope: structured quotes only, no PDF/OCR ingestion, FX, supplier discovery or automatic purchase.

[REST API guide](../../docs/rest-api.md) · [Agent quickstart](../../docs/agent-quickstart.md) · [Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence)
