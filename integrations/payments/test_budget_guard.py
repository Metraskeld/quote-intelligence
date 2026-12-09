import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import Mock
from metraskeld_client import Client, Stop
import budget_guard as b

def data(n=1):
    return {"demande":{"devise":"USD","tva_recuperable":True,"lignes":[{"reference":str(n)}]},
            "devis":[{"devise":"USD"},{"devise":"USD"}]}

class BudgetTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path=Path(self.temp.name)/"budget.db"
        self.client=Mock(spec=Client)
        self.client.start.return_value="run1"
    def init(self,cents=10):
        b.initialize(self.path,cents,approved=True)
    def start(self,op="op1",n=1,approved=True):
        return b.start_once(self.client,self.path,op,data(n),approved=approved)
    def test_requires_budget_approval(self):
        with self.assertRaises(Stop): b.initialize(self.path,10)
        self.assertFalse(self.path.exists())
    def test_rejects_bad_budget(self):
        for v in [True,4,0,-1,5.0,100001]:
            with self.assertRaises(Stop): b.initialize(self.path,v,approved=True)
        self.assertFalse(self.path.exists())
    def test_existing_ledger_not_reset(self):
        self.init()
        with self.assertRaises(Stop): b.initialize(self.path,100,approved=True)
        self.assertEqual(b.status(self.path)["approved_cents"],10)
    def test_requires_start_approval(self):
        self.init()
        with self.assertRaises(Stop): self.start(approved=False)
        self.client.start.assert_not_called()
        self.assertEqual(b.status(self.path)["reserved_cents"],0)
    def test_missing_ledger(self):
        with self.assertRaises(Stop): self.start()
        self.client.start.assert_not_called()
    def test_budget_limit(self):
        self.init(5); self.start()
        with self.assertRaises(Stop): self.start("op2",2)
        self.client.start.assert_called_once()
        self.assertEqual(b.status(self.path)["remaining_reservation_cents"],0)
    def test_duplicate_operation(self):
        self.init(); self.start()
        with self.assertRaises(Stop): self.start("op1",2)
        self.client.start.assert_called_once()
    def test_duplicate_input_other_id(self):
        self.init(); self.start()
        with self.assertRaises(Stop): self.start("op2",1)
        self.client.start.assert_called_once()
    def test_timeout_keeps_reservation(self):
        self.init()
        self.client.start.side_effect=Stop("timeout")
        with self.assertRaises(Stop): self.start()
        self.assertEqual(b.status(self.path)["reserved_cents"],5)
        with self.assertRaises(Stop): self.start()
        with self.assertRaises(Stop): b.resume(self.client,self.path,"op1")
        self.client.start.assert_called_once()
        self.client.collect.assert_not_called()
    def test_invalid_run_id_fails_closed(self):
        self.init(); self.client.start.return_value="../bad"
        with self.assertRaises(Stop): self.start()
        self.assertEqual(b.status(self.path)["reserved_cents"],5)
        with self.assertRaises(Stop): b.resume(self.client,self.path,"op1")
    def test_resume_only_collect(self):
        self.init(); self.start()
        b.resume(self.client,self.path,"op1")
        self.client.start.assert_called_once()
        self.client.collect.assert_called_once_with("run1",wait=120)
        self.assertEqual(b.status(self.path)["reserved_cents"],5)
    def test_unknown_operation(self):
        self.init()
        with self.assertRaises(Stop): b.resume(self.client,self.path,"unknown")
        self.client.collect.assert_not_called()
    def test_invalid_currency_no_reservation(self):
        self.init(); d=data(); d["devis"][0]["devise"]="EUR"
        with self.assertRaises(Stop): b.start_once(self.client,self.path,"op",d,approved=True)
        self.client.start.assert_not_called()
        self.assertEqual(b.status(self.path)["reserved_cents"],0)
    def test_concurrent_budget(self):
        self.init(5)
        barrier=threading.Barrier(8)
        def attempt(i):
            barrier.wait(timeout=10)
            try: self.start("op"+str(i),i)
            except Stop: return False
            return True
        with ThreadPoolExecutor(max_workers=8) as pool:
            result=list(pool.map(attempt,range(8)))
        self.assertEqual(sum(result),1)
        self.client.start.assert_called_once()
        self.assertEqual(b.status(self.path)["reserved_cents"],5)
    def test_reservation_not_actual_spend(self):
        self.init(); self.start()
        self.assertFalse(b.status(self.path)["actual_spend_verified"])

if __name__=="__main__":
    unittest.main()
