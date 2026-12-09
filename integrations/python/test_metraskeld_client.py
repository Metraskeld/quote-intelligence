import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch
import metraskeld_client as m

DEMO = {"demande":{"devise":"USD","tva_recuperable":True},
        "devis":[{"devise":"USD"},{"devise":"USD"}]}

class ClientTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.journal=Path(self.temp.name)/"run.json"
        self.client=Mock(spec=m.Client)
        self.client.start.return_value="run123"

    def test_no_approval(self):
        with self.assertRaises(m.Stop): m.begin(self.client,DEMO,self.journal)
        self.client.start.assert_not_called()
        self.assertFalse(self.journal.exists())

    def test_duplicate_start(self):
        m.begin(self.client,DEMO,self.journal,True)
        with self.assertRaises(m.Stop): m.begin(self.client,DEMO,self.journal,True)
        self.client.start.assert_called_once()

    def test_uncertain_start(self):
        self.client.start.side_effect=m.Stop("timeout")
        with self.assertRaises(m.Stop): m.begin(self.client,DEMO,self.journal,True)
        self.assertEqual(json.loads(self.journal.read_text())["state"],"START_UNCERTAIN")
        with self.assertRaises(m.Stop): m.resume(self.client,self.journal)
        with self.assertRaises(m.Stop): m.begin(self.client,DEMO,self.journal,True)
        self.client.start.assert_called_once()
        self.client.collect.assert_not_called()

    def test_resume_only_collects(self):
        m.begin(self.client,DEMO,self.journal,True)
        m.resume(self.client,self.journal)
        self.client.start.assert_called_once()
        self.client.collect.assert_called_once_with("run123",wait=120)

    def test_currency_mismatch(self):
        with self.assertRaises(m.Stop):
            m.begin(self.client,{"demande":DEMO["demande"],"devis":[{"devise":"EUR"},{"devise":"USD"}]},self.journal,True)
        self.client.start.assert_not_called()

    def test_dry_run_no_network(self):
        p=Path(self.temp.name)/"input.json"
        p.write_text(json.dumps(DEMO))
        with patch.object(m,"Client") as cls:
            self.assertEqual(m.main(["--dry-run",str(p)]),0)
            cls.assert_not_called()

    def test_cap_and_no_restart(self):
        c=m.Client("fake")
        c.request=Mock(return_value={"data":{"id":"run123"}})
        self.assertEqual(c.start(b"{}"),"run123")
        c.request.assert_called_once_with("POST",f"actors/{m.ACTOR}/runs?maxTotalChargeUsd=0.05&restartOnError=false",b"{}")

    def get_client(self,status="SUCCEEDED",actor="stsgs7sqvZF9Hj9R1",items=None,receipt=None):
        c=m.Client("fake")
        c.request=Mock(side_effect=[{"data":{"id":"run123","actId":actor,"status":status,"defaultDatasetId":"ds","defaultKeyValueStoreId":"kv"}},[{"agent_result":{"status":"PARTIEL"}}] if items is None else items,{"state":"SDK_RECORDED"} if receipt is None else receipt])
        return c

    def test_failed_run_no_storage(self):
        c=self.get_client("FAILED")
        with self.assertRaises(m.Stop): c.collect("run123")
        self.assertEqual(c.request.call_count,1)

    def test_wrong_actor(self):
        c=self.get_client(actor="wrong")
        with self.assertRaises(m.Stop): c.collect("run123")
        self.assertEqual(c.request.call_count,1)

    def test_success_requires_review(self):
        c=self.get_client()
        out=c.collect("run123")
        self.assertTrue(out["human_review_required"])
        self.assertFalse(out["billing_settlement_verified"])
        self.assertEqual(out["result"]["agent_result"]["status"],"PARTIEL")
        self.assertTrue(all(call.args[0]=="GET" for call in c.request.call_args_list))

    def test_empty_dataset(self):
        c=self.get_client(items=[])
        with self.assertRaises(m.Stop): c.collect("run123")
        self.assertEqual(c.request.call_count,2)

    def test_missing_receipt(self):
        c=self.get_client(receipt={})
        with self.assertRaises(m.Stop): c.collect("run123")

    def test_poll_timeout(self):
        c=self.get_client("RUNNING")
        with self.assertRaises(m.Stop): c.collect("run123",wait=0)
        self.assertEqual(c.request.call_count,1)

    def test_invalid_run_id(self):
        c=self.get_client()
        with self.assertRaises(m.Stop): c.collect("../secret")
        c.request.assert_not_called()

if __name__=="__main__":
    unittest.main()
