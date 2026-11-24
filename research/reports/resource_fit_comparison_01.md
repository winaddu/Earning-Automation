# Owner Resource-Fit Comparison 01

**Assessment date:** November 9, 2026  
**Candidates:**
1. Invoice/payment-follow-up tracking
2. Meal-plan-to-categorized-grocery workflows

**Inputs:** `.hermes.md`, `research/reports/demand_intelligence_evidence_audit_01.md`, and `research/reports/opportunity_scoring_01.md`.

## Scope and owner baseline

The owner is a beginner based in New Delhi, India, with a limited startup budget and existing AI/agent/automation resources. The project is still in Phase 1: Market Research and Opportunity Discovery. No accounts, paid tools, purchases, client work, or products were created or initiated in this comparison.

The classifications below describe the current owner/resource position, not market demand:

- **AVAILABLE_NOW:** Reasonably available from the stated setup without buying or acquiring a specialist.
- **LEARNABLE_WITH_EXISTING_RESOURCES:** Requires practice, documentation, and controlled testing, but no new specialist or paid dependency is assumed.
- **NEEDS_FREE_TOOL:** Requires a free tool or free tier that has not been confirmed as already configured.
- **NEEDS_PAID_TOOL:** Requires a paid tool for the minimum viable service.
- **NEEDS_SPECIALIST:** Requires specialist review or expertise before being delivered safely.
- **UNKNOWN:** Cannot be established from the project files without testing, client requirements, or additional verification.

## Summary counts

| Classification | Invoice/payment-follow-up tracking | Meal-plan-to-categorized-grocery workflows |
|---|---:|---:|
| AVAILABLE_NOW | 3 | 3 |
| LEARNABLE_WITH_EXISTING_RESOURCES | 9 | 9 |
| NEEDS_FREE_TOOL | 1 | 1 |
| NEEDS_PAID_TOOL | 0 | 0 |
| NEEDS_SPECIALIST | 2 | 1 |
| UNKNOWN | 1 | 2 |
| **Meaningful requirements assessed** | **16** | **16** |

These counts are counts of distinct meaningful resource/capability requirements, not scores or demand claims.

---

# 1. Invoice/payment-follow-up tracking

## Minimum viable paid service considered

A narrow manual service that cleans and structures client-provided invoice data, creates a paid/unpaid/overdue tracker, adds due-date and follow-up fields, and provides a basic status dashboard or follow-up calendar. The MVP does **not** include tax advice, accounting opinions, debt collection, regulated financial advice, or a fully integrated accounting system.

## Requirement classification

| Requirement | Classification | Owner-specific assessment |
|---|---|---|
| Spreadsheet fundamentals: rows, columns, filters, validation, dates, and status fields | LEARNABLE_WITH_EXISTING_RESOURCES | Reasonably learnable through controlled practice and example workbooks. Not yet demonstrated as a completed client deliverable. |
| Data cleaning and normalization for invoice/client records | LEARNABLE_WITH_EXISTING_RESOURCES | AI can assist with field mapping and documentation, but the owner must verify dates, amounts, duplicates, and missing records manually. |
| Basic client communication and requirements capture | LEARNABLE_WITH_EXISTING_RESOURCES | Needed to define fields, status meanings, follow-up cadence, and delivery boundaries. Beginner capability is plausible but not verified. |
| Basic accounts-receivable concepts and professional boundaries | LEARNABLE_WITH_EXISTING_RESOURCES | The owner can learn invoice status, aging, due dates, and follow-up workflows. Tax, legal, and accounting advice must remain outside scope. |
| Formula construction and testing | LEARNABLE_WITH_EXISTING_RESOURCES | Required for overdue flags, aging buckets, status summaries, and dashboard totals. Formula errors could materially misstate client records, so testing is mandatory. |
| AI-assisted drafting, field documentation, SOP creation, and QA checklists | AVAILABLE_NOW | Existing AI/agent resources can support documentation, checklist generation, classification, and test-case preparation. Human verification remains required. |
| Basic automation design using spreadsheet formulas or optional scripts | LEARNABLE_WITH_EXISTING_RESOURCES | A manual MVP does not require automation. Later reminders or integrations would require practice with formulas, Apps Script, or a comparable automation tool. |
| Spreadsheet and file-sharing environment | NEEDS_FREE_TOOL | A free spreadsheet/storage tool such as Google Sheets/Drive or an equivalent is needed unless already configured. No paid suite is required for the MVP. |
| Customer-provided invoice data, permissions, and agreed field definitions | UNKNOWN | The owner cannot assume clients will provide clean data, complete records, access permissions, or consistent terminology. This must be established per engagement. |
| Manual spreadsheet cleanup, status updates, and report preparation | AVAILABLE_NOW | This is a realistic beginner service if limited to structured, client-provided data and a clearly defined workflow. It still requires practice before paid delivery. |
| Technical complexity of a minimum viable tracker | LEARNABLE_WITH_EXISTING_RESOURCES | Low-to-moderate for a standalone spreadsheet; complexity rises with imports, automation, accounting integrations, multiple currencies, or multi-user access. |
| Ongoing maintenance of formulas, statuses, dates, and follow-up views | LEARNABLE_WITH_EXISTING_RESOURCES | Maintenance is manageable for a simple workbook but requires version control, change logs, and regression checks after edits. |
| Privacy and security handling for real financial/client data | NEEDS_SPECIALIST | The owner must first establish safe handling procedures, access minimization, storage controls, deletion/retention rules, and a clear prohibition on unnecessary credentials. Specialist or legal/security review may be required for higher-risk clients. |
| Tax, accounting, legal, or jurisdiction-specific invoice review | NEEDS_SPECIALIST | The MVP must avoid advice in these areas. Any jurisdiction-specific compliance, VAT/GST interpretation, collections advice, or accounting review requires an appropriately qualified specialist. |
| Paid APIs, paid automation platforms, or paid accounting integrations | AVAILABLE_NOW | No paid API is required for the minimum viable manual service. Optional paid integrations must not be assumed or purchased at this stage. |
| Transition from repeated service work to a reusable tracker/workflow product | LEARNABLE_WITH_EXISTING_RESOURCES | Repeated fields, formulas, and client questions can be documented and standardized. Validation is still needed to determine which parts repeat across customers and which are client-specific. |

## Required skills and capabilities

### Needed for a small paid service

- Spreadsheet setup, cleanup, filtering, date handling, and basic formulas — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Clear discovery questions and scope control — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Ability to distinguish data organization from accounting or tax advice — **LEARNABLE_WITH_EXISTING_RESOURCES**, with specialist escalation where needed.
- Manual QA against sample records and expected totals — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Safe handling of client files and permissions — **NEEDS_SPECIALIST** for formal security/compliance assurance, while basic safe practices must be learned before any live data is accepted.

### AI and automation capability

AI can assist with schema design, field descriptions, data-cleaning rules, test cases, user instructions, and SOPs — **AVAILABLE_NOW**. It cannot be trusted to silently alter invoice amounts, dates, balances, or client records. Automation through formulas or scripts is optional for the MVP and **LEARNABLE_WITH_EXISTING_RESOURCES** for later stages.

### Software/tools

A free spreadsheet and file-sharing tool is sufficient for a manual MVP — **NEEDS_FREE_TOOL** unless already available. Paid APIs, accounting platforms, OCR services, CRM integrations, and automated reminders are not required initially — **AVAILABLE_NOW** as a non-dependency. Their future use is **UNKNOWN** until client workflows and data sources are tested.

### Customer inputs and access

The customer would need to provide invoice records, client identifiers or safe aliases, issue/due dates, amounts, payment status, and follow-up preferences. Required completeness, access permissions, and data quality are **UNKNOWN** until real engagements are scoped. The owner should avoid requesting passwords or unnecessary account access.

### Realistic manual work

A beginner could plausibly perform file intake, field mapping, duplicate cleanup, status tagging, aging views, and a basic follow-up calendar. This is **AVAILABLE_NOW** as a minimum service shape, subject to practice and QA. Handling live financial records without safe procedures is not yet ready.

### Technical complexity

- Standalone spreadsheet: low-to-moderate — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Multiple currencies, accounting imports, automated reminders, CRM links, and multi-user permissions: **UNKNOWN** until tested.
- Tax/compliance logic: **NEEDS_SPECIALIST**.

### Ongoing maintenance burden

A simple tracker requires updates when invoice records change, formulas are edited, statuses are redefined, or client workflows change. This is **LEARNABLE_WITH_EXISTING_RESOURCES**. Integrations and automated reminders could create a larger support burden and should not be included in the MVP.

### Privacy/security sensitivity

**HIGHER THAN THE MEAL-PLANNING CANDIDATE.** Invoice data can contain client identities, payment information, business information, and commercially sensitive records. The MVP should use least-privilege access, sanitized test data during development, explicit permissions, secure sharing, and deletion/retention rules. Formal security/compliance assurance is **NEEDS_SPECIALIST**.

## Minimum viable service feasibility

**Practically executable: YES, conditionally.** The owner can likely create a small manual service using a free spreadsheet tool and AI-assisted documentation, provided the scope is restricted to data organization and workflow setup. The owner should not begin with accounting advice, tax compliance, payment-collection authority, automated access to client systems, or unsanitized high-risk data until security and specialist boundaries are verified.

## Service-to-product transition

**Good potential, but not yet proven.** The service has repeatable structural elements: invoice fields, status labels, due-date logic, aging views, follow-up dates, and dashboard summaries. These can potentially become a reusable workbook, onboarding questionnaire, SOP, or lightweight workflow. The transition is **LEARNABLE_WITH_EXISTING_RESOURCES**, but only repeated client work can establish which fields and workflows are genuinely reusable.

---

# 2. Meal-plan-to-categorized-grocery workflows

## Minimum viable paid service considered

A narrow manual service that converts a customer's selected recipes or meal plan into a categorized grocery list, optionally including quantities, pantry exclusions, household-size adjustments, and a simple spreadsheet format. The MVP does **not** provide medical nutrition advice, therapeutic diets, allergy guarantees, or claims about health outcomes.

## Requirement classification

| Requirement | Classification | Owner-specific assessment |
|---|---|---|
| Spreadsheet fundamentals: lists, categories, filters, quantities, and simple formulas | LEARNABLE_WITH_EXISTING_RESOURCES | Required for a basic grocery-list workbook and reasonably learnable with controlled practice. |
| Recipe and ingredient normalization | LEARNABLE_WITH_EXISTING_RESOURCES | Requires converting inconsistent recipe wording, units, quantities, and duplicate ingredients into a usable list. AI can assist, but human checking is essential. |
| Customer discovery and household-requirement capture | LEARNABLE_WITH_EXISTING_RESOURCES | The owner must capture household size, preferred foods, exclusions, pantry items, budget preferences, units, and format expectations. |
| AI-assisted extraction, categorization, and documentation | AVAILABLE_NOW | Existing AI/agent resources can assist with ingredient extraction, grouping, draft instructions, and test cases. Outputs must be checked for omissions and unsafe assumptions. |
| Spreadsheet and file-sharing environment | NEEDS_FREE_TOOL | A free spreadsheet/storage tool is sufficient for an MVP unless already configured. No paid tool is required initially. |
| Manual recipe entry, ingredient cleanup, grocery categorization, and client revisions | AVAILABLE_NOW | This is realistic manual work for a small, tightly scoped service, provided the customer supplies the recipes or meal plan and the owner does not claim nutritional expertise. |
| Formula construction and QA for quantities, scaling, duplicates, and totals | LEARNABLE_WITH_EXISTING_RESOURCES | Required for reliable household-size adjustments and consolidated lists. Formula errors can cause missing or excess purchases, so test cases are necessary. |
| Dietary safety, allergy handling, and medical/therapeutic nutrition claims | NEEDS_SPECIALIST | The owner should not promise allergen safety, medical suitability, or therapeutic outcomes without qualified review. The MVP should use customer-provided exclusions and disclaimers. |
| Regional units, currencies, categories, and grocery conventions | LEARNABLE_WITH_EXISTING_RESOURCES | Basic localization can be learned, but country-specific grocery availability and terminology require explicit customer inputs and testing. |
| Customer-provided recipes, preferences, pantry information, exclusions, and household size | UNKNOWN | Completeness and accuracy depend on each customer. Allergies and dietary restrictions also introduce risk that cannot be assumed away. |
| Privacy and permission handling for household/dietary information | LEARNABLE_WITH_EXISTING_RESOURCES | Data sensitivity is generally lower than invoice data, but allergies, health-related preferences, and household information still require minimization and careful storage. |
| Technical complexity of a minimum viable workflow | LEARNABLE_WITH_EXISTING_RESOURCES | A manual spreadsheet is low-to-moderate complexity. Automated recipe scraping, nutrition databases, mobile apps, and retailer integrations are outside the MVP. |
| Ongoing maintenance of formulas, categories, units, and customer-specific variants | LEARNABLE_WITH_EXISTING_RESOURCES | A static workbook is manageable; dynamic price tracking, changing product availability, and repeated dietary revisions increase support burden. |
| Paid APIs, nutrition databases, grocery APIs, or retailer integrations | AVAILABLE_NOW | No paid API is required for a manual MVP. The service can use customer-provided recipes and a basic spreadsheet. Paid data sources are optional and should not be assumed. |
| Transition from repeated service work to a reusable meal/grocery workflow product | LEARNABLE_WITH_EXISTING_RESOURCES | Repeated category maps, quantity rules, intake questions, and list formats can be standardized into a template or workflow after customer work reveals stable patterns. |
| Customer format preferences and willingness to use a structured workflow | UNKNOWN | The audit did not establish whether customers prefer automated, printable, aesthetic, or spreadsheet-first solutions. This must be tested through scoped service delivery, not assumed. |

## Required skills and capabilities

### Needed for a small paid service

- Spreadsheet list management, categories, filters, and simple formulas — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Ingredient normalization and duplicate handling — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Clear customer intake for recipes, exclusions, units, household size, and pantry items — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Careful boundary-setting around allergies, medical diets, and nutrition claims — **NEEDS_SPECIALIST** for any claim beyond organizing customer-provided information.
- Manual QA of quantities, substitutions, units, and missing ingredients — **LEARNABLE_WITH_EXISTING_RESOURCES**.

### AI and automation capability

AI can assist with ingredient extraction, category grouping, draft grocery lists, duplicate detection, and instructions — **AVAILABLE_NOW**. It must not be treated as a nutrition authority or as a guarantee that an ingredient is safe for an allergy or medical condition. Automation beyond a simple spreadsheet is optional and **LEARNABLE_WITH_EXISTING_RESOURCES** later.

### Software/tools

A free spreadsheet and file-sharing tool is sufficient for the MVP — **NEEDS_FREE_TOOL** unless already configured. Recipe databases, nutrition APIs, grocery APIs, retailer integrations, and paid automation platforms are not required — **AVAILABLE_NOW** as non-dependencies. Their necessity for a scalable product is **UNKNOWN** until service patterns are observed.

### Customer inputs and access

The customer should provide recipes or meal-plan content, household size, preferred units, exclusions, pantry items if relevant, and desired grocery categories. Completeness and accuracy are **UNKNOWN**. The owner should not infer allergies, medical suitability, nutritional adequacy, or household preferences from incomplete information.

### Realistic manual work

A beginner could plausibly organize customer-provided recipes into a categorized grocery list and deliver a spreadsheet or document. This is **AVAILABLE_NOW** as a limited MVP service, subject to testing and explicit disclaimers. It is not a substitute for dietetic or medical advice.

### Technical complexity

- Static categorized list: low — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Quantity scaling, duplicate consolidation, and multiple units: moderate — **LEARNABLE_WITH_EXISTING_RESOURCES**.
- Nutrition calculations, allergy guarantees, retailer integrations, scraping, and live price updates: **NEEDS_SPECIALIST** or **UNKNOWN**, depending on the feature.

### Ongoing maintenance burden

A static workbook is manageable, but customer-specific recipe changes, unit conversions, substitutions, dietary restrictions, price tracking, and regional product availability can create recurring support. This is **LEARNABLE_WITH_EXISTING_RESOURCES** for a tightly scoped service, with live integrations left outside the MVP.

### Privacy/security sensitivity

**MODERATE.** Basic meal preferences are relatively low sensitivity, but allergies, health-related restrictions, household details, and dietary information can be sensitive. Data minimization and careful storage are **LEARNABLE_WITH_EXISTING_RESOURCES**. Medical or allergy assurance is **NEEDS_SPECIALIST**.

## Minimum viable service feasibility

**Practically executable: YES, conditionally.** The owner can likely create a small manual service using a free spreadsheet tool, customer-provided recipes, and AI-assisted organization. The service must exclude medical nutrition advice, allergy guarantees, and unsupported health claims. The customer must remain responsible for verifying ingredients and suitability.

## Service-to-product transition

**Good potential, with more consumer-usage uncertainty than the invoice workflow.** Repeated service work could reveal stable intake questions, category systems, unit rules, household-size formulas, and preferred delivery formats. These could become a reusable spreadsheet, checklist, template, or semi-automated workflow. However, the audit found customer format preferences and ongoing data-maintenance behavior `UNKNOWN`, so the product transition should remain hypothesis-driven.

---

# Comparative resource-fit assessment

| Dimension | Invoice/payment-follow-up tracking | Meal-plan-to-categorized-grocery workflows |
|---|---|---|
| Manual MVP complexity | Low-to-moderate | Low-to-moderate |
| Minimum tool requirement | Free spreadsheet/storage tool | Free spreadsheet/storage tool |
| Paid tool required for MVP | No | No |
| Main specialist boundary | Accounting/tax/legal and financial-data security | Dietary, allergy, medical, and nutrition safety |
| Data sensitivity | Higher: financial and business records | Moderate: preferences, allergies, household information |
| Main technical risk | Incorrect balances, dates, aging, permissions, or financial records | Incorrect quantities, units, substitutions, omissions, or dietary assumptions |
| Main maintenance risk | Changing records, reminders, integrations, privacy, jurisdiction | Recipe changes, units, categories, substitutions, price/product changes |
| Service-to-product reuse | Strong structural reuse in fields, formulas, and status workflows | Strong structural reuse in categories, intake, units, and list generation |
| Main uncertainty for product transition | Lightweight tracker versus full accounting software | Customer format preference and willingness to maintain inputs |
| MVP status for this owner | Practically executable with stricter data-security boundaries | Practically executable with stricter dietary-safety boundaries |

## Comparative service-to-product fit

Both candidates are technically suitable for a service-first experiment without a paid tool or paid API. The invoice workflow has **slightly clearer structural reuse** because invoice fields, statuses, dates, aging, and follow-up actions are relatively standardized across clients. Its main barrier is higher privacy and accounting-boundary risk.

The meal/grocery workflow is **simpler to prototype manually** and may require less sensitive data, but it has more variation in recipes, units, dietary restrictions, household preferences, and customer format expectations. Its repeated structure is less certain until real service cases reveal stable patterns.

This is a resource-fit comparison only. It is not a final winner selection, profitability conclusion, or launch decision.

## Execution constraints that must be resolved before paid delivery

### Invoice/payment-follow-up tracking

1. Practice with fictional or sanitized invoice datasets.
2. Define a strict non-accounting/non-tax service boundary.
3. Establish safe file-sharing, access, retention, and deletion procedures.
4. Test formulas against known expected totals and overdue scenarios.
5. Confirm that no paid API, account access, or accounting integration is required for the MVP.

### Meal-plan-to-categorized-grocery workflows

1. Practice with fictional recipes and varied units.
2. Define a strict non-medical/non-dietetic service boundary.
3. Create an intake form for household size, units, exclusions, pantry items, and format preferences.
4. Test duplicate consolidation, quantity scaling, and substitutions.
5. Make customer responsibility for allergy and ingredient verification explicit.

## Final resource-fit conclusion

Both candidates are **practically executable as narrowly scoped minimum viable paid services**, subject to the constraints above. Neither requires a paid tool for the MVP based on the current project evidence. Neither is ready for product creation or final selection. The next permitted step is a controlled, human-approved resource-fit or service-prototype planning stage—not purchasing, account setup, client outreach, or launch.
