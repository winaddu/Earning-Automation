# Hermes Candidate and Claim Ledger

## Format

- **Format identifier:** `hermes.candidate-claim-ledger`
- **Version:** `1.0.0`
- **Canonical file:** `candidate_claim_ledger.v1.json`

This local JSON ledger is a traceability layer for existing Hermes research. It does not replace, alter, or reinterpret the historical reports listed in the ledger metadata.

## Records

- `candidates`: one row per candidate, with its historical decision and human approval state.
- `claims`: an imported material claim and its classification. A claim references one candidate and one source.
- `sources`: source metadata as recorded in the evidence register. `UNKNOWN` is an explicit value, never a default for a false or zero value.
- `gates`: unresolved mandatory BUILD-gate work recorded in the finalist escalation gap ledger.

## Validation boundary

`tools/validate_candidate_claim_ledger.py` only reads the ledger and reports deterministic errors and warnings. It never writes, repairs, normalizes, fetches, or changes source data.

Run from the workspace root:

```bash
python3 tools/validate_candidate_claim_ledger.py
python3 -m unittest discover -s tests -p 'test_*.py'
```

## Status vocabulary carried forward

Evidence classifications are preserved from the final evidence register: `VERIFIED_CURRENT`, `VERIFIED_BUT_OLD`, `VERIFIED_CURRENT_AS_RETRIEVED`, `PARTIAL_SUPPORT`, `SECONDARY_ONLY`, `INACCESSIBLE`, `CONTRADICTED`, `UNSUPPORTED`, and `UNKNOWN`.

Candidate decisions remain `VALIDATE`; an unresolved mandatory gate prevents `BUILD`.

Gate states preserve the historical vocabulary: `OPEN`, `PARTIALLY_CLOSED`, `CLOSED`, `CLOSED_FOR_FIRST_PASS_GATE`, `CONDITIONAL_PASS`, `CONDITIONAL_PASS_WITH_HIGHER_QA`, `PASS`, and `UNKNOWN`.
