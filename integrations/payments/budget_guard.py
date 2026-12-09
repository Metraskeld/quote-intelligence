"""Host-controlled, conservative local budget for Metraskeld comparisons.

No wallet, top-up, token purchase, or automatic refund. Use a private local
SQLite database on a single host. The budget limits reserved comparison
charges, not external fees or all activity on a prepaid token.
"""
import hashlib
import re
import sqlite3
from pathlib import Path
from contextlib import contextmanager
from metraskeld_client import input_bytes, identifier, Stop

COST_CENTS = 5
MAX_BUDGET_CENTS = 100_000

@contextmanager
def connection(path):
    db = sqlite3.connect(str(path), timeout=10, isolation_level=None)
    try:
        db.execute("PRAGMA synchronous=FULL")
        yield db
    finally:
        db.close()

def initialize(path, approved_cents, *, approved=False):
    """Trusted host creates one new ledger, never resets an existing budget."""
    if approved is not True:
        raise Stop("Host budget approval required.")
    if type(approved_cents) is not int or not COST_CENTS <= approved_cents <= MAX_BUDGET_CENTS:
        raise Stop("Budget must be integer cents within the supported range.")
    path = Path(path)
    try:
        with path.open("xb"):
            pass
    except FileExistsError:
        raise Stop("Ledger already exists; never reset an active budget.") from None
    with connection(path) as db:
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE budget (id INTEGER PRIMARY KEY CHECK(id=1), cents INTEGER NOT NULL)")
        db.execute("INSERT INTO budget VALUES (1, ?)", (approved_cents,))
        db.execute("""CREATE TABLE reservations (
            operation_id TEXT PRIMARY KEY, digest TEXT UNIQUE NOT NULL,
            cents INTEGER NOT NULL, state TEXT NOT NULL, run_id TEXT UNIQUE)""")
        db.execute("COMMIT")

def checked_path(path):
    path = Path(path)
    if not path.is_file():
        raise Stop("Approved budget ledger does not exist.")
    return path

def status(path):
    with connection(checked_path(path)) as db:
        limit, reserved = db.execute(
            "SELECT cents,(SELECT COALESCE(SUM(cents),0) FROM reservations) FROM budget WHERE id=1"
        ).fetchone()
        return {"approved_cents":limit,"reserved_cents":reserved,
                "remaining_reservation_cents":limit-reserved,
                "actual_spend_verified":False}

def start_once(client, path, operation_id, data, *, approved=False):
    """Trusted host only. Reserve before the POST; never retry uncertain starts.

    Deduplicates the same canonical JSON within this ledger, even if a different
    operation ID is supplied. Distinct ledgers/hosts are outside its protection.
    """
    if approved is not True:
        raise Stop("Host approval required for this exact input.")
    if not isinstance(operation_id,str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}",operation_id):
        raise Stop("Invalid operation ID.")
    body = input_bytes(data)
    digest = hashlib.sha256(body).hexdigest()
    path = checked_path(path)
    with connection(path) as db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM reservations WHERE operation_id=? OR digest=?",
                      (operation_id,digest)).fetchone():
            raise Stop("Duplicate operation or input; inspect existing reservation.")
        limit, reserved = db.execute(
            "SELECT cents,(SELECT COALESCE(SUM(cents),0) FROM reservations) FROM budget WHERE id=1"
        ).fetchone()
        if reserved + COST_CENTS > limit:
            raise Stop("Approved comparison budget exhausted.")
        db.execute("INSERT INTO reservations VALUES (?,?,?,?,NULL)",
                   (operation_id,digest,COST_CENTS,"START_UNCERTAIN"))
        db.execute("COMMIT")
    # The durable reservation survives timeouts, errors and process interruption.
    # The existing Client.start applies maxTotalChargeUsd=0.05, no auto restart.
    run_id = identifier(client.start(body))
    with connection(path) as db:
        db.execute("BEGIN IMMEDIATE")
        cursor = db.execute(
            "UPDATE reservations SET state='RUN_ID_SAVED', run_id=? WHERE operation_id=? AND state='START_UNCERTAIN'",
            (run_id,operation_id))
        if cursor.rowcount != 1:
            raise Stop("Unexpected reservation state; reconcile manually.")
        db.execute("COMMIT")
    return run_id

def resume(client, path, operation_id, wait=120):
    """GET-only retrieval via the shared Client. No reservation is released."""
    with connection(checked_path(path)) as db:
        row = db.execute("SELECT state,run_id FROM reservations WHERE operation_id=?",
                         (operation_id,)).fetchone()
    if not row or row[0] != "RUN_ID_SAVED":
        raise Stop("No confirmed run ID; reconcile Apify run history. Do not retry.")
    return client.collect(identifier(row[1]),wait=wait)
