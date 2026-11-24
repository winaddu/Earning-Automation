# Digital Product Validation — Small-business inventory/reorder workbook

**Validator:** digital-product-validator v0.1.0  
**Access date:** 2026-11-09  
**Scope:** DIGITAL-PRODUCTS-ONLY; only the current top-ranked finalist was evaluated.  
**Decision:** `VALIDATE_FURTHER`

## 1. Inputs and scope gate

Inputs read before validation:

- `research/reports/digital_product_market_research_2026-11-09_escalated_final.md`
- `research/reports/digital_product_market_research_2026-11-09_escalated_evidence.md`
- `research/reports/digital_product_market_research_2026-11-09_escalated_audit.md`
- `research/reports/digital_product_market_research_2026-11-09_finalist_escalation_gap_ledger.md`
- `research/reports/digital_product_market_research_2026-11-09_automation_audit.md`
- `research/reports/marketplace_competitor_intelligence_2026-11-09.md`
- `research/reports/digital_product_pricing_feasibility_2026-11-09.md`
- `research/reports/digital_product_market_research_2026-11-09_final_evidence.md`

The Market Researcher finalist score was 27/35 and prior state was VALIDATE. No broad discovery, unrelated comparison, account creation, purchase, publication, customer contact, or full product creation was performed.

## 2. Exact product definition

**Proposed product:** a Google Sheets/Excel small-business inventory and reorder workbook containing a SKU/item register, stock ledger, sales/usage log, supplier and lead-time fields, reorder-point calculation, reorder-status view, simple dashboard, and printable setup instructions.

**Exact target buyer:** owner-operators of small product businesses with a limited-to-moderate catalog and no inventory-management integration: small retailers, makers, resellers, and micro e-commerce sellers who currently track stock manually in notes, basic spreadsheets, or fragmented records.

**Exact job/problem:** identify what is currently low, estimate when replenishment is needed using recent usage/sales and supplier lead time, and reduce avoidable stockouts or late reorders without learning a full inventory system.

**MVP boundary:** one workbook with editable sample data, one clear input workflow, transparent formulas, reorder point/status output, and instructions. Excludes live store integrations, barcode scanning, multi-user permissions, accounting, purchase-order automation, demand forecasting, tax/accounting advice, and guaranteed stockout prevention.

**Required features:**

1. Instructions / start-here sheet.
2. SKU register: SKU, item name, category, supplier, unit cost, lead time, MOQ, target stock, active/inactive.
3. Stock movement or sales log with date, SKU, quantity in/out, and validation.
4. Current-stock calculation.
5. Average daily/weekly usage calculation using an explicit selectable window.
6. Reorder-point formula using usage rate × lead time plus optional safety stock.
7. Reorder quantity or suggested order quantity with a stated rule.
8. Status labels such as OK, WATCH, REORDER, and INVALID/MISSING DATA.
9. Dashboard/filter view for items needing action.
10. Printable/export-friendly reorder list.
11. Example data and blank-state behavior.
12. Formula-protection or clearly marked formula cells.

**Explicit non-promises:** no claim of professional supply-chain optimization, guaranteed savings, guaranteed stockout prevention, accurate forecasting for highly seasonal demand, or compatibility with every spreadsheet locale/application.

## 3. Demand and pain validation carried forward

Market Researcher evidence supports the operational problem but not product sales or profitability. Evidence included a 2026 vendor-published inventory benchmark, current small-business community reports about stockouts/reordering, current reorder-point tools, and current inventory-template activity. Limitations remain vendor-selection bias, anecdotal evidence, no independently verified paid-template sales, and incomplete buyer geography.

The finalist report observed comparable prices of USD 2.29–24.99, with escalation examples at USD 12.00 and USD 19.99. These are listing prices, not willingness-to-pay or sales evidence.

## 4. Differentiation validation

**Result: FAIL for readiness; differentiation remains a hypothesis.**

Known common competitor/substitute features:

- stock list or SKU table;
- inventory totals and low-stock alerts;
- sales/usage entry;
- reorder-point or days-remaining calculations;
- dashboards and filters;
- Google Sheets/Excel delivery;
- low prices and free templates/tools;
- full software substitutes with integrations.

Possible meaningful differentiation, not yet buyer-validated:

- a narrowly defined seller segment;
- low-complexity workflow with only the minimum operational inputs;
- transparent, inspectable formulas rather than opaque automation;
- no-integration/offline-friendly use;
- strong blank-state/error handling and setup guidance;
- region-neutral units, currency, date, and supplier fields.

Cosmetic styling, extra tabs, colors, or generic AI wording are not differentiation. The critical unresolved question is which exact seller segment has a painful enough workflow gap and prefers a workbook over free templates or software. A short buyer test/interview or narrowly targeted pre-build evidence step is required before BUILD.

## 5. Prototype feasibility

**Result: CONDITIONAL / FAIL for readiness.** A disposable sandbox prototype is feasible but was not created because the input instruction permits one only when explicitly required for feasibility/QA; this validation can define the prototype and QA without creating the commercial product.

| Requirement | Classification | Finding |
|---|---|---|
| Workbook structure and formulas | AVAILABLE_NOW | Existing AI plus spreadsheet knowledge can draft it; every formula must be manually tested. |
| Google Sheets build | AVAILABLE_NOW | Free Google Sheets path is plausible; account-level access was not opened. |
| Excel/XLSX export | LEARNABLE | Cross-format behavior and formula compatibility need testing. |
| LibreOffice check | FREE_TOOL_REQUIRED | Useful independent compatibility check. |
| Data validation/dropdowns | AVAILABLE_NOW | Standard spreadsheet feature; verify exported behavior. |
| Visual layout and instruction writing | AVAILABLE_NOW | AI can assist; human review remains required. |
| Formula auditing | LEARNABLE | Requires test-case design and spreadsheet inspection. |
| Automated regression tests | FREE_TOOL_REQUIRED | Optional Python/openpyxl or LibreOffice headless checks; not yet implemented. |
| Store/payment setup | UNKNOWN | Requires live eligibility and KYC verification; no account opened. |
| Tax/GST treatment | UNKNOWN | Platform pages do not establish this owner’s complete Indian tax position. |
| Paid design/spreadsheet software | UNKNOWN | Not required for a prototype, but final route and quality needs may change this. |
| Specialist supply-chain review | UNKNOWN | Not essential for a basic tracker, but needed if claims expand toward forecasting or professional advice. |

Smallest testable prototype: one SKU register, one movement log, one calculation sheet, one reorder view, 15–20 seeded rows, 10 invalid/edge cases, and one-page instructions.

## 6. Concrete QA and correctness gate

A product-builder handoff must not occur until these checks pass:

- Add stock, subtract sale/usage, and verify current stock against hand calculations.
- Verify reorder point for zero usage, positive usage, long lead time, zero lead time, missing lead time, and fractional quantities.
- Verify MOQ/order-quantity rounding and document the rule.
- Verify blank, negative, text, duplicate-SKU, and unknown-SKU inputs produce a visible error or safe result.
- Verify dates outside the selected usage window do not alter the intended rate.
- Verify filters, dropdowns, frozen headers, and protected formula cells.
- Verify formulas survive Google Sheets -> XLSX export and open in Excel and LibreOffice where supported.
- Verify no `#REF!`, `#VALUE!`, `#DIV/0!`, circular reference, broken link, hidden dependency, or stale sample-data result remains.
- Verify blank-state workbook is understandable without the creator present.
- Verify dashboard totals equal source-table totals.
- Verify printable/exported reorder list is legible.
- Verify a non-builder can complete: add SKU, log movement, identify reorder item, and interpret next action using instructions only.
- Verify desktop readability; mobile use should support viewing and basic row entry, but advanced editing is not promised unless tested.

**QA result:** FAIL until an actual prototype has been exercised and independently instruction-tested. Formula/data correctness is a critical unowned test dependency today.

## 7. Documentation required

Include a start-here page, copy/make-a-copy instructions, input-vs-formula legend, field definitions, reorder-point explanation, usage-window explanation, MOQ and safety-stock rules, example workflow, troubleshooting table, compatibility notes, blank-state instructions, backup/versioning advice, and a clear disclaimer that outputs depend on complete and accurate buyer-entered data.

## 8. India-to-world routes

| Route | Current evidence | Status |
|---|---|---|
| Gumroad direct link | Official fee page states 10% + USD 0.50 direct fee, with separate card processing 2.9% + USD 0.30; official payout page lists India bank payouts in INR, Tuesday payout day, USD 100 standard minimum, 7-day holding period, local-currency conversion at sale-time exchange rate, and KYC/identity/address checks. | **Plausible, not fully verified for this owner**; account approval, exact seller tax treatment, bank costs, and live payout activation remain unresolved. |
| Lemon Squeezy | Official docs state 5% + USD 0.50 plus 1.5% international payment fee; India bank setup is invite-only through Stripe; otherwise PayPal payout is required. Payouts are twice monthly, held 13 days, minimum USD 50; conversion/payout fees vary. | **Conditional / unresolved**; India route depends on PayPal or pre-approved Stripe and live KYC. |
| Payhip + supported gateway | Official Payhip pricing states Free plan is USD 0/month + 5% transaction fee; processor fees remain additional. Payhip lists Razorpay among supported gateways. | **Plausible, not sufficiently verified**; Razorpay onboarding, exact fees, KYC, settlement currency/timing, and eligibility remain unknown. |
| Etsy | Official Etsy India page requires valid regular GSTIN, Payoneer, one-time USD 10 setup fee, international-only new shops, and USD deposits to Payoneer; India processing fee is 5% + INR 25, apart from other Etsy fees. | **FAIL for current owner** because no GSTIN is held and Etsy onboarding is blocked. |

Current best route hypothesis is direct Gumroad or Payhip, but no route is a verified start-now approval until account-level eligibility/KYC is checked by the owner at the human gate.

## 9. Economics

**Verified unit economics result: UNKNOWN; economics gate FAIL.**

Gumroad direct-card arithmetic, before seller tax, payout FX/bank costs, refunds, chargebacks, support, and production time:

- USD 5 sale -> USD 3.56
- USD 10 sale -> USD 7.91
- USD 20 sale -> USD 16.62
- USD 25 sale -> USD 20.98

These are fee-only scenarios, not estimated net receipts, forecasts, or profit. They use the documented formula `price - (10%*price + 0.50) - (2.9%*price + 0.30)`.

Lemon Squeezy fee-only international card scenarios before payout costs/taxes/other unresolved items:

- USD 5 -> USD 4.25
- USD 10 -> USD 9.00
- USD 20 -> USD 18.50
- USD 25 -> USD 23.25

No numeric INR equivalent is reported. A date-specific USD/INR rate for 2026-11-09 was not established in the supplied or validated evidence. Gumroad says conversion uses the sale-time rate; Lemon Squeezy says bank payouts use the mid-market rate at payout; Etsy pays USD to Payoneer and conversion/withdrawal fees may apply. Therefore estimated net receipt per sale is `UNKNOWN`.

## 10. Automation feasibility

| Activity | Classification | Boundary |
|---|---|---|
| Product creation | HUMAN_REVIEW_REQUIRED | AI can draft formulas/docs; owner must approve structure and claims. |
| Personalization | AUTOMATABLE | Duplicate/template setup and controlled field changes can be scripted. |
| QA | HUMAN_REVIEW_REQUIRED | Automated checks assist, but spreadsheet behavior and buyer usability need human tests. |
| Packaging | AUTOMATABLE | Export, ZIP, naming, and checksum steps can be scripted after approval. |
| Listing generation | AUTOMATABLE | AI can draft copy from approved facts; owner approves claims/pricing. |
| SEO copy | AUTOMATABLE | Drafting is automatable; unsupported claims require rejection. |
| Marketing assets | HUMAN_REVIEW_REQUIRED | Generation can be automated, but licensing, accuracy, and brand review remain. |
| Delivery | AUTOMATABLE | Platform delivery can be automatic after setup. |
| Customer support | HUMAN_REVIEW_REQUIRED | Common replies can be templated; edge cases and refunds need human action. |
| Updates | HUMAN_REVIEW_REQUIRED | Formula changes require regression QA and release approval. |
| Performance analysis | HUMAN_REVIEW_REQUIRED | Data collection can be automated; interpretation and decisions need review. |

Automation feasibility is **PARTIAL**, therefore the requested binary summary is FAIL for fully automated operation. The human boundary is product definition, formula/compatibility QA, legal/tax/platform decisions, release approval, customer exceptions, and updates.

## 11. Risks and unresolved blockers

- Differentiation is not evidence-backed for one exact seller segment.
- No independent prototype QA has been completed.
- Cross-application formula behavior is unknown.
- Buyer geography and paid-template sales are unknown.
- Gumroad/Payhip/Lemon live approval, KYC, payout, bank charges, FX, and tax treatment are not fully established.
- GSTIN and registered-business requirements are route- and activity-dependent; overall status remains UNKNOWN, not NO.
- Spreadsheet data quality is a buyer risk; incorrect inputs can produce incorrect reorder decisions.
- Support burden may be meaningful because buyers vary in Excel/Sheets locale, date, decimal, and formula compatibility.
- Privacy risk exists if buyers enter supplier, sales, or cost data; provide local-use and backup guidance and avoid collecting buyer data unless necessary.
- Licensing risk applies to fonts, icons, sample data, copied templates, and any third-party assets.
- Legal risk increases if marketing claims imply forecasting, savings, compliance, or professional supply-chain advice.

## 12. Decision

`VALIDATE_FURTHER`

The product is buildable in principle with free tools, but it does not meet READY_FOR_PRODUCT_BUILDER because differentiation, prototype QA, complete route eligibility, and sufficiently complete unit economics remain unresolved. Human approval is still required before any prototype creation, account opening, spending, publishing, or customer contact.
