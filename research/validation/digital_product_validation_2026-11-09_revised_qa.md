# Revised Sandbox QA — Small-business inventory/reorder workbook

**Validator:** digital-product-validator v0.1.0  
**Date:** 2026-11-09  
**Original:** `research/validation/sandbox/inventory_reorder_sandbox_prototype.xlsx`  
**Revised:** `research/validation/sandbox/inventory_reorder_sandbox_prototype_revised.xlsx`

## Scope

Only the two verified MAJOR application-QA defects were corrected:

1. input/calculated/action clarity;
2. clipped Inventory headings.

No calculation logic, market evidence, India route, unit economics, differentiation status, or commercial-product scope was changed.

## Corrections applied

- Added an Instructions-sheet legend for REQUIRED USER INPUT, OPTIONAL USER INPUT, CALCULATED / DO NOT EDIT, and ACTION / REORDER OUTPUT.
- Applied a consistent, accessible visual system with distinct fills and bold labels to required inputs, optional inputs, calculated cells, and reorder/action outputs.
- Added wrapped header text and per-column widths on `Inventory!A1:R1`; increased header row height.
- Preserved the original workbook unchanged.

## Verification

- Formula regression: 61/61 passed; no formula logic was changed.
- Boundary regression: 7/7 passed.
- LibreOffice Calc load: PASS.
- Dashboard: PASS.
- Temporary revised XLSX save/reopen: PASS.
- All expected sheets remained present: Instructions, Inventory, Dashboard.
- No spreadsheet error values observed.
- Original workbook hash remained unchanged: `f3d0496cbd3961739579504bf3fef397468ad09948b277a8bca5a858f68e6b82`.

## Defects after revision

- BLOCKER: 0
- MAJOR: 0
- MINOR: 0
- COSMETIC: 0

## Cross-application status

- LibreOffice Calc: ACTUALLY_TESTED.
- Microsoft Excel: NOT_TESTED.
- Google Sheets: NOT_TESTED.

## Validator update

- Prototype feasibility: PASS.
- QA feasibility: PASS.
- Creation resources: free spreadsheet tooling and existing AI remain sufficient for this sandbox and a controlled prototype; human review remains required for release.
- Automation feasibility: FAIL for fully automated operation because visual review, cross-application testing, release approval, and support still require human review.
- Differentiation, India-to-world route, and unit economics were not changed.

**Updated validator decision:** `VALIDATE_FURTHER`

The revised sandbox has no remaining application-QA defects, but the candidate remains gated by unresolved differentiation, India-to-world route, unit economics, and untested Microsoft Excel/Google Sheets compatibility.
