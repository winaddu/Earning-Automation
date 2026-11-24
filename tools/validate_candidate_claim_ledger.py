#!/usr/bin/env python3
"""Read-only validation for the Hermes candidate-and-claim ledger."""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

DEFAULT_LEDGER = Path("research/ledger/v1/candidate_claim_ledger.v1.json")
REQUIRED_FIELDS = {
    "candidates": ("candidate_id", "name", "product_type", "current_status", "recommendation", "approval_state"),
    "claims": ("claim_id", "candidate_id", "claim", "claim_type", "evidence_classification", "source_id", "materiality", "verification_status"),
    "sources": ("source_id", "url", "source_type", "publication_or_update_date", "access_date", "geography", "accessibility_status"),
    "gates": ("gap_id", "candidate_id", "required_evidence", "gate_status", "blocker_reason"),
}
EVIDENCE_CLASSES = {
    "VERIFIED_CURRENT", "VERIFIED_BUT_OLD", "VERIFIED_CURRENT_AS_RETRIEVED",
    "PARTIAL_SUPPORT", "SECONDARY_ONLY", "INACCESSIBLE", "CONTRADICTED",
    "UNSUPPORTED", "UNKNOWN",
}
CANDIDATE_STATES = {"VALIDATE", "BUILD", "REJECT", "SHORTLIST", "UNKNOWN"}
APPROVAL_STATES = {"HUMAN_APPROVAL_REQUIRED", "APPROVED", "NOT_REQUESTED", "UNKNOWN"}
ACCESSIBILITY_STATES = {"DIRECT_PAGE", "SEARCH_SNIPPET_ONLY", "INACCESSIBLE", "UNKNOWN"}
GATE_STATES = {
    "OPEN", "PARTIALLY_CLOSED", "CLOSED", "CLOSED_FOR_FIRST_PASS_GATE",
    "CONDITIONAL_PASS", "CONDITIONAL_PASS_WITH_HIGHER_QA", "PASS", "UNKNOWN",
}
RESOLVED_GATES = {"CLOSED", "PASS"}
WEAK_EVIDENCE = {"VERIFIED_BUT_OLD", "PARTIAL_SUPPORT", "SECONDARY_ONLY", "INACCESSIBLE", "CONTRADICTED", "UNSUPPORTED", "UNKNOWN"}


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def status(self) -> str:
        if self.errors:
            return "FAIL"
        if self.warnings:
            return "PASS_WITH_GAPS"
        return "PASS"


def is_date_or_unknown(value: object) -> bool:
    if value == "UNKNOWN":
        return True
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value))


def is_http_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def validate_ledger(ledger: object) -> ValidationResult:
    result = ValidationResult()
    if not isinstance(ledger, dict):
        result.errors.append("Ledger root must be a JSON object.")
        return result
    if ledger.get("format") != "hermes.candidate-claim-ledger":
        result.errors.append("Unsupported or missing ledger format.")
    if ledger.get("version") != "1.0.0":
        result.errors.append("Unsupported or missing ledger version.")

    records: dict[str, list[object]] = {}
    for collection in REQUIRED_FIELDS:
        value = ledger.get(collection)
        if not isinstance(value, list):
            result.errors.append(f"{collection} must be a list.")
            records[collection] = []
        else:
            records[collection] = value

    id_keys = {"candidates": "candidate_id", "claims": "claim_id", "sources": "source_id", "gates": "gap_id"}
    ids: dict[str, set[str]] = {}
    for collection, rows in records.items():
        seen: set[str] = set()
        key = id_keys[collection]
        for index, row in enumerate(rows):
            label = f"{collection}[{index}]"
            if not isinstance(row, dict):
                result.errors.append(f"{label} must be an object.")
                continue
            for field_name in REQUIRED_FIELDS[collection]:
                if not isinstance(row.get(field_name), str) or not row[field_name].strip():
                    result.errors.append(f"{label}.{field_name} is required and must be a non-empty string.")
            record_id = row.get(key)
            if isinstance(record_id, str) and record_id:
                if record_id in seen:
                    result.errors.append(f"Duplicate {key}: {record_id}.")
                seen.add(record_id)
        ids[collection] = seen

    for candidate in records["candidates"]:
        if not isinstance(candidate, dict):
            continue
        candidate_id = candidate.get("candidate_id", "<missing>")
        if candidate.get("current_status") not in CANDIDATE_STATES:
            result.errors.append(f"Candidate {candidate_id} has an invalid current_status.")
        if candidate.get("recommendation") not in CANDIDATE_STATES:
            result.errors.append(f"Candidate {candidate_id} has an invalid recommendation.")
        if candidate.get("approval_state") not in APPROVAL_STATES:
            result.errors.append(f"Candidate {candidate_id} has an invalid approval_state.")

    candidate_ids = ids["candidates"]
    source_ids = ids["sources"]
    claims_by_candidate: dict[str, list[dict[str, object]]] = {}
    gates_by_candidate: dict[str, list[dict[str, object]]] = {}
    for claim in records["claims"]:
        if not isinstance(claim, dict):
            continue
        claim_id = claim.get("claim_id", "<missing>")
        candidate_id = claim.get("candidate_id")
        if candidate_id not in candidate_ids:
            result.errors.append(f"Claim {claim_id} references missing candidate {candidate_id}.")
        else:
            claims_by_candidate.setdefault(str(candidate_id), []).append(claim)
        source_id = claim.get("source_id")
        if source_id not in source_ids:
            result.errors.append(f"Claim {claim_id} references missing source {source_id}.")
        if claim.get("evidence_classification") not in EVIDENCE_CLASSES:
            result.errors.append(f"Claim {claim_id} has an invalid evidence_classification.")
        if claim.get("verification_status") not in ACCESSIBILITY_STATES:
            result.errors.append(f"Claim {claim_id} has an invalid verification_status.")
        if claim.get("evidence_classification") in WEAK_EVIDENCE:
            result.warnings.append(f"Claim {claim_id} remains {claim.get('evidence_classification')}.")
        if claim.get("verification_status") in {"SEARCH_SNIPPET_ONLY", "INACCESSIBLE", "UNKNOWN"}:
            result.warnings.append(f"Claim {claim_id} has {claim.get('verification_status')} retrieval.")

    for source in records["sources"]:
        if not isinstance(source, dict):
            continue
        source_id = source.get("source_id", "<missing>")
        if not is_http_url(source.get("url")):
            result.errors.append(f"Source {source_id} has a malformed URL.")
        for field_name in ("publication_or_update_date", "access_date"):
            if not is_date_or_unknown(source.get(field_name)):
                result.errors.append(f"Source {source_id} has malformed {field_name}.")
        if source.get("accessibility_status") not in ACCESSIBILITY_STATES:
            result.errors.append(f"Source {source_id} has an invalid accessibility_status.")
        elif source.get("accessibility_status") in {"SEARCH_SNIPPET_ONLY", "INACCESSIBLE", "UNKNOWN"}:
            result.warnings.append(f"Source {source_id} accessibility is {source.get('accessibility_status')}.")

    for gate in records["gates"]:
        if not isinstance(gate, dict):
            continue
        gap_id = gate.get("gap_id", "<missing>")
        candidate_id = gate.get("candidate_id")
        if candidate_id not in candidate_ids:
            result.errors.append(f"Gate {gap_id} references missing candidate {candidate_id}.")
        else:
            gates_by_candidate.setdefault(str(candidate_id), []).append(gate)
        if gate.get("gate_status") not in GATE_STATES:
            result.errors.append(f"Gate {gap_id} has an invalid gate_status.")
        elif gate.get("gate_status") not in RESOLVED_GATES:
            result.warnings.append(f"Mandatory gate {gap_id} remains {gate.get('gate_status')}: {gate.get('blocker_reason')}")

    for candidate in records["candidates"]:
        if not isinstance(candidate, dict):
            continue
        candidate_id = str(candidate.get("candidate_id", "<missing>"))
        if candidate.get("current_status") == "BUILD" or candidate.get("recommendation") == "BUILD":
            unresolved = [gate for gate in gates_by_candidate.get(candidate_id, []) if gate.get("gate_status") not in RESOLVED_GATES]
            weak = [claim for claim in claims_by_candidate.get(candidate_id, []) if claim.get("evidence_classification") in WEAK_EVIDENCE]
            if unresolved or weak:
                result.errors.append(f"BUILD candidate {candidate_id} lacks sufficient resolved evidence.")
    return result


def load_ledger(path: Path) -> object:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Hermes candidate-and-claim ledger validator.")
    parser.add_argument("ledger", nargs="?", type=Path, default=DEFAULT_LEDGER)
    args = parser.parse_args()
    try:
        ledger = load_ledger(args.ledger)
    except (OSError, json.JSONDecodeError) as error:
        print(f"ERROR: Cannot read ledger: {error}")
        return 2
    result = validate_ledger(ledger)
    print(f"Validation: {result.status}")
    print(f"Errors: {len(result.errors)}")
    print(f"Warnings: {len(result.warnings)}")
    for message in result.errors:
        print(f"ERROR: {message}")
    for message in result.warnings:
        print(f"WARNING: {message}")
    return 2 if result.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
