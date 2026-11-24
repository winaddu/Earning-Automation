#!/usr/bin/env python3
"""Evaluate one proposed experiment scenario against the saved project evidence."""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import Decimal

if __package__:
    from .select_opportunity import LEDGER_PATH, assess_ledger, load_ledger
else:
    from select_opportunity import LEDGER_PATH, assess_ledger, load_ledger


CHECKPOINT = LEDGER_PATH.parents[2] / "validation/owner_operational_state_2026-11-18.md"
GUMROAD_SETUP = {
    "Existing Gumroad account": "- The owner already has an existing Gumroad account.",
    "Gumroad KYC complete/ready": "- Gumroad KYC is complete/ready.",
    "Gumroad payout setup complete/ready": "- Gumroad payout setup is complete/ready.",
}
OWNER_APPROVALS = [
    "Participant outreach and channel",
    "Exact test price and currency",
    "Refund terms",
    "Data handling",
    "Selling and payment route",
    "Any customer commitment",
]
OFFER_DISCLOSURES = [
    "Exact offer scope",
    "No hiring or outcome promises",
    "Delivery timing",
    "Refund conditions",
    "Validation pre-order disclosure if no finished product exists",
]


def evaluate_scenario(candidate_id: str, selling_route: str, test_price: str, currency: str) -> dict:
    """Assess the four inputs without treating submission as owner authorization."""
    if not candidate_id.strip() or not selling_route.strip():
        raise ValueError("candidate_id and selling_route must be explicit")
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", test_price) or Decimal(test_price) <= 0:
        raise ValueError("test_price must be a positive decimal amount")
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency must be an explicit three-letter uppercase currency code")

    assessments = assess_ledger(load_ledger(LEDGER_PATH))
    candidate = next((row for row in assessments if row["candidate_id"] == candidate_id), None)
    if candidate is None:
        raise ValueError(f"Unknown candidate ID: {candidate_id}")

    owner_setup = []
    if selling_route.strip().casefold() == "gumroad direct-link":
        try:
            checkpoint_lines = CHECKPOINT.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            checkpoint_lines = []
        owner_setup = [
            {
                "requirement": requirement,
                "status": "OWNER_REPORTED",
                "artifact": str(CHECKPOINT),
                "claim_ids": [],
                "source_ids": [],
            }
            for requirement, statement in GUMROAD_SETUP.items()
            if statement in checkpoint_lines
        ]

    # Canonical evidence has no offer-scoped approval or payment record keyed
    # to these four inputs. Candidate-level gate attestations and the saved
    # account checkpoint cannot establish coverage for an arbitrary offer.
    missing_h = [
        "Owner approval and current usability of the explicit route for this offer",
        "Route eligibility and applicable KYC requirements for this offer",
        "Payout route and settlement currency for this offer",
        "Handling of the intended buyer countries and currencies",
        "Privacy and data handling for this offer",
        "Applicable tax treatment and route-specific FX/bank facts",
        "Verification that no mandatory compliance blocker remains",
    ]
    missing_payment = [
        "Owner-verified ability to accept the exact price and currency from the intended buyers",
        "Owner-verified refund workflow and terms for the proposed payment or refundable deposit",
        "Owner-verified route and payment/economics facts needed for legal and ethical acceptance",
    ]
    blockers = [
        *(f"Gate H: {requirement}" for requirement in missing_h),
        *(f"Experiment payment: {requirement}" for requirement in missing_payment),
        *(f"Owner approval: {approval}" for approval in OWNER_APPROVALS),
        *(f"Offer disclosure: {disclosure}" for disclosure in OFFER_DISCLOSURES),
    ]
    if candidate["outcome"] != "VALIDATE_MORE":
        blockers.append(f'Canonical candidate outcome is {candidate["outcome"]}')

    return {
        "candidate_id": candidate["candidate_id"],
        "name": candidate["name"],
        "canonical_outcome": candidate["outcome"],
        "selling_route": selling_route,
        "test_price": test_price,
        "currency": currency,
        "gate_h_status": "HOLD",
        "canonical_gate_h_blocker": candidate["blocking_gates"].get("H"),
        "gate_h_missing_requirements": missing_h,
        "recorded_owner_setup": owner_setup,
        "experiment_payment_evidence_satisfied": [],
        "experiment_payment_evidence_missing": missing_payment,
        "owner_approvals_required": OWNER_APPROVALS,
        "offer_disclosures_required": OFFER_DISCLOSURES,
        "experiment_ready": False,
        "experiment_readiness_blockers": blockers,
        "full_gate_j_status": "PASS" if "J" in candidate["gate_evidence"] else "OPEN",
        "canonical_gate_j_blocker": candidate["blocking_gates"].get("J"),
        "build_eligible": candidate["outcome"] == "BUILD_ELIGIBLE",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("candidate_id", "selling_route", "test_price", "currency"):
        parser.add_argument(field)
    try:
        result = evaluate_scenario(**vars(parser.parse_args()))
    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
