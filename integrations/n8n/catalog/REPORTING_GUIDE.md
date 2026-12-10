# Build a procurement review queue from supplier comparison reports

**Catalog candidate 03 — not submitted to n8n.**

[Workflow JSON](procurement-decision-reporting.json)

## Overview

Turn existing structured comparison reports into a prioritized procurement review queue, role-based checklists and a management summary in Markdown. Review inconsistent decision fields, missing audit or receipt evidence, price ties and incomplete comparisons. No new comparison, external requests or purchasing action.

## How to use

1. Import the JSON into an existing n8n instance and run the inactive manual workflow with the three fictional examples.
2. Open **Load review batch** to inspect the sample array. Each case must have a unique case_id and a report in the output format of **Prepare human review report** from [candidate 02](COMPARISON_GUIDE.md).
3. Replace the sample with 1–100 normalized, non-confidential test reports. Existing API reports must have distinct run IDs; fictional reports must not claim a run ID.
4. Review the categorized cases, flags and pending task checklists. The final node also produces review_markdown, a management summary suitable for manual review.
5. Review the actual original evidence and record approvals in your own controlled system. The workflow never assigns tasks, sends messages, verifies billing settlement or authorizes a purchase.

## Review routes

| Route | Meaning |
| --- | --- |
| EVIDENCE_REVIEW | Resolve missing or inconsistent result evidence first |
| CLARIFICATION_REQUIRED | Obtain clarification; no candidate selected |
| TIE_REVIEW | Review a price tie without selecting an arbitrary winner |
| CANDIDATE_REVIEW | Inspect the comparable candidate, not an automatic decision |

Fictional candidates are kept separate from real candidate indices. Receipt and audit field presence is not proof of authenticity, accuracy or settlement.

## Requirements and customization

Only built-in n8n Manual Trigger, Code and Sticky Note nodes are needed. No credentials or external service. Customize the pending task descriptions and role mapping to your organization. Do not treat this local queue as durable approval or workflow state. Review execution-data retention before using real reports.

## Validation

Nine local mocked-input scenarios passed on 2026-12-10, covering the fictional batch, a simulated API report, inconsistent approval and comparison flags, missing evidence, duplicate cases/run IDs, fictional run IDs and unknown sources. The default batch produces three cases, eleven pending tasks and zero network requests. On 2026-12-10, GitHub Actions run 48520614046 imported the original workflow and executed its default fictional batch in n8n 3.4.1 with the network disabled. Output assertions confirmed three fictional cases, eleven pending tasks and the three expected review routes. No live API calls or financial transactions.

This is a candidate for review, not a catalog listing. Metraskeld provides a separate paid comparison API; this review template does not call it.
