#!/usr/bin/env python3
"""Assess saved opportunities and prepare an owner-authorized build handoff."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__:
    from .validate_candidate_claim_ledger import DEFAULT_LEDGER, load_ledger, validate_ledger
else:
    from validate_candidate_claim_ledger import DEFAULT_LEDGER, load_ledger, validate_ledger


LEDGER_PATH = Path(__file__).resolve().parents[1] / DEFAULT_LEDGER
CONTRACT_VERSION = "1.0.0"
MANDATORY_GATES = "ABCDEFGHIJ"
CURRENT_EVIDENCE = {"VERIFIED_CURRENT", "VERIFIED_CURRENT_AS_RETRIEVED"}


def validate_evidence(
    references: object, candidate_id: str, claims: dict, sources: dict
) -> tuple[list[dict], str | None]:
    if not isinstance(references, list) or not references or any(
        not isinstance(ref, str) or not ref.strip() for ref in references
    ):
        return [], "Missing or malformed evidence_claim_ids"

    evidence = []
    for ref in dict.fromkeys(references):
        claim = claims.get(ref)
        if claim is None or claim["candidate_id"] != candidate_id:
            return [], f"{ref} is missing or belongs to another candidate"
        source = sources[claim["source_id"]]
        if (
            claim["evidence_classification"] not in CURRENT_EVIDENCE
            or claim["verification_status"] != "DIRECT_PAGE"
            or source["accessibility_status"] != "DIRECT_PAGE"
            or source["access_date"] == "UNKNOWN"
        ):
            return [], f'{ref} ({source["source_id"]}) lacks verified current direct evidence'
        evidence.append({"claim_id": ref, "source_id": source["source_id"]})
    return evidence, None


def next_gates(
    outcome: str, passed: dict, payment_prerequisites_verified: bool, experiment_ready: bool
) -> list[str]:
    """Route saved validation work under contract sections 2, 6, and 8."""
    if outcome != "VALIDATE_MORE":
        return []

    # Owner verification may proceed in parallel. Experiment readiness needs
    # separate confirmation of the approved protocol and disclosed offer.
    owner_checks = ["H"] if "H" not in passed else []
    if not payment_prerequisites_verified:
        owner_checks.append("J")
    if owner_checks:
        return owner_checks
    if "B" not in passed:
        return ["B", *[gate for gate in "CEF" if gate not in passed]] if experiment_ready else []

    # A passed experiment can supply evidence for these remaining checks.
    experiment_checks = [gate for gate in "CEF" if gate not in passed]
    if experiment_checks:
        return experiment_checks
    if "I" not in passed and all(gate in passed for gate in "ABCDEFGH"):
        return ["I"]
    if "J" not in passed:
        return ["J"]
    # No new source work or prototype work is inferred from a missing record.
    return []


def assess_ledger(
    ledger: object,
    *,
    experiment_ready_candidate_ids: frozenset[str] = frozenset(),
) -> list[dict]:
    """Assess ledger evidence and route the next checks.

    Supply experiment-ready IDs only after confirming separate owner approval
    (including the customer commitment) and the offer disclosures in
    sections 5–6. On the J gate, experiment_payment_evidence_claim_ids
    references the owner-verified evidence that the approved offer can
    legally and ethically accept its payment or refundable deposit.
    """
    try:
        validation = validate_ledger(ledger)
    except (TypeError, ValueError) as error:
        raise ValueError(f"Malformed ledger field: {error}") from error
    if validation.errors:
        raise ValueError("\n".join(validation.errors))

    claims = {claim["claim_id"]: claim for claim in ledger["claims"]}
    sources = {source["source_id"]: source for source in ledger["sources"]}
    gates = {gate["gap_id"]: gate for gate in ledger["gates"]}
    assessments = []
    for candidate in ledger["candidates"]:
        candidate_id = candidate["candidate_id"]
        blockers = {}
        gate_evidence = {}
        for letter in MANDATORY_GATES:
            gap_id = f"G-{candidate_id}-{letter}"
            gate = gates.get(gap_id)
            if gate is None or gate["candidate_id"] != candidate_id:
                blockers[letter] = f"Missing gate record ({gap_id})"
                continue
            if gate["gate_status"] != "PASS":
                blockers[letter] = f'{gate["gate_status"]} — {gate["blocker_reason"]}'
                continue

            evidence, error = validate_evidence(
                gate.get("evidence_claim_ids"), candidate_id, claims, sources
            )
            if error:
                blockers[letter] = error
            else:
                gate_evidence[letter] = evidence

        rejected = "REJECT" in (candidate["current_status"], candidate["recommendation"])
        outcome = "VALIDATE_MORE" if blockers else "BUILD_ELIGIBLE"
        if rejected:
            outcome = "REJECT"
        payment_gate = gates.get(f"G-{candidate_id}-J", {})
        payment_evidence = []
        if payment_gate.get("candidate_id") == candidate_id:
            payment_evidence, _ = validate_evidence(
                payment_gate.get("experiment_payment_evidence_claim_ids"),
                candidate_id,
                claims,
                sources,
            )
        payment_prerequisites_verified = "J" in gate_evidence or bool(payment_evidence)
        experiment_ready = (
            outcome == "VALIDATE_MORE"
            and "B" not in gate_evidence
            and "H" in gate_evidence
            and payment_prerequisites_verified
            and candidate_id in experiment_ready_candidate_ids
        )
        assessments.append({
            "candidate_id": candidate_id,
            "name": candidate["name"],
            "outcome": outcome,
            "blocking_gates": blockers,
            "experiment_ready": experiment_ready,
            "next_validation_gates": next_gates(
                outcome, gate_evidence, payment_prerequisites_verified, experiment_ready
            ),
            "gate_evidence": gate_evidence,
            "claims": [
                {"claim_id": claim["claim_id"], "source_id": claim["source_id"]}
                for claim in claims.values()
                if claim["candidate_id"] == candidate_id
            ],
        })
    return assessments


def build_handoff(assessments: list[dict], owner_selection: str | None = None) -> dict | None:
    """Return a handoff only for an explicitly selected eligible candidate."""
    if owner_selection is None:
        return None
    for assessment in assessments:
        if assessment["candidate_id"] == owner_selection:
            if assessment["outcome"] != "BUILD_ELIGIBLE":
                raise ValueError(f'{owner_selection} is {assessment["outcome"]}')
            return {
                "candidate_id": owner_selection,
                "name": assessment["name"],
                "contract_version": CONTRACT_VERSION,
                "gate_evidence": assessment["gate_evidence"],
            }
    raise ValueError(f"Unknown candidate ID: {owner_selection}")


def print_brief(assessments: list[dict]) -> None:
    eligible = sum(item["outcome"] == "BUILD_ELIGIBLE" for item in assessments)
    print(f"Owner decision brief — {eligible} of {len(assessments)} BUILD_ELIGIBLE")
    for item in assessments:
        print(f'\n{item["candidate_id"]} — {item["name"]} — {item["outcome"]}')
        for letter, reason in item["blocking_gates"].items():
            print(f"  Blocking gate {letter}: {reason}")
        print(f'  Next validation gates: {", ".join(item["next_validation_gates"]) or "none"}')
        print(f'  Experiment ready: {"yes" if item["experiment_ready"] else "no"}')
        references = ", ".join(
            f'{claim["claim_id"]} ({claim["source_id"]})' for claim in item["claims"]
        )
        print(f'  Claim references: {references or "none recorded"}')


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", nargs="?", type=Path, default=LEDGER_PATH)
    parser.add_argument("--owner-select", metavar="CANDIDATE_ID")
    args = parser.parse_args(argv)
    try:
        assessments = assess_ledger(load_ledger(args.ledger))
    except (OSError, ValueError) as error:
        print(f"ERROR: Cannot assess ledger: {error}", file=sys.stderr)
        return 2

    print_brief(assessments)
    try:
        handoff = build_handoff(assessments, args.owner_select)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    if handoff is not None:
        print("\nProduct Build handoff")
        print(json.dumps(handoff, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
