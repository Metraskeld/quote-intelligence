<div align="center">
<img src="https://metraskeld.com/brand-icon.png" width="88" alt="Metraskeld logo" />

# Quote Intelligence

**Supplier quote comparison & arithmetic audit for AI agents**

[Try on Apify](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence) · [Developer guide](https://metraskeld.com/developers) · [Metraskeld](https://github.com/Metraskeld)

</div>

## Why use it?

Compare 2–5 structured supplier offers against a purchase request. Detect missing lines, audit declared totals and return machine-readable decision guidance instead of guessing. Keep human approval in the loop.

[Reproduce two RFQ audit cases and share feedback](docs/rfq-audit-demo.md) — fictional CSV, transparent arithmetic and a missing-line example.

**Fictional demo:** USD 1,300 vs USD 1,170 before tax → USD 130 potential savings (10%), assuming comparable offers. Not a customer case or guaranteed saving.

| Scenario | Expected result |
| --- | --- |
| [Complete offers](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/examples/compare-supplier-quotes) | CONCLUANT |
| [Missing item](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/examples/detect-missing-quote-items) | PARTIEL |
| [Equal totals](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/examples/compare-equal-price-quotes) | EX_AEQUO_PRIX |

## n8n procurement workflow starter kit

Import the three documented JSON workflows using built-in n8n nodes. Start with fictional data, then evaluate the separately priced API only after explicit cost approval.

| Stage | Workflow | Validation |
| --- | --- | --- |
| 1. Prepare | [Supplier quote readiness](integrations/n8n/catalog/supplier-quote-readiness-tutorial.json) | Two fictional scenarios executed in n8n 3.4.1; initial catalog submission needs changes |
| 2. Compare | [Comparison and audit](integrations/n8n/catalog/supplier-quote-comparison-audit.json) | Original import and six mocked-HTTP cases passed in n8n 3.4.1; authenticated execution not verified |
| 3. Review | [Procurement decision and reporting](integrations/n8n/catalog/procurement-decision-reporting.json) | Nine local checks and offline default workflow execution passed in n8n 3.4.1 |

[Workflow guides and limitations](integrations/n8n/catalog/README.md) · [Agency evaluation](docs/agency-evaluation.md)

Templates are available on GitHub, not yet approved listings in the n8n catalog. The separate expanded CSV/XLSX RFQ audit workflow was not accepted by the n8n catalog. [Download the independently distributed free standalone workflow and setup guide](integrations/n8n/catalog/standalone-rfq-audit.md), tested with Demo, CSV and XLSX in an isolated n8n 3.4.1 instance. The native connector is a separate private candidate. The templates do not authorize purchases, provide durable distributed deduplication or certify billing settlement.

## Initial agent-integration pilot (unpaid evaluation)

We are seeking one existing AI-agent or procurement automation workflow that already extracts supplier quotations into structured line items. The evaluation uses fictional examples, without starting an Actor or transferring funds. [Evaluation guide](docs/agency-evaluation.md) · [Example input](examples/quotes.json) · [Contact founder@metraskeld.com](mailto:founder@metraskeld.com).

Please share only the use case, approximate monthly comparison volume, input format, currency and agent framework. Do not send confidential quotations or credentials. The intended price is USD 0.05 per eligible comparison (2–5 offers); an interest expression creates no financial commitment. A private hosted x402 Base Sepolia test-token settlement and exact-request replay were verified. The limited Base mainnet x402 endpoint is now technically enabled and Coinbase's Agentic Market validator returned `valid: true` and `simulation.outcome: accepted` on 2026-12-17. This Coinbase validator result is not a real settlement, confirmed Agentic Market listing or customer result.

### Base mainnet x402 pilot

- Resource: `POST https://agent-commerce-private.onrender.com/v1/quote-audit` (`application/json`, [exact fictional x402 request body](examples/x402-request.json)).
- Exact price: 0.05 USDC per eligible completed comparison, Base `eip155:8453`. Inspect the unsigned HTTP 402 response before authorizing payment. Coinbase's validator tests technical readiness, not a customer's purchase.
- Contact [founder@metraskeld.com](mailto:founder@metraskeld.com) before a paid pilot; use fictional or de-identified quotes, not confidential or personal data. Obtain explicit budget approval. The production pilot can reserve at most ten payment authorizations, including failed/uncertain reservations; capacity is limited and free hosting can have cold starts.
- A signed x402 v2 request requires a private `Idempotency-Key` consisting of 64 lowercase hex characters (32 random bytes), plus `Payment-Signature`. Preserve the exact signed payload, idempotency key and request body securely before sending once. An uncertain reply is not permission to re-sign or retry with a new key. Check `Payment-Response` and audit result; do not make automated purchases.
- No external mainnet settlement has yet been verified. Agentic Market indexing requires a first successfully settled paid call through CDP; marketplace compatibility beyond the validated challenge, including custom retry-header handling, is not independently verified.

## AI agent discovery

- [Agent Tools x402 directory](https://agent-tools.cloud/services/agent-commerce-private-onrender-com-sub4272): public listing independently read back on 2026-12-17; no paid settlement verified.
- [Agent Control](https://agent-control.net/directory): free public discovery listing `agent_85927b710d419533069cb720` verified on 2026-12-17.
- PayAPI Market: submission received, independently funded paid verification pending. No new spending by Metraskeld, no customer purchase established.

[Machine-readable service descriptor (JSON)](agent-capabilities.json) — capabilities, supported input, current Apify discovery and execution contract, cost-approval requirements and verified payment-channel status. This is a Metraskeld-specific informational descriptor, not a standardized A2A Agent Card or proof of a live x402 endpoint.

**Official MCP Registry:** [Find Metraskeld Quote Intelligence](https://registry.modelcontextprotocol.io/?q=metraskeld) — `io.github.Metraskeld/quote-intelligence`, version 1.0.0.

### Connect to the existing Actor

For a compatible remote MCP client, add a Streamable HTTP server named Metraskeld with this URL:

```text
https://mcp.apify.com?tools=hushed_saddlebag/metraskeld-quote-intelligence
```

Authenticate with your own Apify account using OAuth where supported, or an Authorization Bearer header stored in the client's secret manager. See [official Apify MCP setup](https://docs.apify.com/mcp). Never commit an API token.

Inspect the available tools and live input schema before executing a comparison. Ask the agent to audit 2–5 structured supplier quotes, withhold ranking if evidence is incomplete, report ties without selecting a winner, and require human review. Obtain explicit cost approval first: the advertised Actor price is USD 0.05 per eligible comparison; check live pricing and other Apify fees. Do not retry an uncertain paid start automatically.

The registry lists the existing Apify-hosted integration, not a separate proprietary MCP server. Public discovery has been tested; authenticated client execution is not yet independently verified. No PDF ingestion or automatic purchasing.

[AI agent quickstart](docs/agent-quickstart.md) — discover the Actor without running it, inspect the live schema, approve a spending cap, and retrieve results safely via MCP or REST.

Official Apify MCP discovery URL: `https://mcp.apify.com?tools=search-actors,fetch-actor-details`.

Actor identifier: `hushed_saddlebag/metraskeld-quote-intelligence`.

## Developer quickstart

1. Review [pricing and input schema](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence). Start with fictional data.
2. Download [example input](examples/quotes.json). Use your own Apify account.
3. See [REST API guide](docs/rest-api.md) or [MCP and automation guide](docs/mcp-automation.md).
4. Store the run ID, poll status, retrieve the dataset and separate billing receipt. Do not blindly retry an uncertain start request.
5. Inspect the result before taking any business action.

| Business status | Meaning |
| --- | --- |
| CONCLUANT | Lowest comparable offer identified |
| EX_AEQUO_PRIX | Equal lowest prices; no selected winner |
| PARTIEL | Insufficient comparison evidence; request clarification |

Read `agent_result.status`, `all_offers_comparable`, `independent_audit`, `selected_offer_index` (1-based), and `can_auto_purchase`. A successful run alone does not prove a valid comparison or payment settlement.

## Pricing & scope

USD 0.05 per eligible completed comparison, including verified price ties. Separate runs may generate separate charges; storage access may incur ordinary Apify fees. Check current Apify pricing and usage.

Structured quotes only, one supported currency (EUR/USD/GBP), recoverable VAT. No PDF ingestion, OCR, supplier discovery, source authenticity certification, technical equivalence certification, FX or automatic purchases.

This repository contains integration resources only, not the proprietary comparison engine. Integration recipes are not a claim of end-to-end validation in all clients.

## Support

Use the [Actor issue channel](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence/issues). Do not publish credentials, confidential quotes or personal data.

## Python reference integration

[Python client and offline tests](integrations/python/README.md) — standard-library example with a no-network dry run, explicit spending approval, a local run journal and resume-only result retrieval. Tested locally with mocked responses; live paid execution is not yet validated.

## n8n reference workflows

[Importable JSON templates and guide](integrations/n8n/README.md) — offline preflight, manual paid start disabled by default, and GET-only retrieval for an existing run. Offline logic and structure checked; template 01 successfully imported and executed in n8n 3.4.1 with network disabled. Templates 02/03 and live paid execution remain unvalidated. Manual approval is not durable idempotency; do not retry an uncertain start.

## Integration Hub

[Integration catalog](integrations/README.md) — REST, MCP, Python, n8n and [Make HTTP configuration](integrations/make/README.md), with transparent validation status. The Make recipe passed static checks; it is not an importable blueprint or a tested native connector.

## LangChain and CrewAI reference adapters

[Host-controlled agent tools](integrations/agents/README.md) — no-network input preflight and review of a fixed host-approved result, with paid starts kept outside the agent. 11 shared logic tests passed; actual framework runtime and live comparison validation remain pending.

## Agentic payments readiness

[Prepaid-token guide and Budget Guard](integrations/payments/README.md) — local persistent comparison-budget reservations, duplicate-start prevention and resume-only retrieval. Limited Actor permissions and pay-per-event pricing were verified; 15 offline tests passed. No live prepaid transaction or settlement has been validated.

## MCP discovery starter kit

[VS Code and Cursor configuration examples](integrations/mcp/README.md) — discovery-only access to the existing Apify MCP server. Inspect Quote Intelligence before authorizing any paid execution. Editor import and authentication remain untested.

## Automation agency evaluation

[Evaluate Metraskeld in a procurement workflow](docs/agency-evaluation.md) — free offline preflight, reviewed comparison, pilot acceptance criteria and integration contact. The native n8n connector remains a private development candidate; the HTTP reference workflows are available separately.