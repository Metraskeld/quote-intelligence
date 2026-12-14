# The cheaper supplier is not always the cheaper offer

A reproducible, fictional RFQ audit example from Metraskeld. This is a technical demonstration, not a customer testimonial.

## Case 1: Compare the complete cost

Request: 10 pieces of REF-ALPHA and 5 pieces of REF-BETA.

| Cost (USD, before tax) | Supplier A | Supplier B |
|---|---:|---:|
| REF-ALPHA (10) | 1,000 | 1,080 |
| REF-BETA (5) | 100 | 90 |
| Delivery | 200 | 0 |
| Recalculated total | 1,300 | 1,170 |

Supplier A has the lower unit price on REF-ALPHA. Supplier B has the lower complete comparable price: USD 130 less (10% of A's total), assuming the source data and commercial terms are accurate.

## Case 2: Missing requested line

Remove REF-BETA from Supplier B's offer while leaving its declared total at USD 1,170. Its supplied lines now add to USD 1,080, a discrepancy of USD 90. The quote is incomplete: do not rank the suppliers as if they were equivalent. Ask B for the missing five pieces and confirmation of the total.

## Reproduce the logic

- [Download the fictional CSV](../examples/rfq-audit-demo.csv). It includes both cases.
- [Try the public API demo examples on Apify](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence). The Actor takes structured JSON; the CSV is a separate n8n test fixture, not a supported direct upload to the Actor.
- [Inspect the official MCP listing](https://registry.modelcontextprotocol.io/?q=metraskeld).
- The separate standalone n8n workflow was tested with native form submissions (Demo, CSV, XLSX, rejected invalid input) and submitted for human review on 14 December 2026. Catalog publication is not yet approved.

No API calls are necessary to verify the arithmetic above. The Apify Actor advertises USD 0.05 per eligible comparison; check live pricing and obtain spending approval before running it.

## Feedback wanted

If you build purchasing agents or RFQ automations, tell us: at which step do you verify missing items, quantities and delivery costs before ranking offers? What is the most common reason you cannot compare supplier quotes?

[Share a question or reproducible fictional case](https://github.com/Metraskeld/quote-intelligence/issues/new) or [contact Metraskeld](mailto:founder@metraskeld.com). Do not include real confidential supplier data or credentials.

The current Actor compares 2–5 structured quotes in one supported currency (USD/EUR/GBP), with recoverable VAT. No PDF/OCR, source authentication, currency conversion or automatic purchases. Human approval remains required.
