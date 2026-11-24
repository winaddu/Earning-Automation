import unittest
from unittest.mock import patch

from tools.intake_experiment_scenario import evaluate_scenario


class ExperimentScenarioIntakeTests(unittest.TestCase):
    def test_current_candidates_remain_blocked_at_h_and_j(self):
        for number in range(1, 6):
            with self.subTest(candidate=number):
                candidate_id = f"F{number}"
                report = evaluate_scenario(candidate_id, "Gumroad direct-link", "10.00", "USD")
                self.assertEqual(candidate_id, report["candidate_id"])
                self.assertEqual("10.00", report["test_price"])
                self.assertEqual("VALIDATE_MORE", report["canonical_outcome"])
                self.assertEqual("HOLD", report["gate_h_status"])
                self.assertEqual("OPEN", report["full_gate_j_status"])
                self.assertEqual(3, len(report["recorded_owner_setup"]))
                self.assertEqual([], report["experiment_payment_evidence_satisfied"])
                self.assertFalse(report["experiment_ready"])
                self.assertFalse(report["build_eligible"])

    def test_other_routes_do_not_inherit_gumroad_evidence(self):
        report = evaluate_scenario("F1", "Other explicit route", "10", "EUR")
        self.assertEqual("Other explicit route", report["selling_route"])
        self.assertEqual([], report["recorded_owner_setup"])
        self.assertFalse(report["experiment_ready"])

    def test_missing_checkpoint_fails_closed(self):
        with patch("tools.intake_experiment_scenario.CHECKPOINT") as checkpoint:
            checkpoint.read_text.side_effect = FileNotFoundError
            report = evaluate_scenario("F1", "Gumroad direct-link", "10", "USD")
        self.assertEqual([], report["recorded_owner_setup"])
        self.assertFalse(report["experiment_ready"])

    def test_invalid_inputs_are_rejected(self):
        for fields in (
            ("F99", "Gumroad direct-link", "10", "USD"),
            ("F1", "", "10", "USD"),
            ("F1", "Gumroad direct-link", "0", "USD"),
            ("F1", "Gumroad direct-link", "NaN", "USD"),
            ("F1", "Gumroad direct-link", "10", "$"),
        ):
            with self.subTest(fields=fields), self.assertRaises(ValueError):
                evaluate_scenario(*fields)
