"""Metraskeld Quote Intelligence REST example. Python 3.10+, standard library.

No automatic retries, no automatic purchase, no network in dry-run.
The local journal is a single-operation guard, not server-side idempotency.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time
import urllib.error
import urllib.request

ACTOR = "hushed_saddlebag~metraskeld-quote-intelligence"
BASE = "https://api.apify.com/v2/"
CAP = "0.05"
TERMINAL = {"SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"}
RECEIPT = "METRASKELD_BILLING_RECEIPT"


class Stop(Exception):
    """Stop without making another paid start request."""


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", value):
        raise Stop("Missing or invalid storage/run ID.")
    return value


def input_bytes(data):
    if not isinstance(data, dict):
        raise Stop("Expected a JSON object.")
    req, offers = data.get("demande"), data.get("devis")
    if not isinstance(req, dict) or not isinstance(offers, list) or not 2 <= len(offers) <= 5:
        raise Stop("Expected a purchase request and 2–5 structured quotes.")
    cur = req.get("devise")
    if cur not in ("USD", "EUR", "GBP") or any(
        not isinstance(q, dict) or q.get("devise") != cur for q in offers
    ):
        raise Stop("All offers must use the same supported currency.")
    if req.get("tva_recuperable") is not True:
        raise Stop("Only recoverable VAT purchases are supported.")
    # This is a basic preflight, not full validation or audit.
    return json.dumps(data, sort_keys=True, ensure_ascii=False, allow_nan=False).encode("utf-8")


class Client:
    def __init__(self, token):
        if not token or any(ch.isspace() for ch in token):
            raise Stop("Set APIFY_TOKEN in your local credential environment.")
        self.token = token
        self.opener = urllib.request.build_opener(NoRedirect())

    def request(self, method, path, body=None):
        req = urllib.request.Request(
            BASE + path, data=body, method=method,
            headers={"Authorization": "Bearer " + self.token,
                     "Content-Type": "application/json", "Accept": "application/json"},
        )
        try:
            with self.opener.open(req, timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            raise Stop(f"HTTP {e.code}; inspect Apify before proceeding.") from None
        except (OSError, ValueError):
            raise Stop("Network or response error; inspect Apify before proceeding.") from None

    def start(self, body):
        result = self.request("POST", f"actors/{ACTOR}/runs?maxTotalChargeUsd={CAP}&restartOnError=false", body)
        return identifier(result.get("data", {}).get("id"))

    def collect(self, run_id, wait=120):
        run_id = identifier(run_id)
        deadline = time.monotonic() + wait
        while True:
            run = self.request("GET", "actor-runs/" + run_id)["data"]
            if run.get("id") != run_id or run.get("actId") != "stsgs7sqvZF9Hj9R1":
                raise Stop("Unexpected Actor or run ID.")
            status = run.get("status")
            if status in TERMINAL:
                break
            if time.monotonic() >= deadline:
                raise Stop("Run not finished; resume with the same journal.")
            time.sleep(min(2, max(0, deadline - time.monotonic())))
        if status != "SUCCEEDED":
            raise Stop(f"Run {status}; no automatic retry.")
        ds = identifier(run.get("defaultDatasetId"))
        kv = identifier(run.get("defaultKeyValueStoreId"))
        items = self.request("GET", f"datasets/{ds}/items?limit=2")
        if not isinstance(items, list) or len(items) != 1 or not isinstance(items[0], dict):
            raise Stop("Unexpected dataset result; investigate the existing run.")
        receipt = self.request("GET", f"key-value-stores/{kv}/records/{RECEIPT}")
        if not isinstance(receipt, dict) or not receipt:
            raise Stop("Missing or invalid billing receipt; reconcile account usage.")
        return {"run_id": run_id, "platform_status": status, "result": items[0],
                "billing_receipt": receipt, "human_review_required": True,
                "billing_settlement_verified": False}


def save_journal(path, state, exclusive=False):
    mode = "x" if exclusive else "w"
    # Exclusive initial creation prevents simultaneous starts for this journal.
    # An interrupted update fails closed: inspect the run history, never recreate the journal.
    target = path if exclusive else path.with_name(path.name + ".tmp")
    with target.open(mode, encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.flush()
        os.fsync(f.fileno())
    if not exclusive:
        os.replace(target, path)


def begin(client, data, journal, approved=False):
    if not approved:
        raise Stop("Explicit spending approval required.")
    body = input_bytes(data)
    state = {"actor": ACTOR, "sha256": hashlib.sha256(body).hexdigest(),
             "state": "START_UNCERTAIN", "cap_usd": CAP}
    try:
        save_journal(journal, state, exclusive=True)
    except FileExistsError:
        raise Stop("Journal exists; use resume or reconcile run history. Do not retry.") from None
    # Intentionally no retry. If the network fails, the journal remains uncertain.
    run_id = client.start(body)
    state.update(state="RUN_ID_SAVED", run_id=run_id)
    save_journal(journal, state)
    return run_id


def resume(client, journal, wait=120):
    state = json.loads(journal.read_text(encoding="utf-8"))
    if state.get("actor") != ACTOR or state.get("state") != "RUN_ID_SAVED":
        raise Stop("No confirmed run ID. Reconcile Apify run history; do not start again.")
    return client.collect(identifier(state.get("run_id")), wait=wait)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--journal", type=Path, default=Path("metraskeld-run.json"))
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--dry-run", type=Path, metavar="INPUT")
    group.add_argument("--start", type=Path, metavar="INPUT")
    group.add_argument("--resume", action="store_true")
    p.add_argument("--approve-up-to-005-usd", action="store_true")
    args = p.parse_args(argv)
    try:
        if args.dry_run:
            data = json.loads(args.dry_run.read_text(encoding="utf-8"))
            input_bytes(data)
            print("Basic preflight passed. No network request or charge.")
            return 0
        if args.start and not args.approve_up_to_005_usd:
            raise Stop("Explicit approval required: --approve-up-to-005-usd")
        client = Client(os.environ.get("APIFY_TOKEN"))
        if args.start:
            data = json.loads(args.start.read_text(encoding="utf-8"))
            run_id = begin(client, data, args.journal, approved=True)
            print(f"Run ID saved: {run_id}. Resume to retrieve the result; do not start again.")
        else:
            print(json.dumps(resume(client, args.journal), ensure_ascii=False, indent=2))
        return 0
    except (Stop, OSError, ValueError, TypeError, KeyError, AttributeError) as e:
        print(str(e) if isinstance(e, Stop) else "Local file or unexpected response error; inspect journal and Apify run history.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
