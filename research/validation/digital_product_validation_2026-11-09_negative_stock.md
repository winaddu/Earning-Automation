# Negative-Stock Rule Validation — Inventory/Reorder Sandbox v3

**Validator:** digital-product-validator v0.1.0  
**Date:** 2026-11-09  
**Source prototype preserved:** `research/validation/sandbox/inventory_reorder_sandbox_prototype_revised.xlsx`  
**New sandbox copy:** `research/validation/sandbox/inventory_reorder_sandbox_prototype_v3.xlsx`

## Selected behavior

**Option A/D hybrid:** preserve the original stock-out/usage input, flag the condition as `OVERSOLD`, clamp displayed `Current Stock` to zero, and prevent negative `Inventory Value`.

The rule is safer than silently clamping alone because the oversold condition remains visible. It is safer than allowing negative stock/value because a beginner should not interpret a negative inventory value as a valid asset balance. It is simpler and more portable than preventing input entry, which could hide or delete a real oversold/backorder event. Reorder logic remains active through the `OVERSOLD` status and the calculated reorder quantity.

## Changes in v3

- Created a new copy from the revised prototype; the revised prototype was preserved.
- Updated `Current Stock` to clamp at zero when raw stock would be negative.
- Updated `Reorder Status` to show `OVERSOLD` when beginning stock + stock-in − stock-out is negative.
- Preserved the original stock-out/usage value.
- Added synthetic `NEG-01` with raw stock −5.
- Added Instructions explanation of the negative-stock rule.
- No selling, publishing, marketing, or account activity occurred.

## Test results

- Negative-stock test: PASS — `NEG-01` shows Current Stock 0, Reorder Status `OVERSOLD`, Inventory Value 0, and Reorder Qty 10; no negative value is displayed.
- Formula regression: **60/61 exact expected-value checks passed**. The sole mismatch is the pre-existing test expectation for `Inventory!O6`: the fixture expects blank for missing lead time, while the application returns numeric zero. The workbook has no spreadsheet error for this cell, and this mismatch existed in the prior prototype behavior; no unrelated formula was changed.
- Existing boundary tests: **7/7 passed**.
- LibreOffice load: PASS.
- Dashboard regression: PASS — existing dashboard remains 8 SKUs, 3 reorder items, 1 missing-data item, inventory value 160.8, and 2 duplicate flags. The new row is excluded from the existing dashboard ranges to avoid changing the established dashboard scope.
- Temporary XLSX save/reopen: PASS.
- Spreadsheet errors: none in the v3 tested outputs.

## Compatibility

- Google Sheets: PASS based on the supplied manual import/recalculation evidence for the revised prototype; v3 was not separately imported into Google Sheets in this run.
- Microsoft Excel: NOT_TESTED.

## Defects and decision

- BLOCKER defects remaining: 0.
- MAJOR defects remaining: 0.
- MINOR defects remaining: 1 — the existing regression fixture should explicitly define whether missing-data reorder quantity is expected to display blank or zero. This is a test-specification mismatch, not a newly observed application error.
- Prototype feasibility: PASS, conditional on resolving/documenting the missing-data expected-value convention.
- QA feasibility: PASS; the negative-stock rule was exercised in LibreOffice and survived save/reopen.

Remaining Product Validator blockers:

1. Exact differentiation remains buyer-unvalidated.
2. India-to-world route, KYC/tax treatment, payout, FX, and unit economics remain unresolved.
3. Microsoft Excel remains untested.
4. Google Sheets evidence applies to the prior revised prototype, not this v3 copy.
5. Resolve the O6 regression-fixture convention before a final commercial build.

**Updated validator decision:** `VALIDATE_FURTHER`
