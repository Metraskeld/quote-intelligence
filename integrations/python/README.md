# Python REST integration — Quote Intelligence

A small reference client for Python 3.10+ using only the standard library. It is not an official Apify SDK or a packaged Metraskeld SDK.

## 1. Try it without spending

Clone the public repository, then from its root:

```sh
python integrations/python/metraskeld_client.py --dry-run examples/quotes.json
python -m unittest discover -s integrations/python -v
```

The dry run performs a basic structural and currency preflight. It makes no network requests and does not guarantee that the input will pass the full Actor validation. The 14 unit tests use mocked API responses.

## 2. Start a real comparison (optional, paid)

Use your own Apify account. Set APIFY_TOKEN through a local secret manager or environment configuration. Never put the token in source code or share it publicly. Review [live pricing](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/pricing) before approving a run.

Choose a private, persistent journal path outside the repository. The following path is a placeholder for a location you control:

```sh
python integrations/python/metraskeld_client.py --journal /private/path/quote-run.json --start examples/quotes.json --approve-up-to-005-usd
```

The start request uses maxTotalChargeUsd=0.05 and restartOnError=false. This limits the run charge according to Apify's API; separate storage access and other account usage may still be charged. Keep the journal. If the POST times out or the journal remains START_UNCERTAIN, reconcile Apify run history before making any new start request.

## 3. Retrieve the result

```sh
python integrations/python/metraskeld_client.py --journal /private/path/quote-run.json --resume
```

Resume only polls the existing run and retrieves its dataset and separate billing receipt. The result is printed to standard output: use a private terminal and avoid sharing logs with sensitive data. This client never orders products or selects an offer for automatic purchase. Review business status, completeness and independent arithmetic audit; confirm billing against Apify usage.

## Limitations

The journal prevents repeated starts using the same path; it is not server-side idempotency or a distributed concurrency lock. Do not delete it or create a new one to bypass an uncertain request. Use a new journal only for a deliberate new comparison.

This reference client has passed offline unit tests and the local fictional USD preflight. A live paid end-to-end run has not yet been performed with this client. It makes no claim of production readiness or settlement verification. It supports the existing structured input contract only (2–5 quotes, same USD/EUR/GBP currency, recoverable VAT).

[REST API guide](../../docs/rest-api.md) · [AI agent quickstart](../../docs/agent-quickstart.md) · [Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence)
