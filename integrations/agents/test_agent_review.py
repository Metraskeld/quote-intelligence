import json
import unittest
from unittest.mock import patch
from agent_review import preflight, prepare_review, review_tool

DEMO={"demande":{"devise":"USD","tva_recuperable":True,"lignes":[{"reference":"A"}]},
      "devis":[{"devise":"USD","lignes":[{"reference":"A"}]},
               {"devise":"USD","lignes":[{"reference":"A"}]}]}
SNAPSHOT={"platform_status":"SUCCEEDED","result":{"agent_result":{"status":"PARTIEL"}},
          "billing_receipt":{"private":"not for the model"}}

class TestAgentReview(unittest.TestCase):
    def test_preflight_valid(self):
        r=json.loads(preflight(json.dumps(DEMO)))
        self.assertEqual(r["status"],"BASIC_PREFLIGHT_PASSED")
        self.assertFalse(r["full_actor_validation"])
        self.assertFalse(r["paid_start_permitted"])

    def test_preflight_invalid(self):
        self.assertEqual(json.loads(preflight("not JSON"))["status"],"INPUT_REJECTED")

    def test_mixed_currency(self):
        d=json.loads(json.dumps(DEMO)); d["devis"][0]["devise"]="EUR"
        self.assertEqual(json.loads(preflight(json.dumps(d)))["status"],"INPUT_REJECTED")

    def test_missing_lines(self):
        d=json.loads(json.dumps(DEMO)); d["devis"][0]["lignes"]=[]
        self.assertEqual(json.loads(preflight(json.dumps(d)))["status"],"INPUT_REJECTED")

    def test_size_guard(self):
        self.assertEqual(json.loads(preflight("x"*1_000_001))["status"],"INPUT_REJECTED")

    def test_no_network(self):
        with patch("urllib.request.OpenerDirector.open",side_effect=AssertionError("network forbidden")):
            preflight(json.dumps(DEMO))
            review_tool(SNAPSHOT)()

    def test_partial_preserved(self):
        r=json.loads(prepare_review(SNAPSHOT))
        self.assertEqual(r["result"]["agent_result"]["status"],"PARTIEL")
        self.assertTrue(r["human_review_required"])
        self.assertFalse(r["automatic_purchase_permitted"])
        self.assertFalse(r["billing_settlement_verified"])

    def test_receipt_not_forwarded(self):
        self.assertNotIn("not for the model",prepare_review(SNAPSHOT))
        self.assertNotIn("billing_receipt",json.loads(prepare_review(SNAPSHOT)))

    def test_failed_run_rejected(self):
        with self.assertRaises(ValueError):
            prepare_review({"platform_status":"FAILED","result":SNAPSHOT["result"]})

    def test_missing_business_status(self):
        with self.assertRaises(ValueError):
            prepare_review({"platform_status":"SUCCEEDED","result":{}})

    def test_snapshot_is_fixed(self):
        d=json.loads(json.dumps(SNAPSHOT))
        fn=review_tool(d)
        d["result"]["agent_result"]["status"]="CONCLUANT"
        self.assertEqual(json.loads(fn())["result"]["agent_result"]["status"],"PARTIEL")
        self.assertEqual(fn(),fn())

if __name__=="__main__":
    unittest.main()
