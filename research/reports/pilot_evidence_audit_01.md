# Pilot Evidence Audit 01

**Audited file:** `research/raw/pilot_opportunities_01.md`  
**Audit date:** November 9, 2026  
**Scope:** Audit only. No new opportunity research, scoring, ranking, shortlisting, product creation, publication, or replacement of weak evidence was performed.

## Classification rules

- **VERIFIED_SOURCE:** The accessed source supports the factual claims attached to it, including the relevant category, feature, price, or marketplace-observation claims.
- **PARTIAL_SUPPORT:** The source is accessible and supports some attached claims, but one or more exact figures, prices, review counts, interpretations, or time-sensitive details are not fully supported by the current page.
- **INACCESSIBLE:** The source could not be accessed with the available web tools.
- **CLAIM_NOT_SUPPORTED:** The source was accessed, but it does not support the attached factual claim.

## Source-by-source audit

| Source ID | URL | Used for | Status | Audit findings |
|---|---|---|---|---|
| 1 | https://www.etsy.com/market/wedding_digital_planner | Wedding category size, wedding-planner features, visible review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 5,000+ items, spreadsheet/binder formats, wedding-planning features, visible prices, and visible review metadata. The exact review-count examples in the pilot changed or do not match the current page, so those numbers are not fully reproducible from the audit access. |
| 2 | https://www.etsy.com/market/digital_meal_planner_and_grocery_list | Meal-planner category size, features, formats, review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 5,000+ items, meal/grocery features, Google Sheets and printable formats, visible review metadata, and visible prices. Several exact review counts and prices in the pilot differ from the current page, so the time-sensitive figures require rechecking. |
| 3 | https://www.etsy.com/market/budget_planners | Budget category size, paycheck/biweekly features, review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 5,000+ items, paycheck/biweekly budgeting, bill/debt tracking, visible review metadata, and visible prices. Some exact review-count and price examples in the pilot differ from the current page. |
| 7 | https://www.etsy.com/market/digital_wedding_planners | Additional wedding alternatives, features, review counts, prices | PARTIAL_SUPPORT | The page is accessible and strongly supports the existence of spreadsheet, Canva, binder, GoodNotes, guest-list, budget, seating, timeline, and itinerary alternatives. The exact review-count and price examples recorded in the pilot are time-sensitive and do not all match the current page. |
| 5 | https://www.etsy.com/market/digital_planners_for_teachers | Teacher category size, formats, features, review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 5,000+ items, Google Sheets/GoodNotes/PDF-style alternatives, lesson-plan/gradebook/attendance features, visible review metadata, and prices. Exact counts and prices have changed from those recorded in the pilot. |
| 6 | https://www.etsy.com/market/freelance_onboarding_template | Freelancer category size, onboarding features, alternatives, review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 3,000+ items, intake/welcome/kickoff/checklist/tracker alternatives, role-specific variants, visible review metadata, and prices. Some exact review counts and prices in the pilot differ from the current page. |
| 8 | https://www.etsy.com/market/teacher_planners | Related teacher-planner category, features, review counts, prices | PARTIAL_SUPPORT | The page is accessible and supports 5,000+ items, lesson planning, gradebook, attendance, classroom organization, multiple formats, and visible prices/review metadata. The pilot's exact examples such as 12.6k, 829, and 8k are not all reproduced by the current page; current displayed values differ. |
| 9 | https://www.etsy.com/market/digital_planner_with_meal_plan | Meal-planner alternatives, formats, features, pricing | VERIFIED_SOURCE | The page is accessible and supports meal-planner, grocery-list, Google Sheets/Excel, GoodNotes, automated-shopping-list, and visible pricing claims at the level used in the pilot. Exact prices remain time-sensitive marketplace observations. |
| 10 | https://www.etsy.com/market/meal_digital_planner | Meal-planner alternatives, formats, features, pricing | VERIFIED_SOURCE | The page is accessible and supports meal-planner, grocery-list, GoodNotes, Google Sheets, budget/productivity variants, visible review metadata, and visible pricing claims at the level used in the pilot. |
| 11 | https://www.etsy.com/market/meal_planner_and_pantry_planner | Pantry, grocery, recipe, spreadsheet alternatives and pricing | VERIFIED_SOURCE | The page is accessible and supports Google Sheets/Excel, automated grocery lists, recipe/pantry features, printable alternatives, and the visible price range used in the pilot. |
| 12 | https://www.etsy.com/market/budget_planner | Additional budget alternatives, paycheck/bill/debt features, pricing | PARTIAL_SUPPORT | The page is accessible and supports budget spreadsheets, paycheck budgeting, bill/debt tracking, ADHD-positioned listings, visible review metadata, and visible pricing. Exact figures and the full price range in the pilot are time-sensitive and require rechecking against the page version captured at the original run. |

## Flagged issues

### Unsupported or weakly supported numbers

- The pilot records many exact review counts. Current Etsy pages show changed values for several of those listings. Review counts are dynamic marketplace metadata and should be treated as retrieval-time observations, not stable facts.
- The category-level `5,000+ items` and `3,000+ items` observations are supported by the accessed pages, but they are also dynamic and should retain a retrieval date.
- No audited source supports sales volume, revenue, conversion rate, profitability, or causal demand. The pilot correctly states these limitations in most places; those claims remain UNKNOWN rather than verified commercial outcomes.

### Unsupported or weakly supported pricing claims

- The audited pages support the existence of public prices and broad price observations, but exact price ranges in the pilot cannot be treated as current because Etsy prices and promotions have changed.
- Sale prices and original prices are displayed together on many listings. A range should specify whether it refers to sale price, original price, or both.
- No audited source supports willingness to pay, margins, or profitability. Public listing prices are not proof of those outcomes.

### Unsupported or weakly supported demand claims

- Marketplace category size, product variety, review counts, and visible listings support marketplace activity signals only.
- The sources do not directly establish customer problem severity, search demand, recurring questions, buyer complaints, customer demographics, conversion, or causal demand.
- The pilot's customer-problem interpretations are appropriately labeled SUPPORTED or UNKNOWN in many places, but each opportunity still needs independent problem evidence before stronger conclusions are made.

### Unsupported or weakly supported competitor claims

- The Etsy pages support visible comparable products, common features, formats, and displayed prices.
- They do not support claims about competitor strengths, weaknesses, market share, sales, quality, customer satisfaction, or profitability unless those claims are independently sourced.
- Statements such as “highly competitive” are reasonable marketplace interpretations, but should remain SUPPORTED rather than VERIFIED.

### Duplicated or overlapping sources

There are no exact duplicate URLs in the pilot's source list. There is substantial overlapping evidence:

- Sources 1 and 7 both cover wedding digital planners.
- Sources 5 and 8 both cover teacher planners.
- Sources 2, 9, 10, and 11 all cover meal-planning or grocery-planning products.
- Sources 3 and 12 both cover budget planners.

These are not independent corroboration in the strong sense because they are all Etsy category/search pages. They should not be counted as independent evidence of demand without additional source types.

### Weak secondary evidence where stronger evidence is needed

All audited sources are first-party Etsy marketplace pages for the marketplace observations, but they are secondary or indirect evidence for customer problems, demand severity, willingness to pay, and product quality. Stronger evidence would include direct customer interviews, community discussions with reported pain points, search-behavior data, seller or platform documentation where available, and independent business or industry sources.

## Opportunities requiring additional evidence

All five opportunities require additional evidence before scoring or shortlisting:

1. Modular Wedding Planning Operations Workbook — needs direct customer-problem evidence, segment-specific validation, and independent demand signals beyond Etsy listings.
2. Automated Family Meal-Planning and Grocery Workbook — needs direct evidence of recurring household pain, preferred workflow, and non-marketplace demand; avoid medical-diet assumptions.
3. Paycheck-Based Budget and Bill-Calendar System — needs stronger evidence of customer need and willingness to pay, while maintaining financial-advice boundaries.
4. Freelancer Client-Onboarding and Project-Start Kit — needs validation by service niche and evidence that workflow systems are valued beyond attractive template bundles; legal/privacy scope also needs review.
5. Teacher Planning, Gradebook, and Classroom-Organization System — needs segment-specific teacher evidence, seasonal demand evidence, and validation of preferred format and maintenance expectations.

## Audit totals

- **Total source URLs audited:** 11
- **VERIFIED_SOURCE:** 3
- **PARTIAL_SUPPORT:** 8
- **INACCESSIBLE:** 0
- **CLAIM_NOT_SUPPORTED:** 0

## Final audit status

**PASS_WITH_GAPS**

The source URLs were accessible and generally support the marketplace observations, alternatives, features, and public-price claims at a broad level. The pilot has material evidence gaps: dynamic exact numbers and prices need retrieval-time qualification, Etsy pages are overlapping rather than independent corroboration, and direct customer-problem, search, complaint, willingness-to-pay, and profitability evidence is not established. Weak evidence was not replaced during this audit.
