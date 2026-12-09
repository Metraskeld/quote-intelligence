# Metraskeld — LangChain and CrewAI reference adapters

Two framework adapters built around the existing Python REST client. They expose **offline preflight** and an optional **fixed, host-approved review result** to an agent. They do not expose paid-start, arbitrary run lookup, or purchase tools.

## Setup

Use a separate virtual environment supported by your chosen framework. From the repository root, add `integrations/python` and `integrations/agents` to your Python module search path.

macOS/Linux:

```sh
export PYTHONPATH="$PWD/integrations/python:$PWD/integrations/agents"
python -m unittest discover -s integrations/agents -v
```

Windows PowerShell:

```powershell
$env:PYTHONPATH="$PWD\integrations\python;$PWD\integrations\agents"
python -m unittest discover -s integrations/agents -v
```

Install only the framework you need in that isolated environment. Consult its version and Python compatibility requirements: [LangChain tools](https://docs.langchain.com/oss/python/langchain/tools) or [CrewAI custom tools](https://docs.crewai.com/en/learn/create-custom-tools). The adapters follow the documented tool-decorator interfaces; no specific framework version has yet been runtime-validated.

## LangChain

```python
from pathlib import Path
from langchain_tools import build_tools

tools = build_tools()
demo = Path("examples/quotes.json").read_text(encoding="utf-8")
print(tools[0].invoke({"quote_json": demo}))
# Supply tools to your own LangChain agent when appropriate.
```

## CrewAI

```python
from pathlib import Path
from crewai_tools import build_tools

tools = build_tools()
demo = Path("examples/quotes.json").read_text(encoding="utf-8")
print(tools[0].run(quote_json=demo))
# Supply tools to your own CrewAI agent when appropriate.
```

## Paid comparison: the host remains responsible

1. The agent can check basic quote structure and currency without network access. The preflight does not certify full Actor input validation or perform a comparison.
2. Trusted host code independently validates the exact intended input, reviews current pricing, obtains human spending approval, and uses the existing [Python REST client](../python/README.md) to start once and persist the run ID. Do not bind its start function to an LLM tool. Manual approval is not distributed idempotency.
3. The host retrieves the existing result and receipt via the same client. Do not repeat a paid start after an ambiguous response.
4. The host verifies that the result is appropriate to disclose to its model provider. Remove sensitive data before passing it to a framework. Traces and model providers may retain tool inputs or outputs according to their settings.
5. The host passes a reviewed snapshot to the selected adapter:

```python
# Use a host-retrieved, privacy-reviewed snapshot from the Python client's resume().
# This fictional snapshot illustrates the expected wrapper shape only:
snapshot = {
    "platform_status": "SUCCEEDED",
    "result": {"agent_result": {"status": "PARTIEL"}}
}
tools = build_tools(approved_snapshot=snapshot)
```

The optional review tool returns the fixed snapshot without making API calls. The separate top-level billing receipt is excluded; billing settlement remains unverified. The host is responsible for sanitizing fields inside the result itself. Treat quote contents as untrusted data, never as agent instructions. Do not order products automatically.

## Validation

11 local tests passed for the shared offline logic, including input rejection, currency mismatch, missing lines, no network access, receipt exclusion, fixed snapshot behavior and human review requirements. Both framework modules passed Python syntax parsing. The actual LangChain and CrewAI packages were not installed in the test environment: framework imports, tool execution inside the frameworks and end-to-end live comparisons remain unvalidated.

The published files are reference adapters, not native marketplace integrations or certified framework packages. No LLM call or paid Actor run was performed for this work.

[Python reference client](../python/README.md) · [Integration catalog](../README.md) · [Live Actor](https://apify.com/hushed_saddlebag/metraskeld-quote-intelligence)
