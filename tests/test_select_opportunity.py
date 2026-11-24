import copy
import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.select_opportunity import (
    LEDGER_PATH,
    MANDATORY_GATES,
    assess_ledger,
    build_handoff,
    main,
)
from tools.validate_candidate_claim_ledger import load_ledger


def eligible_fixture():
    ledger = load_ledger(LEDGER_PATH)
    candidate = ledger["candidates"][0]
    claim = ledger["claims"][0]
    source = next(row for row in ledger["sources"] if row["source_id"] == claim["source_id"])
    claim.update(evidence_classification="VERIFIED_CURRENT", verification_status="DIRECT_PAGE")
    source.update(accessibility_status="DIRECT_PAGE", access_date="2026-11-09")
    ledger["candidates"] = [candidate]
    ledger["claims"] = [claim]
    ledger["sources"] = [source]
    ledger["gates"] = [
        {
            "candidate_id": candidate["candidate_id"],
            "gap_id": f'G-{candidate["candidate_id"]}-{letter}',
            "gate_status": "PASS",
            "required_evidence": f"Synthetic evidence for gate {letter}",
            "blocker_reason": "Synthetic gate attestation",
            "evidence_claim_ids": [claim["claim_id"]],
        }
        for letter in MANDATORY_GATES
    ]
    return ledger


class SelectOpportunityTests(unittest.TestCase):
    def test_current_ledger_routes_only_owner_verification(self):
        assessments = assess_ledger(load_ledger(LEDGER_PATH))
        self.assertEqual(
            {f"F{number}": ["H", "J"] for number in range(1, 6)},
            {row["candidate_id"]: row["next_validation_gates"] for row in assessments},
        )

    def test_route_and_economics_prevent_premature_experiment(self):
        ledger = eligible_fixture()
        for gate in ledger["gates"]:
            if gate["gap_id"][-1] in "BCEFJ":
                gate["gate_status"] = "OPEN"
        row, = assess_ledger(ledger, experiment_ready_candidate_ids=frozenset({"F1"}))
        self.assertEqual(["J"], row["next_validation_gates"])

    def test_passed_prerequisites_unlock_parallel_experiment_checks(self):
        ledger = eligible_fixture()
        for gate in ledger["gates"]:
            if gate["gap_id"][-1] in "BCEFI":
                gate["gate_status"] = "OPEN"
        row, = assess_ledger(ledger, experiment_ready_candidate_ids=frozenset({"F1"}))
        self.assertEqual(["B", "C", "E", "F"], row["next_validation_gates"])

    def test_verified_payment_subset_allows_experiment_with_j_open(self):
        ledger = eligible_fixture()
        gate_b, gate_j = ledger["gates"][1], ledger["gates"][-1]
        gate_b["gate_status"] = gate_j["gate_status"] = "OPEN"
        gate_j["experiment_payment_evidence_claim_ids"] = gate_j["evidence_claim_ids"]
        row, = assess_ledger(ledger, experiment_ready_candidate_ids=frozenset({"F1"}))
        self.assertTrue(row["experiment_ready"])
        self.assertEqual(["B"], row["next_validation_gates"])
        self.assertEqual("VALIDATE_MORE", row["outcome"])
        self.assertIn("J", row["blocking_gates"])
        self.assertNotIn("J", row["gate_evidence"])
        with self.assertRaisesRegex(ValueError, "VALIDATE_MORE"):
            build_handoff([row], "F1")

        gate_b["gate_status"] = "PASS"
        row, = assess_ledger(ledger, experiment_ready_candidate_ids=frozenset({"F1"}))
        self.assertFalse(row["experiment_ready"])
        self.assertEqual(["J"], row["next_validation_gates"])
        self.assertEqual({"J"}, set(row["blocking_gates"]))

    def test_payment_subset_fails_closed_without_h_approval_or_valid_evidence(self):
        for missing in ("H", "approval", "reference", "weak evidence"):
            with self.subTest(missing=missing):
                ledger = eligible_fixture()
                gate_b, gate_h, gate_j = ledger["gates"][1], ledger["gates"][7], ledger["gates"][-1]
                gate_b["gate_status"] = gate_j["gate_status"] = "OPEN"
                claim = dict(ledger["claims"][0], claim_id="EXPERIMENT-PAYMENT")
                ledger["claims"].append(claim)
                gate_j["experiment_payment_evidence_claim_ids"] = [claim["claim_id"]]
                approved = frozenset({"F1"})
                expected = []
                if missing == "H":
                    gate_h["gate_status"] = "OPEN"
                    expected = ["H"]
                elif missing == "approval":
                    approved = frozenset()
                elif missing == "reference":
                    gate_j["experiment_payment_evidence_claim_ids"] = ["MISSING"]
                    expected = ["J"]
                else:
                    claim["evidence_classification"] = "PARTIAL_SUPPORT"
                    expected = ["J"]
                row, = assess_ledger(ledger, experiment_ready_candidate_ids=approved)
                self.assertFalse(row["experiment_ready"])
                self.assertEqual(expected, row["next_validation_gates"])

    def test_approval_flag_alone_leaves_experiment_stopped(self):
        ledger = eligible_fixture()
        ledger["candidates"][0]["approval_state"] = "APPROVED"
        ledger["gates"][1]["gate_status"] = "OPEN"
        row, = assess_ledger(ledger)
        self.assertEqual("VALIDATE_MORE", row["outcome"])
        self.assertEqual([], row["next_validation_gates"])

    def test_research_stop_does_not_route_missing_public_evidence(self):
        ledger = eligible_fixture()
        for gate in ledger["gates"]:
            if gate["gap_id"][-1] in "ADI":
                gate["gate_status"] = "OPEN"
        row, = assess_ledger(ledger)
        self.assertEqual([], row["next_validation_gates"])

    def test_integrity_check_unlocked_when_a_through_h_pass(self):
        ledger = eligible_fixture()
        ledger["gates"][8]["gate_status"] = "OPEN"
        row, = assess_ledger(ledger)
        self.assertEqual(["I"], row["next_validation_gates"])

    def test_current_ledger_has_zero_eligible_candidates(self):
        ledger = load_ledger(LEDGER_PATH)
        original = copy.deepcopy(ledger)
        assessments = assess_ledger(ledger)
        self.assertEqual(["VALIDATE_MORE"] * 5, [row["outcome"] for row in assessments])
        self.assertIsNone(build_handoff(assessments))
        self.assertEqual(original, ledger)

    def test_validate_more_cannot_advance_even_with_high_score(self):
        ledger = eligible_fixture()
        ledger["candidates"][0].update(score=100, rank=1, approval_state="APPROVED")
        ledger["gates"][0]["gate_status"] = "CLOSED"
        assessed = assess_ledger(ledger)
        with self.assertRaisesRegex(ValueError, "VALIDATE_MORE"):
            build_handoff(assessed, "F1")

    def test_rejected_candidate_cannot_advance(self):
        ledger = eligible_fixture()
        ledger["candidates"][0]["current_status"] = "REJECT"
        ledger["gates"][-1]["gate_status"] = "OPEN"
        assessed = assess_ledger(ledger)
        self.assertEqual([], assessed[0]["next_validation_gates"])
        with self.assertRaisesRegex(ValueError, "REJECT"):
            build_handoff(assessed, "F1")

    def test_eligible_candidate_without_owner_selection_has_no_handoff(self):
        assessed = assess_ledger(eligible_fixture())
        self.assertEqual("BUILD_ELIGIBLE", assessed[0]["outcome"])
        self.assertEqual([], assessed[0]["next_validation_gates"])
        self.assertIsNone(build_handoff(assessed))

    def test_eligible_candidate_with_owner_selection_has_handoff(self):
        ledger = eligible_fixture()
        claim, = ledger["claims"]
        self.assertEqual(
            {
                "candidate_id": "F1",
                "name": ledger["candidates"][0]["name"],
                "contract_version": "1.0.0",
                "gate_evidence": {
                    letter: [{"claim_id": claim["claim_id"], "source_id": claim["source_id"]}]
                    for letter in MANDATORY_GATES
                },
            },
            build_handoff(assess_ledger(ledger), "F1"),
        )

    def test_incomplete_gate_evidence_fails_closed(self):
        for defect in ("missing gate", "missing refs", "bad refs", "dangling", "other candidate", "snippet"):
            with self.subTest(defect=defect):
                ledger = eligible_fixture()
                gate = ledger["gates"][0]
                if defect == "missing gate":
                    ledger["gates"].pop(0)
                elif defect == "missing refs":
                    del gate["evidence_claim_ids"]
                elif defect == "bad refs":
                    gate["evidence_claim_ids"] = [{}]
                elif defect == "dangling":
                    gate["evidence_claim_ids"] = ["MISSING"]
                elif defect == "other candidate":
                    other = dict(ledger["candidates"][0], candidate_id="F2")
                    ledger["candidates"].append(other)
                    ledger["claims"][0]["candidate_id"] = "F2"
                else:
                    ledger["claims"][0]["verification_status"] = "SEARCH_SNIPPET_ONLY"
                assessed = assess_ledger(ledger)
                self.assertIn("A", assessed[0]["blocking_gates"])
                with self.assertRaisesRegex(ValueError, "VALIDATE_MORE"):
                    build_handoff(assessed, "F1")

    def test_malformed_input_produces_no_handoff(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "ledger.json"
            for payload in ("{", '{"claims": {}}'):
                with self.subTest(payload=payload):
                    path.write_text(payload, encoding="utf-8")
                    with redirect_stdout(io.StringIO()) as output, redirect_stderr(io.StringIO()) as errors:
                        status = main([str(path), "--owner-select", "F1"])
                    self.assertEqual(2, status)
                    self.assertEqual("", output.getvalue())
                    self.assertIn("Cannot assess ledger", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
