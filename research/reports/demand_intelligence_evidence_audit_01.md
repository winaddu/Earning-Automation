# Demand Intelligence Evidence Audit 01

**Audit date:** November 9, 2026  
**Audited report:** `research/reports/demand_intelligence_pilot_01.md`  
**Scope:** The three specified candidates only: client onboarding/project-start coordination; invoice/payment-follow-up tracking; meal-plan-to-categorized-grocery workflows.

## Audit rules

- Repeated source references were deduplicated, but distinct atomic claims were counted separately.
- Listings, reviews, visible prices, job postings, and category counts establish observable activity or intent only. They do not establish sales, conversion, revenue, profitability, retention, or willingness to pay unless the source directly does so.
- Internal resource-fit and service-to-product statements were audited as hypotheses/inferences unless externally supported.
- Inaccessible, placeholder-looking, blocked, or non-reproducible sources were not upgraded.
- Google Trends and keyword-volume evidence was not upgraded beyond the pilot report's `PARTIAL`/`UNAVAILABLE` status.

## Overall evidence totals

| Evidence status | Count |
|---|---:|
| VERIFIED_CURRENT | 14 |
| VERIFIED_BUT_OLD | 2 |
| PARTIAL_SUPPORT | 16 |
| SECONDARY_ONLY | 0 |
| INACCESSIBLE | 5 |
| CONTRADICTED | 2 |
| UNSUPPORTED | 9 |
| **Total important atomic claims audited** | **48** |

## Candidate status summary

| Candidate | Evidence status | Main audit conclusion |
|---|---|---|
| Client onboarding/project-start coordination | **PARTIAL_SUPPORT, with material gaps** | Current Upwork category activity, Fiverr activity, and marketplace products were verified or partly verified. The cited customer-pain Reddit sources and three specific Upwork job URLs were not verified; the pilot's `STRONG` classification is not upheld by the audited source set. |
| Invoice/payment-follow-up tracking | **PARTIAL_SUPPORT, strongest current commercial evidence** | Current Etsy, Fiverr, and Upwork product/service/job evidence was verified. Customer-pain sources were not directly usable, one budget and one price were contradicted, and some geography/hourly claims remain unverified. |
| Meal-plan-to-categorized-grocery workflows | **PARTIAL_SUPPORT, with multiple current signals** | Etsy product/category activity and two current Upwork postings were verified; the customer-pain source is older but directly supports the reported problem. Fiverr evidence was inaccessible, and the pilot's `STRONG` classification remains unconfirmed rather than proven. |

---

# 1. Client onboarding/project-start coordination

**Unique atomic claims audited:** 13

| # | Claim audited | Classification | Audit finding |
|---:|---|---|---|
| 1 | Freelancers, agencies, and service businesses experience fragmented onboarding across forms, email, files, calendars, payments, and project tools. | UNSUPPORTED | The four cited Reddit URLs were inaccessible or returned generic/non-post content. The anecdotes could not be independently verified. |
| 2 | Upwork's onboarding category displayed 172 jobs. | VERIFIED_CURRENT | The current Upwork onboarding page stated 172 onboarding jobs posted and displayed recent examples. This is a current category snapshot, not stable market size or completed hiring. |
| 3 | A GoHighLevel onboarding listing paid $50 per completed onboarding. | INACCESSIBLE | The exact URL returned 403 and could not be corroborated. Its repeated-zero job ID appears placeholder-like. |
| 4 | A client-onboarding coordination listing paid $12–$15/hour. | INACCESSIBLE | The exact URL returned 403 and could not be corroborated. Its repeated-zero job ID appears placeholder-like. |
| 5 | Fiverr displayed 6,193 client-onboarding services priced from $10 to $245+. | PARTIAL_SUPPORT | Current Fiverr activity and 6,193 services were observed, but the reproduced visible range was approximately $15–$480, not the exact pilot range. |
| 6 | Community discussions report pain involving logins, assets, documents, approvals, scheduling, handoffs, and project readiness. | UNSUPPORTED | The cited Reddit URLs could not be retrieved as auditable posts. |
| 7 | Etsy, Notion, and related marketplaces contain onboarding checklists, welcome packets, portals, trackers, and CRM products with visible prices. | PARTIAL_SUPPORT | Etsy and Notion showed relevant products and prices. The exact cited Notion freelancer-CRM URL was not confirmed as the stated page, although comparable current Notion products existed. |
| 8 | Observable evidence establishes buying or hiring intent. | PARTIAL_SUPPORT | Current Upwork jobs, Fiverr services, Etsy products, and paid Notion templates establish observable availability and intent signals, not completed transactions, conversion, or profitability. |
| 9 | The evidence is U.S.-based and remote/global. | PARTIAL_SUPPORT | Upwork showed worldwide and U.S.-only examples, and Fiverr/Etsy are globally accessible. Buyer/client-country distribution was not established. |
| 10 | An India-compatible Hindi/English listing offered ₹25,000/month plus commission. | INACCESSIBLE | The exact URL returned 403 and could not be corroborated. Its repeated-zero job ID appears placeholder-like. |
| 11 | Manual onboarding work can become checklists, SOPs, portals, reminders, automations, and tool implementations. | PARTIAL_SUPPORT | Current products and services cover related components. The proposed service-to-product progression is an inference, not directly demonstrated customer behavior. |
| 12 | The work is learnable with the owner's existing resources. | UNSUPPORTED | This is an internal execution hypothesis. Sources do not verify beginner capability, privacy readiness, credential handling, or implementation quality. |
| 13 | Overall demand confidence is STRONG. | UNSUPPORTED | Current marketplace and Upwork activity is real, but the customer-pain sources and all three specific paid-job URLs failed verification. The audited evidence does not support carrying forward `STRONG` unchanged. |

### Candidate 1 totals

| Status | Count |
|---|---:|
| VERIFIED_CURRENT | 1 |
| VERIFIED_BUT_OLD | 0 |
| PARTIAL_SUPPORT | 4 |
| SECONDARY_ONLY | 0 |
| INACCESSIBLE | 3 |
| CONTRADICTED | 0 |
| UNSUPPORTED | 5 |
| **Total** | **13** |

### Critical unresolved gaps

- Replace or independently verify the four Reddit pain sources.
- Replace the three inaccessible/placeholder-looking Upwork job URLs before relying on their budgets, tasks, or India compatibility.
- Establish customer pain with auditable sources independent of marketplace listings.
- Verify actual client/buyer geography rather than inferring it from globally available platforms.
- Test resource fit, privacy handling, credential handling, and beginner delivery capability.
- Do not carry forward `STRONG` demand confidence without replacement evidence.

---

# 2. Invoice/payment-follow-up tracking

**Unique atomic claims audited:** 15

| # | Claim audited | Classification | Audit finding |
|---:|---|---|---|
| 1 | Solo providers and micro-businesses experience invoice-status and follow-up pain. | PARTIAL_SUPPORT | The cited Reddit search pages were not usable as direct evidence: one was blocked and the other did not yield readable content. Related snippets indicate relevant discussions but do not verify the exact cited pages. |
| 2 | The pain includes lost unpaid invoices, delayed follow-ups, and fields such as invoice number, due date, last follow-up, and next nudge. | UNSUPPORTED | These details were not verifiable from the cited Reddit pages. |
| 3 | Etsy has an invoice-payment tracker positioned for paid/unpaid/overdue status and accounts-receivable tracking. | VERIFIED_CURRENT | The live listing resolved and visibly described invoice/payment tracking for small-business use, including paid, unpaid, and overdue functionality. |
| 4 | The Etsy listing displayed $6.99. | CONTRADICTED | The live page showed approximately $6.98, not $6.99. The difference is minor but the pilot value was not exact. |
| 5 | The Etsy result showed a 5/5 rating. | PARTIAL_SUPPORT | A 5/5 shop/listing rating was visible, but no item reviews were shown. This is not evidence of sales volume. |
| 6 | Fiverr has an invoice-tracker/payment-reminder spreadsheet service with a $50 basic package. | VERIFIED_CURRENT | The live Fiverr gig resolved, displayed a $50 basic package, and described invoice/payment-tracking work. |
| 7 | The Fiverr evidence establishes accounts-receivable aging, collections tracking, invoice generation, and data-extraction services. | PARTIAL_SUPPORT | The gig supports invoice/payment tracking, but not every additional service named in the pilot report. |
| 8 | Upwork has a current washing-business payment-tracking request. | VERIFIED_CURRENT | The cited listing resolved and requested a payment-tracking system for a washing business. |
| 9 | The washing-business request had a $40 fixed-price budget. | VERIFIED_CURRENT | The live listing showed a $40 fixed-price budget. |
| 10 | Upwork has an invoicing/CRM/inventory/cash-flow automation request. | VERIFIED_CURRENT | The cited listing resolved and described business automation involving invoicing, CRM, inventory, and cash flow. |
| 11 | The relevant Upwork budget was $100 fixed price. | CONTRADICTED | The live page showed an $800 fixed-price budget, not $100. |
| 12 | Upwork search results support additional invoice-tracking demand at $10–$20/hour. | INACCESSIBLE | The cited search page was not readable during audit; the hourly claim could not be verified. |
| 13 | Current buying/hiring intent exists across Etsy, Fiverr, and Upwork. | VERIFIED_CURRENT | Current purchasable product/service evidence and active Upwork requests were observed. This proves observable commercial activity, not completed sales or profitability. |
| 14 | The opportunity has international breadth including Riga, Malaysia, Argentina, and Spain. | PARTIAL_SUPPORT | Riga, Latvia was supported by the Upwork listing; Malaysia was visible on Fiverr. Argentina and Spain were not verified from the cited Fiverr URL. Broader geographic breadth remains unestablished. |
| 15 | The workflow can become a reusable tracker, and execution is feasible with existing resources. | PARTIAL_SUPPORT | Listings evidence recurring workflow components. The service-to-product conversion and available-now execution assessment remain inferences, not externally demonstrated outcomes. |

### Candidate 2 totals

| Status | Count |
|---|---:|
| VERIFIED_CURRENT | 6 |
| VERIFIED_BUT_OLD | 0 |
| PARTIAL_SUPPORT | 5 |
| SECONDARY_ONLY | 0 |
| INACCESSIBLE | 1 |
| CONTRADICTED | 2 |
| UNSUPPORTED | 1 |
| **Total** | **15** |

### Critical unresolved gaps

- Obtain auditable customer-pain evidence; the cited Reddit search pages are insufficient.
- Correct the Etsy price to the observed value and preserve the discrepancy.
- Correct the Upwork budget from $100 to the observed $800, or remove the claim if the report used a different listing.
- Verify the $10–$20/hour claim from an accessible source.
- Verify Argentina and Spain rather than relying on unconfirmed seller/location observations.
- Establish whether customers prefer a lightweight tracker over full accounting software.
- No source establishes sales volume, conversion, repeat demand, revenue, profitability, or willingness to maintain the tracker.

---

# 3. Meal-plan-to-categorized-grocery workflows

**Unique atomic claims audited:** 20

| # | Claim audited | Classification | Audit finding |
|---:|---|---|---|
| 1 | Households struggle to turn meal plans into actionable grocery lists while handling quantities, preferences, pantry contents, and leftovers. | VERIFIED_BUT_OLD | The cited Reddit discussion directly reports extra work, ingredient hunting, dietary mismatch, and unwanted leftovers. It began February 26, 2026, with later comments through October 2026. |
| 2 | Etsy has active products combining meal plans, grocery lists, recipes, pantry tracking, and budgeting. | VERIFIED_CURRENT | The cited Etsy category was indexed with 3,000+ items and listings covering these functions. |
| 3 | Etsy category prices range approximately from $1 to $19.90. | VERIFIED_CURRENT | The category showed examples from approximately $0.99/$1 to a $19.90 spreadsheet listing. |
| 4 | Etsy listings show review counts from single digits to approximately 10.6k. | PARTIAL_SUPPORT | High review counts were visible, including 5.5k and other multi-thousand counts, but the exact 10.6k figure was not reproduced. |
| 5 | The cited Etsy listing is a Google Sheets meal planner with grocery lists, price tracking, budget categories, summaries, mobile/desktop support, and instructions. | VERIFIED_CURRENT | The listing showed those features, a $4.00 price, one item review, four shop sales, and a September 9, 2026 listing date. |
| 6 | The Etsy listing demonstrates direct purchase intent. | VERIFIED_CURRENT | The listing was purchasable and showed four shop sales. This does not establish conversion rate or profitability. |
| 7 | The cited Upwork posting seeks recipe/nutrition database, pantry spreadsheet, and assisted meal-planning work. | VERIFIED_CURRENT | Search indexing exposed the exact worldwide posting, with recipe, nutrition, pantry, cost, substitution, and spreadsheet requirements. |
| 8 | The cited Upwork posting seeks English/Spanish grocery-list tutorial videos for desktop and mobile. | VERIFIED_CURRENT | The exact worldwide posting was indexed with paid-pilot, desktop/mobile, English/Spanish, and accessibility requirements; 10–15 proposals were shown. |
| 9 | Fiverr search results show active meal-planner spreadsheet services. | INACCESSIBLE | The URL returned a human-verification challenge; raw HTML did not provide reliable rendered result evidence. |
| 10 | Buying/hiring intent is verified through Etsy products and current service requests. | PARTIAL_SUPPORT | Etsy purchase/listing evidence and both Upwork postings support observable commercial intent. The Fiverr component remains unverified. |
| 11 | Actual sales and hiring outcomes are unknown. | PARTIAL_SUPPORT | Sources show listings, four shop sales for one Etsy shop, and Upwork proposals, but not completed hiring, conversion, retention, refunds, or profit. |
| 12 | Etsy evidence is global-facing, but buyer geography is not established. | VERIFIED_CURRENT | Etsy pages expose a worldwide marketplace, but not buyer-country distribution. |
| 13 | Upwork evidence is remote/global, while client geography is not consistently exposed. | VERIFIED_CURRENT | Both indexed jobs stated Worldwide; one tutorial posting identified a U.S.-based client, which does not establish broader client geography. |
| 14 | Regional units, currencies, grocery categories, and dietary conventions require localization. | PARTIAL_SUPPORT | This is a reasonable implementation implication, but the sources do not measure regional incompatibility or demand by country. |
| 15 | The workflow can start as a manual service involving recipe entry, normalization, household customization, and grocery-list setup. | PARTIAL_SUPPORT | The Upwork postings validate adjacent recipe-database, pantry, grocery-app, and tutorial work. The exact proposed bundle is an analyst inference. |
| 16 | Repeated service work could become templates, questionnaires, regional packs, or spreadsheet products. | PARTIAL_SUPPORT | Existing products and job workflows show reusable structures; service-to-product conversion is not directly evidenced. |
| 17 | A no-code spreadsheet workflow is feasible with existing resources. | PARTIAL_SUPPORT | The cited listing and jobs involve spreadsheet workflows. Owner-specific feasibility and QA ability are not externally verified. |
| 18 | The candidate has STRONG demand confidence from multiple independent signal types. | PARTIAL_SUPPORT | Multiple signal types exist, but Reddit is anecdotal, Fiverr is inaccessible, Etsy is activity evidence rather than sales proof, and only two service postings were verified. The classification is not independently confirmed. |
| 19 | Customer preference between automation, recipes, aesthetics, and printable formats is unknown. | UNSUPPORTED | No cited source compares these preferences or provides preference-share data. This is a valid research gap, not a verified finding. |
| 20 | Conversion, refunds, retention, and support rates are unknown. | UNSUPPORTED | None of the cited sources exposes these metrics. They should be recorded as unmeasured, not inferred from marketplace pages. |

### Candidate 3 totals

| Status | Count |
|---|---:|
| VERIFIED_CURRENT | 7 |
| VERIFIED_BUT_OLD | 2 |
| PARTIAL_SUPPORT | 7 |
| SECONDARY_ONLY | 0 |
| INACCESSIBLE | 1 |
| CONTRADICTED | 0 |
| UNSUPPORTED | 3 |
| **Total** | **20** |

### Critical unresolved gaps

- Verify Fiverr results through an accessible source or remove the Fiverr component.
- Obtain current, auditable customer-pain evidence beyond one older Reddit discussion.
- Establish actual buyer geography and country-level demand distribution.
- Obtain authoritative keyword or Google Trends data if reliably accessible; otherwise retain `UNAVAILABLE`.
- Do not treat four shop sales, reviews, listing counts, or visible prices as market size or profitability.
- The pilot report mentioned Notion evidence for this candidate, but no Notion URL appeared in this candidate's source set; that portion is unsupported within this audit.

---

# Cross-candidate interpretation

## Candidate with the strongest verified demand evidence

**Invoice/payment-follow-up tracking has the strongest verified current commercial evidence in this audit, without implying profitability.** It has current, directly observable evidence across an Etsy product, a Fiverr paid service, and two Upwork requests, including a verified $40 fixed-price request and an invoicing/CRM/inventory/cash-flow automation request. This conclusion is limited to verified evidence quality and breadth; it is not a product recommendation, profitability claim, score, or final winner selection.

Meal-plan-to-grocery has the next strongest verified evidence, with current Etsy activity and two current Upwork postings, but Fiverr is inaccessible and its customer-pain evidence is older. Client onboarding has real current marketplace/category activity, but its cited customer-pain sources and specific paid-job URLs failed verification, leaving larger evidence gaps.

## Cross-candidate gaps that remain unresolved

- Google Trends exact values, regional interest, rising/related queries, and seasonality remain `PARTIAL`/`UNAVAILABLE` for these candidates.
- Authoritative keyword/search-volume data remains `UNAVAILABLE`.
- No candidate has verified sales volume, conversion, revenue, profitability, refund rate, retention, or customer-acquisition data.
- Platform availability and global-facing marketplaces do not establish buyer-country distribution.
- Resource/execution fit and service-to-product progression are partly internal hypotheses and need practical validation.
- Community evidence is anecdotal and should not be treated as prevalence measurement.
- Several cited URLs were blocked, inaccessible, generic, or placeholder-looking; those claims remain downgraded.

## Date bounds

- **Oldest materially relied-upon source date:** February 26, 2026 — the cited MealPrepSunday customer-pain discussion.
- **Newest materially relied-upon source date:** November 9, 2026 audit/access snapshot for current Etsy, Fiverr, and Upwork pages. The newest explicit source-post date identified in the audited set was approximately November 8, 2026 for the Upwork grocery-list tutorial posting.

## Audit status

**PASS_WITH_GAPS** — the audit covered 48 unique atomic claims across the three candidates, preserved contradictions and inaccessible sources, and did not upgrade unsupported sales, trend, keyword, geography, profitability, or execution claims. Material source gaps remain before the pilot's aggregate `STRONG` classifications can be treated as established.

## Primary source URLs audited

The audit used the source URLs already present in `research/reports/demand_intelligence_pilot_01.md`, specifically:

- Client onboarding: source references [1]–[12]
- Meal/grocery workflow: source references [13]–[17] and [23]–[25]
- Invoice/payment workflow: source references [36]–[42]

No new opportunity scoring, unit economics, product creation, publication, purchase, account creation, or final winner selection was performed.
