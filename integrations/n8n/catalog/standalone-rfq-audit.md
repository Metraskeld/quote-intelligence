# Free standalone n8n supplier quote audit

[Watch the English step-by-step tutorial (3:59)](https://youtu.be/J_2pp0drocQ). Actual n8n form and report captures, fictional data and synthetic narration.

Download the [workflow JSON](https://raw.githubusercontent.com/Metraskeld/quote-intelligence/main/integrations/n8n/catalog/standalone-rfq-audit.json) and the [fictional CSV](https://raw.githubusercontent.com/Metraskeld/quote-intelligence/main/examples/rfq-audit-demo.csv). No API key, paid API, or external service is needed to run the included demo on your own n8n instance.

## Run the demo
1. Open a new workflow in your trusted n8n instance. Choose **Import JSON** in the workflow menu and select the JSON file.
2. Open **Upload RFQ table or run sample**, use its Test URL and choose **Execute Workflow** (not Execute Step).
3. Select **Demo** and leave the file field empty. Click **Audit quotes**.
4. Open the returned `supplier-quote-review.html` report. It contains two fictional RFQs: a complete comparison with a USD 130 gap and an incomplete offer with a missing requested line and a USD 90 declared-total discrepancy.
5. For **Upload**, use the sample CSV. For an Excel workbook use the same exact headers on worksheet `RFQ` and store all cells as text. Use UTF-8 comma-separated CSV, ISO dates, decimal points, and TRUE/FALSE flags. Request rows omit quote metadata; offer rows repeat quote metadata per offered item.

[Read the exact example and arithmetic](../../../docs/rfq-audit-demo.md).

## Scope and safety
Same-currency USD, EUR or GBP; recoverable VAT; no unmodelled discounts. Maximum configuration limit 2 MiB. No arbitrary spreadsheets, PDF/OCR, source authentication, currency conversion, durable approvals, sending emails or purchasing. Verify original quotations and commercial terms. Configure access control and upstream file size / retention limits before publishing the form. The exported workflow is inactive and has no authentication configured. Test in isolation with fictional data.

The 21-node baseline (14 operational, 7 documentation notes) passed a real isolated n8n 3.4.1 test: demo, CSV, XLSX, HTML download, and rejection of invalid input. The current 22-node export adds only the published video sticky note; its operational nodes and connections are unchanged. Catalog submissions have not been accepted by n8n; this is an independent distribution by Metraskeld, not a catalog listing or endorsement. The Metraskeld Apify API is a separate paid product and is not called by this workflow.

Questions and reproducible non-confidential examples: [GitHub issues](https://github.com/Metraskeld/quote-intelligence/issues).
