# Application-Level QA — Small-business inventory/reorder sandbox prototype

**Validator:** digital-product-validator v0.1.0  
**QA date:** 2026-11-09  
**Original workbook:** `research/validation/sandbox/inventory_reorder_sandbox_prototype.xlsx`  
**Scope:** LibreOffice Calc application QA only. No market research, selling-platform testing, or commercial product creation.

## Execution

The original XLSX was opened in LibreOffice Calc 26.2.6.3 through the UNO interface. The workbook recalculated successfully. A temporary QA copy was saved as XLSX, reopened in Calc, recalculated, and checked. The original workbook was not saved or modified.

## Results

- Original workbook opened: PASS.
- Expected sheets present: PASS — `Instructions`, `Inventory`, `Dashboard`.
- Formula cells evaluated: 61.
- Application formula values: 61/61 correct after independently deriving dashboard expectations from the visible Inventory status/value rows. The prior synthetic test artifact had an incorrect dashboard expectation of five reorder items; the application correctly displayed three (`ZERO-01`, `BELOW-01`, `EXACT-01`). This is a test-fixture expectation defect, not a workbook formula defect.
- Spreadsheet error values: none. No `#REF!`, `#VALUE!`, `#DIV/0!`, `#NAME?`, or other visible error values occurred.
- Inventory workflow: PASS. A temporary change to `Inventory.C2` changed `Inventory.M2` from 0 to 5; the original value was restored and recalculated to 0.
- Boundary behavior: PASS in application — zero stock, below reorder, exact reorder, above reorder, missing lead time, duplicate SKU, and zero quantity displayed the intended states.
- Dashboard: PASS. Counts and total value matched the Inventory sheet: 8 SKUs, 3 reorder items, 1 missing-data item, inventory value 160.8, and 2 duplicate-SKU flags.
- Temporary XLSX save/reopen: PASS. All three sheets remained present and formulas/data remained usable.

## Defects

### MAJOR-001 — Instructions contradict visible input styling

- **Location:** `Instructions` row 3; `Inventory` header/input area `A1:R9`.
- **Observed:** Instructions say to “enter/edit blue input columns,” but the workbook does not visually distinguish input columns from calculated columns; the headers share the same blue style and no input/calculated legend is present.
- **Expected:** A beginner should be able to identify editable inputs, calculated fields, required fields, optional fields, and action outputs without guessing.
- **Reproducibility:** Consistent on every open in LibreOffice Calc.
- **Minimum correction:** Add an explicit input/calculated legend and visually distinguish input cells from formula cells, or rewrite the instructions to identify exact editable columns/cells.

### MAJOR-002 — Inventory headings are clipped by fixed narrow column widths

- **Location:** `Inventory!A1:R1`; all 18 columns have the same approximately 18.29 mm width.
- **Observed:** Long headings such as `Stock-out / Usage`, `Lead Time (days)`, `Usage Rate / day`, `Reorder Status`, and `Duplicate-looking SKU?` cannot be fully read without widening columns or relying on formula-bar text.
- **Expected:** Core headings should be readable on opening, with practical widths or wrapping.
- **Reproducibility:** Consistent on every open in LibreOffice Calc.
- **Minimum correction:** Set per-column widths and/or wrap header text; verify at normal desktop zoom.

No blocker, minor, or cosmetic defects were recorded. The two major defects are usability/layout corrections, not formula or data-integrity failures.

## Cross-application status

- LibreOffice Calc: ACTUALLY_TESTED.
- Microsoft Excel: NOT_TESTED.
- Google Sheets: NOT_TESTED.

## Validator update

- **Prototype feasibility:** PASS, conditional on correcting the two major usability defects. The workbook loads, recalculates, supports the intended workflow, and survives XLSX save/reopen using available LibreOffice resources.
- **QA feasibility:** PASS. Application-level recalculation, workflow mutation/restore, boundary verification, dashboard checks, and save/reopen testing were executed successfully.
- **Creation-resource requirements:** Free spreadsheet tooling and existing AI are sufficient for the prototype; final release still requires human layout review and cross-application testing.
- **Automation feasibility:** FAIL for fully automated operation. Recalculation and regression checks can be automated, but visual layout, input clarity, release approval, and cross-application review require human review.

Differentiation, India-to-world route, and unit-economics conclusions were not changed.

**Updated validator decision:** `VALIDATE_FURTHER`

The prototype is not ready for Product Builder handoff until the two MAJOR usability defects are corrected and re-tested, and Excel/Google Sheets remain untested.
