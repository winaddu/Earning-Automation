"""Run the local Hermes owner decision workflow."""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from tools.select_opportunity import LEDGER_PATH, assess_ledger, load_ledger, print_brief


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        assessments = assess_ledger(load_ledger(LEDGER_PATH))
    except (OSError, ValueError) as error:
        print(f"ERROR: Cannot assess saved evidence: {error}", file=sys.stderr)
        return 2

    print_brief(assessments)
    print()
    if any(row["outcome"] == "BUILD_ELIGIBLE" for row in assessments):
        print("Next step: Review the eligible candidates and record the owner's selection.")
    elif any(set(row["next_validation_gates"]) & {"H", "J"} for row in assessments):
        print("Workflow paused at owner verification.")
        print("Next step: Confirm one candidate ID, proposed selling route, and test price with currency.")
        print("Review the saved owner checkpoint:")
        print(PROJECT_ROOT / "research/validation/owner_operational_state_2026-11-18.md")
    else:
        print("Workflow paused. Review the decision brief for pending validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
