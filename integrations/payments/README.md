# Metraskeld — agentic payment readiness and Budget Guard

Metraskeld Quote Intelligence is a public, limited-permission, pay-per-event Apify Actor. On 2026-12-09 its active build (0.37.4) and USD 0.05 comparison event price were verified via Apify metadata. It meets Apify's documented permission condition for prepaid tokens. A real prepaid-token purchase, run and settlement have not yet been validated.

## Payment through Apify AGI

Agents may obtain an Apify prepaid token using payment methods documented by Apify AGI (x402, MPP, compatible card SPT or Skyfire, subject to eligibility and current terms). No separate Metraskeld wallet or payment account is required by this design.

- [Apify Agent General Interface — live terms and protocols](https://agi.apify.com/)
- [Apify agentic payments documentation](https://docs.apify.com/agents/payments)

At the time of review, the minimum prepaid purchase was USD 1, the account lifetime was 14 days, and unused prepaid balance was non-refundable. Check current payment terms, network fees, taxes, token expiry, balance and platform charges before buying. The prepaid balance is shared across the token's supported operations; do not assume every dollar buys comparison events alone.

A USD 1 balance corresponds arithmetically to at most 20 USD 0.05 events before any other charges. This is not a guaranteed number of successful comparisons.

## Budget Guard

A reference local Python module for host-controlled authorization. It is not a payment processor, wallet, top-up service or proof of settlement.

From the repository root, add both `integrations/python` and `integrations/payments` to the Python module search path.

macOS/Linux:

```sh
export PYTHONPATH="$PWD/integrations/python:$PWD/integrations/payments"
python -m unittest discover -s integrations/payments -v
```

Windows PowerShell:

```powershell
$env:PYTHONPATH="$PWD\integrations\python;$PWD\integrations\payments"
python -m unittest discover -s integrations/payments -v
```

The tests use mocked API responses; no credentials or network calls are required.

### Trusted-host usage (paid start disabled in this example)

```python
import json
from pathlib import Path
from budget_guard import initialize, status, start_once, resume
from metraskeld_client import Client

# Use a private, persistent path outside the repository.
# True values must come from trusted host approval, never model output.
budget_approved = False
start_approved = False
ledger = Path("private-budget.db")
data = json.loads(Path("examples/quotes.json").read_text(encoding="utf-8"))

if budget_approved:
    initialize(ledger, 100, approved=True)  # 100 cents reserved budget
    print(status(ledger))

# Once a real prepaid token or ordinary Apify API token is securely supplied:
# client = Client(token_from_private_secret_store)
# run_id = start_once(client, ledger, "approved-operation-001", data,
#                     approved=start_approved)
# result = resume(client, ledger, "approved-operation-001")
```

Only trusted host code may invoke the start operation. A model must not set the approval flags or choose a replacement ledger to bypass the budget. Before approval, check the exact input, live price, supported schema, token expiry and remaining balance. Use the existing Python client's cap of USD 0.05 per Actor run. Storage reads and other platform operations may cost extra.

## Failure behavior and limitations

- The SQLite transaction reserves five cents before starting a run and rejects duplicate operation IDs or identical canonical input hashes within the same ledger.
- An uncertain start retains the reservation. Reconcile existing Apify run history; do not blindly retry, reset or delete the ledger.
- A saved run ID permits retrieval only. Reservations are not automatically refunded, including after failed or incomplete comparisons. They are conservative local limits, not actual charges.
- This is a single-host, single-ledger reference. It does not enforce a global budget across tokens, hosts, external tools or separate ledgers. Keep the database private and durable. Review the live price before use; if it changes, stop and update the code.
- Payment credentials are never handled by Budget Guard. Token acquisition, signing, wallet funding, balance checks and settlement verification remain external host responsibilities. No automatic purchase or replenishment is implemented.
- Human review remains mandatory for supplier decisions.

## Validation

15 Budget Guard unit tests passed, including an eight-thread race for one available comparison, uncertain starts, duplicate input, duplicate operation IDs, exhausted budget and resume-only retrieval. The combined Python client, agent review and budget suite passed 40/40 tests. These are local mock-based tests, not live payment tests.

[Python client](../python/README.md) · [Agent adapters](../agents/README.md) · [Integration catalog](../README.md) · [Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence)
