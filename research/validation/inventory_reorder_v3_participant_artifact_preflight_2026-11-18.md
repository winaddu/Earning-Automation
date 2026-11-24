# Inventory v3 participant artifact preflight

**NON-CANONICAL · INTERNAL ONLY · 2026-11-18 IST**

## A. File identity

Both original XLSX archives passed ZIP integrity inspection. All times are IST.

| Original absolute path | Bytes | Modified | Metadata changed | Birth | SHA-256 |
|---|---:|---|---|---|---|
| /run/media/admin-ubuntu/WORK/WORKSTATIONS/Hermes-Earning-Project/research/validation/sandbox/inventory_reorder_sandbox_prototype_v3.xlsx | 12046 | 2026-11-10 08:45:51.835592700 | 2026-11-10 08:45:51.836592700 | 2026-11-10 08:45:51.788592300 | dbb8847e66e579419dbd6e7b81aab3c808077eb7132093f6f61a88de17e9ee01 |
| /run/media/admin-ubuntu/WORK/WORKSTATIONS/Hermes-Earning-Project/research/validation/sandbox/inventory_reorder_sandbox_prototype_v3_qa_copy.xlsx | 12035 | 2026-11-10 08:45:56.389631200 | 2026-11-10 08:45:56.389631200 | 2026-11-10 08:45:56.389631200 | 9f3f6ba5886668092fe996d3c485a1b93b597fb0b7d93e37f68672a3e2ba26d8 |

## B–C. Scored cases

**BELOW-01, Inventory row 3:** REORDER now, 6 units. Current stock 4 is below the reorder point of approximately 13.43.

**NEG-01, Inventory row 10:** OVERSOLD. Flag or reconcile the oversell and act on the reorder alert. The workbook suggests 10 units. Beginning stock 5, blank stock-in, and stock-out 10 yield raw stock −5 and displayed stock 0.

Formulas and cached values below are identical in both originals. Formula text includes the stored XLSX function prefix.

| Inventory cell | Formula | Saved value |
|---|---|---|
| M3 | `=MAX(0,C3+D3-E3)` | 4 |
| N3 | `=IF(OR(G3="",I3=""),"",H3*G3+I3)` | 13.4285714285714 |
| O3 | `=IF(OR(M3="",J3="",K3=""),"",MAX(0,_xlfn.CEILING.MATH(J3-M3,K3)))` | 6 |
| P3 | `=IF(C3+D3-E3<0,"OVERSOLD",IF(OR(G3="",N3=""),"MISSING DATA",IF(M3<=N3,"REORDER","OK")))` | REORDER |
| M10 | `=MAX(0,C10+D10-E10)` | 0 |
| N10 | `=IF(OR(G10="",I10=""),"",H10*G10+I10)` | 9.14285714285714 |
| O10 | `=IF(OR(M10="",J10="",K10=""),"",MAX(0,_xlfn.CEILING.MATH(J10-M10,K10)))` | 10 |
| P10 | `=IF(C10+D10-E10<0,"OVERSOLD",IF(OR(G10="",N10=""),"MISSING DATA",IF(M10<=N10,"REORDER","OK")))` | OVERSOLD |

## D. Saved O5–O9 comparison

| Inventory cell | Formula in both originals | v3 cache | QA copy cache |
|---|---|---|---|
| O5 | `=IF(OR(M5="",J5="",K5=""),"",MAX(0,_xlfn.CEILING.MATH(J5-M5,K5)))` | #VALUE! (error) | 0 (numeric) |
| O6 | `=IF(OR(M6="",J6="",K6=""),"",MAX(0,_xlfn.CEILING.MATH(J6-M6,K6)))` | #VALUE! (error) | 0 (numeric) |
| O7 | `=IF(OR(M7="",J7="",K7=""),"",MAX(0,_xlfn.CEILING.MATH(J7-M7,K7)))` | #VALUE! (error) | 0 (numeric) |
| O8 | `=IF(OR(M8="",J8="",K8=""),"",MAX(0,_xlfn.CEILING.MATH(J8-M8,K8)))` | #VALUE! (error) | 0 (numeric) |
| O9 | `=IF(OR(M9="",J9="",K9=""),"",MAX(0,_xlfn.CEILING.MATH(J9-M9,K9)))` | #VALUE! (error) | 0 (numeric) |

The saved errors are a file-level cache issue. The bundled Calc test recalculated all five cells to 0 in the v3 output.

## E. Missing lead time

MISSING-01, Inventory row 6, has blank G6. N6 returns blank and P6 reports MISSING DATA. O6 checks M6, J6 and K6 for blanks and does not check G6. Those inputs are 17, 10 and 1, so the formula takes the quantity branch and the tested runtime returns numeric 0. The historical QA fixture expected blank for O6, creating the one reported mismatch. Neither scored task depends on O6.

## F. Dashboard scope

The Dashboard formulas are B3 `COUNTA(Inventory!A2:A9)`, B4 `COUNTIF(Inventory!P2:P9,"REORDER")`, B5 `COUNTIF(Inventory!P2:P9,"MISSING DATA")`, B6 `SUM(Inventory!Q2:Q9)`, and B7 `COUNTIF(Inventory!R2:R9,"CHECK DUPLICATE")`. NEG-01 occupies Inventory row 10 and is outside every range. Restrict participant scoring to the Inventory sheet unless dashboard behavior is separately validated.

## G–H. Runtime and temporary-copy results

- System LibreOffice 26.2.6.3 is installed without the Calc package. Both temporary inputs failed to load through its headless conversion. No installed Excel or other interactive spreadsheet application was verified.
- The bundled headless Calc runtime, LibreOfficeDev 26.8.0.0.alpha0, successfully opened and exported both temporary inputs. Separate temporary roundtrip exports reopened both outputs. The v3 conversion changed O5–O9 from cached errors to numeric zero, which confirms recalculation of those cells. Both outputs and both reopened exports retained the correct scored values and dashboard totals, and no cached Inventory error cells were found in those outputs.
- The direct UNO hard-recalc connection attempt timed out. Verification relies on the headless XLSX conversion and reopen evidence above. No participant-facing interactive workflow was tested.

## I–K. Freeze decision

- **v3 original — HOLD_WORKBOOK_DEFECT.** The source still ships with five saved error values. The bundled runtime clears them, but a viewer or other runtime may render them as saved.
- **v3 QA copy — HOLD_RUNTIME_VERIFICATION.** The tested machine conversion and reopen preserved both scored cases, and the original has clean O5–O9 caches. It is the stronger candidate, pending an interactive check of this exact existing file in the spreadsheet app participants would use.
- **Recommendation — HOLD.** Verify the QA copy opens, recalculates and is usable from its Instructions and Inventory sheets in the actual participant runtime. Keep the O6 display convention outside scoring and the NEG-01 task on the Inventory sheet.

## L. Preservation

Both original SHA-256 hashes matched before and after. All conversion files were temporary and outside the project. No original workbook, outreach, participant data or gate state was changed.
