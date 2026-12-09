"""Offline agent helpers. Only host code may start or retrieve a paid run."""
import json
from metraskeld_client import input_bytes, Stop

MAX_INPUT_CHARS = 1_000_000

def preflight(quote_json: str) -> str:
    """Basic structured quote checks. No network or billing."""
    try:
        if not isinstance(quote_json, str) or len(quote_json) > MAX_INPUT_CHARS:
            raise ValueError("Invalid input length")
        data = json.loads(quote_json)
        input_bytes(data)
        if not isinstance(data["demande"].get("lignes"), list) or not data["demande"]["lignes"]:
            raise ValueError("Missing request lines")
        if any(not isinstance(q.get("lignes"), list) or not q["lignes"] for q in data["devis"]):
            raise ValueError("Missing quote lines")
        return json.dumps({"status":"BASIC_PREFLIGHT_PASSED","currency":data["demande"]["devise"],
                           "offer_count":len(data["devis"]),"full_actor_validation":False,
                           "paid_start_permitted":False,"network_requests":0})
    except (Stop, ValueError, TypeError, KeyError, RecursionError):
        return json.dumps({"status":"INPUT_REJECTED","paid_start_permitted":False,"network_requests":0})

def prepare_review(snapshot: dict) -> str:
    """Serialize a host-approved result, excluding billing receipt and credentials.

    Host must inspect and authorize disclosure of the result to the model first.
    This is not a signature check or independent validation of a remote response.
    """
    if not isinstance(snapshot, dict) or snapshot.get("platform_status") != "SUCCEEDED":
        raise ValueError("A completed host-approved run is required.")
    result = snapshot.get("result")
    if not isinstance(result, dict):
        raise ValueError("Missing result.")
    agent_result = result.get("agent_result")
    if not isinstance(agent_result, dict) or not isinstance(agent_result.get("status"), str):
        raise ValueError("Missing business status.")
    return json.dumps({"result":result,"human_review_required":True,
                       "automatic_purchase_permitted":False,"billing_settlement_verified":False},
                      ensure_ascii=False,allow_nan=False)

def review_tool(snapshot: dict):
    """Bind a fixed approved result to a zero-network callable."""
    serialized = prepare_review(snapshot)
    def metraskeld_review_result() -> str:
        """Read the fixed comparison result already retrieved and approved by the host. Never starts a run; human review required."""
        return serialized
    return metraskeld_review_result
