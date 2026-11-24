import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate_candidate_claim_ledger import validate_ledger


LEDGER_PATH = Path(__file__).resolve().parents[1] / "research/ledger/v1/candidate_claim_ledger.v1.json"


class CandidateClaimLedgerValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))

    def test_seed_ledger_is_structurally_valid(self):
        result = validate_ledger(self.ledger)
        self.assertEqual([], result.errors)
        self.assertEqual("PASS_WITH_GAPS", result.status)

    def test_duplicate_candidate_id_is_an_error(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["candidates"].append(copy.deepcopy(ledger["candidates"][0]))
        result = validate_ledger(ledger)
        self.assertTrue(any("Duplicate candidate_id" in error for error in result.errors))

    def test_missing_source_reference_is_an_error(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["claims"][0]["source_id"] = "S-MISSING"
        result = validate_ledger(ledger)
        self.assertTrue(any("references missing source S-MISSING" in error for error in result.errors))

    def test_malformed_source_date_is_an_error(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["sources"][0]["access_date"] = "09-11-2026"
        result = validate_ledger(ledger)
        self.assertTrue(any("malformed access_date" in error for error in result.errors))

    def test_build_with_open_gate_is_an_error(self):
        ledger = copy.deepcopy(self.ledger)
        ledger["candidates"][0]["current_status"] = "BUILD"
        ledger["candidates"][0]["recommendation"] = "BUILD"
        result = validate_ledger(ledger)
        self.assertTrue(any("BUILD candidate F1 lacks sufficient resolved evidence" in error for error in result.errors))


if __name__ == "__main__":
    unittest.main()
