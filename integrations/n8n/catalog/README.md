# Workflow catalog — supplier quote input validation

## Template: Validate structured supplier quote inputs before comparison

[Download the documented workflow JSON](validate-supplier-quote-inputs.json).

This is a catalog candidate, not an accepted n8n listing. It requires only built-in Manual Trigger, Code and Sticky Note nodes. It contains no credentials, HTTP requests, schedule, webhook or paid operation.

### Suggested catalog description

Prepare normalized supplier quotes for a procurement comparison before sending them to any downstream service. This workflow checks the number of offers, supported currency consistency, recoverable VAT and the presence of structured line arrays. It returns a small readiness report using a fictional USD example.

**Who is it for?** Procurement automation developers, RFQ integrators and agencies that already receive structured quotation data.

**Setup:** Import the JSON into n8n. Open the validation Code node and inspect the fictional input object. Execute the workflow manually. Replace the example with normalized non-confidential test input when ready.

**Expected output:** preflight PASSED, currency USD, two offers, zero network requests and full_actor_validation false. Invalid structural input throws an error. This basic preflight does not certify price arithmetic, completeness, equivalence or a supplier recommendation.

**Requirements:** An existing n8n installation with the built-in Code node. No custom nodes, external services or API credentials are required. Hosting costs are separate.

### Validation record

The original 01-dry-run.json (blob a6c32733c9d422004dd0229edad233dc287c7b3e) was imported and executed in n8n 3.4.1 on 2026-12-10. This annotated variant preserves its executable Code node parameters, connections and settings; the title, canvas positions and four explanatory sticky notes are new. Static checks passed. On 2026-12-10, the exact annotated workflow (blob af914d98053baf3ad1a8e7fde6e0c77725402479) was imported and executed in n8n 3.4.1 with the network disabled. Only the test workflow ID was assigned. All output assertions passed, including PASSED, USD, two offers, zero network requests and full_actor_validation=false. Visual review of the annotated canvas and Creator Hub review remain pending.

For an actual comparison, see the [agency evaluation guide](../../../docs/agency-evaluation.md) and [manual HTTP workflows](../README.md). These are separate from the free preflight and may incur Apify charges. The native connector is still private.

### Submission

The n8n Creator Hub requires a creator account and template review. Read the current submission rules in the portal before uploading. Keep the submitted content educational and disclose any product affiliation. Do not claim marketplace acceptance until confirmed.

- https://creators.n8n.io/dashboard
- https://n8n.io/creators
- https://community.n8n.io/t/about-the-built-with-n8n-category/3411

[Technical workflow pattern: separate preflight, comparison and human review](../../../docs/quote-validation-pattern.md).

## Revised tutorial for creator review

[Supplier quote readiness tutorial](supplier-quote-readiness-tutorial.json) expands the original preflight into seven functional nodes and five documentation notes. It checks each normalized offer against the requested references, quantities and units, flags invalid price fields, and creates a per-supplier correction checklist. The default fictional missing-line scenario produces CORRECTIONS_REQUIRED; selecting clean produces READY_FOR_REVIEW. Neither result certifies a price audit or supplier recommendation. No API credentials, network requests or paid operations. Local JavaScript checks and both actual n8n 3.4.1 offline scenarios passed on 2026-12-10. The revised tutorial was submitted for human review on 2026-12-10; catalog acceptance remains pending.

## Comparison and audit tutorial (candidate 02)

[Guide and workflow](COMPARISON_GUIDE.md) — a manual three-mode workflow with fictional demonstration, cost-approved start and read-only retrieval. Twelve mocked scenarios passed locally; original import and six runtime cases with mocked HTTP responses passed in n8n 3.4.1 on 2026-12-10. Submission is pending the first template's review. Actual authenticated API usage is not validated.

## Procurement decision and reporting (candidate 03)

[Guide and workflow](REPORTING_GUIDE.md) — offline batch review queue, role-based checklists and Markdown management report. Nine local scenarios and the original offline workflow execution passed in n8n 3.4.1 on 2026-12-10. No new comparison or API charge. Not yet submitted to the catalog.
