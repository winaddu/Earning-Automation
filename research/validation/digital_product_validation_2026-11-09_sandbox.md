# Sandbox Prototype Validation — Small-business inventory/reorder workbook

**Validator:** digital-product-validator v0.1.0  
**Date:** 2026-11-09  
**Scope:** Sandbox validation only; same finalist; synthetic data only.

## Prototype

- **Path:** `research/validation/sandbox/inventory_reorder_sandbox_prototype.xlsx`
- **Format:** XLSX workbook with Instructions, Inventory, and Dashboard sheets.
- **Status:** Disposable internal prototype; not branded, published, or treated as a finished product.
- **Synthetic records:** 8 records: ZERO-01, BELOW-01, EXACT-01, ABOVE-01, MISSING-01, two duplicate DUP-01 records, and ZEROQ-01.

The workbook contains formula-driven current stock, usage rate, reorder point, reorder quantity, reorder status, inventory value, duplicate-SKU flag, and dashboard summary. No real customer, supplier, or business data was used.

## Test results

- **Formula tests:** 61 / 61 passed through independent Python calculations and formula-structure inspection.
- **Boundary tests:** 7 / 7 passed independently:
  - zero stock;
  - below reorder point;
  - exactly at reorder point;
  - above reorder point;
  - missing optional lead time;
  - duplicate-looking SKU;
  - zero quantity.
- **Broken formulas found:** None in formula inspection. No circular references or inconsistent row references were detected.
- **Invalid outputs:** None in the independently calculated test set.
- **Confusing inputs:** Input/calculated columns are structurally distinguishable, but visual spreadsheet usability could not be fully validated because the available headless LibreOffice conversion could not load the generated XLSX source.
- **Instructions:** Present and logically consistent with the formulas; independent non-builder usability testing was not completed.

## Compatibility and usability

- **Excel compatibility actually tested:** NO. Excel was not available for execution.
- **Google Sheets compatibility actually tested:** NO. Google Sheets was not opened or accessed.
- **LibreOffice practical test:** Attempted with headless conversion; LibreOffice returned `Error: source file could not be loaded`. Therefore application-level rendering, formula recalculation, and export behavior remain unverified.
- **Usability validation:** FAIL. The structure is understandable from inspection, but application-level opening and non-builder task completion were not verified.

## Findings

### Useful core features

- One-row-per-SKU register.
- Separate beginning stock, stock-in, and stock-out/usage inputs.
- Transparent current-stock calculation.
- Reorder point based on usage rate, lead time, and safety stock.
- Reorder quantity with target-stock and MOQ logic.
- Explicit `MISSING DATA`, `REORDER`, and `OK` states.
- Inventory value calculation.
- Duplicate-SKU warning.
- Simple action-oriented dashboard.
- Start-here instructions and explicit non-promises.

### Unnecessary complexity for the MVP

- Live integrations, barcode scanning, multi-user permissions, automated purchase orders, advanced forecasting, accounting, and multi-channel synchronization.
- These should remain excluded until buyer evidence supports them.

### Differentiation opportunities revealed

The prototype supports a more concrete differentiation hypothesis, but does not prove buyer preference:

1. **Action-first low-complexity workflow:** prioritize “what must I reorder now?” over a large dashboard.
2. **Transparent formula auditability:** show the exact inputs driving reorder status rather than hiding calculations.
3. **Data-hygiene safeguards:** duplicate-looking SKU detection and explicit missing-data states address spreadsheet failure modes.
4. **Beginner-safe onboarding:** synthetic examples, blank-state guidance, and a short setup sequence can reduce configuration friction.
5. **No-integration/offline-friendly positioning:** useful for small sellers who do not want a full inventory system, but still requires buyer validation.

These are prototype-derived product hypotheses, not verified market differentiation.

## Resource and automation update

- **Creation resources:** Free spreadsheet-compatible tooling and existing AI are sufficient to generate the structure and test cases. A reliable spreadsheet application is still required for final QA.
- **Paid tools required for prototype:** NO.
- **Automation after prototype:** FAIL for fully automated operation. Formula generation, test-case generation, packaging, and documentation drafting can be automated; application compatibility, visual QA, independent user testing, release approval, and support remain human-review-required.

## Decision impact

The sandbox reduced formula-design uncertainty but did not close the critical application-compatibility or buyer-usability gaps. India-to-world route and unit-economics requirements were not weakened or re-evaluated by this prototype.

**Updated validator decision:** `VALIDATE_FURTHER`

Remaining blockers:

1. Verify the workbook in an actual Excel-compatible environment.
2. Verify the workbook in Google Sheets.
3. Complete non-builder task testing.
4. Validate the narrow seller-segment differentiation hypothesis.
5. Preserve the previous unresolved India payout/KYC/tax and unit-economics blockers.
