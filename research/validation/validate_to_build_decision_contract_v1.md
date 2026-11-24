# Hermes VALIDATE-to-BUILD Decision Contract

**Version:** 1.0.0  
**Status:** Decision contract only; no candidate state change  
**Inputs:** `research/MARKET_RESEARCH_SPEC.md`, final research/audit reports, `research/ledger/v1/candidate_claim_ledger.v1.json`, and existing `research/evidence/` F1 artifacts.  
**Scope:** Reusable for a digital-product candidate. F1 is an application example only.

## 1. Decision outputs

| Output | Deterministic meaning |
|---|---|
| `BUILD_ELIGIBLE` | Every mandatory gate passes, no absolute blocker exists, and human approval for the next phase is still required. This is not a product-selection, launch, spending, account, or publishing decision. |
| `VALIDATE_MORE` | No rejection condition is established, but one or more mandatory gates require the defined experiment or owner-verified operational evidence. It does **not** authorize more open-ended web research. |
| `REJECT` | A documented rejection condition is met, or the stop rule ends without a viable experiment path. |

## 2. Mandatory BUILD gates

All gates must be `PASS`; `OPEN`, `FAIL`, `UNKNOWN`, and `PARTIALLY_RESOLVED` do not pass.

| Gate | Minimum passing evidence |
|---|---|
| A — Multiple current demand signals | At least two independent current signal types, with source/retrieval limits recorded; neither is used as sales proof. |
| B — Product-specific commercial intent | A real-market experiment passes under section 6. Public listing price, cart, favorite, review, download, or seller-stated sales alone cannot pass this gate. |
| C — Recurring buyer pain | At least three independent direct buyer-pain reports from distinct people/sources, plus a passing experiment signal that the defined target segment identifies this workflow as a meaningful problem. |
| D — Observable pricing | At least two directly accessible comparable digital-product offers with date/access record and price. This establishes offers, not willingness to pay. |
| E — Evidence-supported differentiated buyer need | The experiment shows that the defined buyer segment values one stated workflow difference over named free/existing alternatives. Cosmetic changes, generic AI wording, or untested feature ideas fail. |
| F — Observed buyer geography | Geography is recorded directly from consenting experiment participants or first-party customer data. Platform reach, seller location, or subreddit name does not pass. |
| G — Responsible build feasibility | A narrow, approved prototype/QA plan demonstrates that the promised scope can be built, tested, maintained, and described without unsupported outcome claims. |
| H — India-to-world selling feasibility | An owner-approved, currently usable route has verified eligibility/KYC requirements, payout route, customer geography handling, privacy, and no unresolved mandatory compliance blocker. |
| I — Material-claim integrity | Every material claim used to pass A–H has a direct/current source or experiment record. Its retrieval status, limitations, and classification are preserved. |
| J — Verified unit economics | For one approved route and price: platform fee, processor fee, payout fee, FX/conversion cost, bank cost, required per-sale cost, applicable taxes, refund/chargeback policy, and payout currency are known enough to calculate a labeled per-sale net receipt. |

## 3. Evidence states

### Evidence that may remain `PARTIAL_SUPPORT`

`PARTIAL_SUPPORT` may remain only when it is not relied on to pass a mandatory gate: background context, non-material feature observations, older comparison context, or a supplementary source whose limitation is explicit. It cannot be the only evidence for buyer pain, commercial intent, differentiation, geography, route feasibility, economics, or any material claim used in the BUILD decision.

### Absolute BUILD blockers

The following always block `BUILD_ELIGIBLE`:

1. Any mandatory gate not `PASS`.
2. A material claim used for a gate that is `UNKNOWN`, `UNSUPPORTED`, `INACCESSIBLE`, or `CONTRADICTED` without a documented correction that supersedes it.
3. `PARTIAL_SUPPORT` as the sole basis for a mandatory gate.
4. A missing source, malformed/unverifiable source record, or search snippet presented as full-page verification.
5. A missing buyer-geography record for the experiment cohort.
6. An incomplete India payout/KYC/tax/FX/bank-cost route needed for the proposed sale.
7. No direct payment signal from the defined target segment.
8. Any required customer, account, spending, payment, product, or publishing action without prior human approval.

## 4. Minimum evidence by decision question

| Question | Minimum evidence | Not sufficient |
|---|---|---|
| Recurring buyer pain | Three independent direct buyer reports plus experiment confirmation from the defined segment. | One anecdote, generic job-search difficulty, snippets only. |
| Paid competing digital products | Two directly accessible digital-product offers with explicit digital delivery and displayed price. | Carts, favorites, reviews, category counts, or seller claims as sales. |
| Differentiated buyer need | Predeclared buyer segment, named alternative/free workflow, one specific workflow difference, and experiment preference for that difference. | Feature inventory, visual styling, or a hypothesis. |
| Build feasibility | Approved scope, testable acceptance criteria, rights/privacy boundary, deterministic QA plan, and responsible maintenance boundary. | A model claim that it “can build it.” |
| India-to-world selling feasibility | Owner-approved route with actual eligibility/KYC, payout, privacy, tax, FX/bank, and currency facts recorded. | Global platform availability, generic help pages, or inferred eligibility. |
| Unit economics | One scenario with all section 2/J inputs recorded; unknown inputs are not zeroed. | Listing price minus only one fee, revenue forecasts, or volume assumptions. |

## 5. Willingness-to-pay rule

Public web research alone cannot establish sufficient product-specific willingness to pay. It can document observable offers and competitors, but it cannot prove that the defined target segment will pay for this product at its stated scope and price.

**A real-market validation experiment is mandatory for gate B and contributes to gates C, E, and F.** It is an experiment design only until the owner separately approves outreach, data handling, price, payment route, and any customer commitment.

## 6. Smallest real-market validation experiment — design only

### Purpose

Test whether a predeclared, narrow job-seeker segment recognizes the organization/follow-up problem and will make a real, informed financial commitment to the stated tracker scope.

### Preconditions before execution

1. Owner approves participant outreach, channel, price, refund terms, data handling, and payment route.
2. Gate H and the relevant parts of gate J are sufficiently owner-verified to legally and ethically accept a payment or refundable deposit.
3. The offer states the exact scope, no hiring/outcome promises, delivery timing, refund conditions, and that it is a validation pre-order if no finished product exists.

### Minimal design

- **Target segment:** Job seekers who self-report at least 20 applications in the prior 90 days and at least two of: missed/uncertain follow-up, lost job description, unclear stage, unclear resume version, or difficulty locating a prior application.
- **Cohort:** 10 independent qualified participants, with consent and country recorded.
- **Stimulus:** One fixed, plain-language offer describing only the F1 workflow: application record, stage, follow-up date, job-description/resume-version reference, and interview notes. No product build is required to design this test.
- **Alternatives named:** participant’s current method and at least one existing free/paid alternative they name.
- **Commitment signal:** a real payment or refundable deposit through the approved route at one predeclared price. A survey answer, email signup, cart, favorite, waitlist, or verbal interest is not payment evidence.
- **Recorded fields:** qualification answers, country, current method, problem examples, preferred alternative, stated reason, price shown, payment/deposit outcome, refund/cancellation outcome, and limitations. No unnecessary personal job-search documents are collected.

## 7. Experiment decision criteria

| Result | Deterministic criteria |
|---|---|
| `PASS` | All 10 participants qualify; at least 3 distinct participants make the disclosed real payment/refundable deposit; at least 3 of those payers identify the stated workflow difference over their current/free alternative; countries are recorded; no deception, privacy, or route violation occurred. This passes the experiment only, not all BUILD gates. |
| `FAIL` | All 10 participants qualify and complete the same disclosed offer, but 0 paid/refundable-deposit commitments occur; or a compliance, deception, privacy, or payment-route failure occurs. |
| `INCONCLUSIVE` | Fewer than 10 qualified participants; 1–2 commitments; price/scope/route changed during the test; recruitment is not independent; payment cannot legally/ethically be accepted; or missing records prevent an audit. |

## 8. Research stop rule

Additional web research must stop for a candidate when any one condition occurs:

1. The existing evidence has already established observable offers, direct community pain, and known limitations, but commercial intent/differentiation/geography still depend on actual buyer behavior. Move to the experiment design; do not seek more web proxies.
2. The next missing requirement needs owner-specific KYC, tax, payout, bank, or account facts. Move to `HOLD` for owner verification; public research cannot close it.
3. A bounded direct-source attempt is inaccessible, stale, contradictory, or remains `PARTIAL_SUPPORT` after the predeclared attempt limit. Preserve the state and move to experiment or hold; do not repeat searches.
4. The candidate fails a rejection condition: no credible buyer problem after the bounded evidence set, no lawful/maintainable scope, misleading claims required, or no viable experiment/route path. Move to `REJECT`.

## 9. F1 application — assessment only

| Gate | Current state from ledger/reports/artifacts | Result |
|---|---|---|
| A | Current signals exist but are partial. | Not PASS |
| B | Observable offers/prices exist; no product-specific real payment experiment. | Not PASS |
| C | Three direct community threads support recurring pain, but remain self-selected `PARTIAL_SUPPORT`. | Not PASS |
| D | Observable price evidence exists. | Partial only; not sufficient for BUILD alone |
| E | Capture-first/resume-version differentiation remains a hypothesis. | Not PASS |
| F | Buyer geography is `UNKNOWN`. | Not PASS |
| G | Internal creation feasibility is conditionally plausible. | Not PASS |
| H | India-to-world route eligibility and payout requirements remain unresolved. | Not PASS |
| I | Material claims retain snippet/partial limitations. | Not PASS |
| J | FX, payout, tax, bank, and complete per-sale net receipt are `UNKNOWN`. | Not PASS |

**Current F1 decision:** `VALIDATE_MORE`.

This means: stop additional web research now; F1 may only advance through an owner-approved experiment and owner-verified route/economics work. The ledger remains `VALIDATE` and is not changed by this contract.
