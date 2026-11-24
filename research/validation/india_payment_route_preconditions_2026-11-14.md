# India Payment-Route and Unit-Economics Preconditions — Read-Only Verification

**Verification date:** 2026-11-14 (IST)  
**Scope:** Preconditions for a future, owner-approved paid F1 validation experiment only. No account, KYC, bank, payment, product, experiment, or publication action was performed.  
**Owner context:** Individual in New Delhi, India; no registered company; no GSTIN; bootstrap budget.  
**Routes limited to existing project evidence:** Gumroad, Lemon Squeezy, and Payhip + Razorpay.

## Decision rule

`H` and `J` in `validate_to_build_decision_contract_v1.md` still require owner-specific approval/eligibility and complete route costs. A documented platform feature is not proof that this owner will be accepted or can legally use it.

## Route comparison

| Route | Individual onboarding | Company / GSTIN | International buyer capability | India payout | Small validation-experiment suitability | Result |
|---|---|---|---|---|---|---|
| Gumroad | **CONDITIONAL:** official docs require government photo ID plus proof of residence **or** a business registered in the selected country. India bank payout is documented. Actual approval remains `UNKNOWN`. | Company is not stated as required for a resident individual; business documents apply if applicable. GSTIN onboarding requirement is `UNKNOWN`. | Cards, PayPal, and location-dependent local methods are documented; exact buyer-country/currency coverage is `UNKNOWN`. | Local Indian bank payout in INR. | **Most documented, conditional:** refunds exist, but explicit pre-order/refundable-deposit workflow is not documented and refund needs sufficient balance. | Strongest documentation; not execution-ready. |
| Lemon Squeezy | **CONDITIONAL:** new merchants verify personal information and government ID. A verified Personal or Business PayPal account is accepted. For India without an approved Stripe account, PayPal is required for payouts. | Company requirement not stated for the PayPal path. GSTIN onboarding requirement is `UNKNOWN`. | Purchases are allowed except listed unsupported countries; 130 display currencies are supported and checkout settles in USD. | India fallback is verified PayPal payout in USD. | **Conditional:** full/partial refunds are supported, but a pre-order/refundable-deposit workflow was not verified. | Viable only after owner verifies PayPal/KYC and full payout costs. |
| Payhip + Razorpay | **UNKNOWN:** Payhip documents that Razorpay serves sellers in India, but Razorpay’s acceptance/KYC criteria for this owner were not established by the reviewed sources. | Company and GSTIN requirements are `UNKNOWN`. | Razorpay documentation states India sellers can accept payments from 180+ countries; regional payment methods vary. | Payhip says Razorpay payments are processed instantly; exact settlement currency/terms are not established. | **Technically documented:** Payhip documents a pre-order workaround and refund path, but gateway eligibility/costs remain unresolved. | Experiment feature fit is strongest; owner route feasibility is not verified. |

## Source register and verified facts

### 1. Gumroad

| Field | Verified fact / status |
|---|---|
| Official sources | [Pricing](https://gumroad.com/pricing), [Getting paid](https://gumroad.com/help/article/13-getting-paid), [Payout settings](https://gumroad.com/help/article/260-your-payout-settings-page), [Refunds](https://gumroad.com/help/article/47-how-to-refund-a-customer) |
| Publication/update date | Not shown on reviewed pages. |
| Access date | 2026-11-14 (IST). |
| KYC / tax identity | Government-issued photo ID; proof of residence in selected country or a business registered there. Gumroad also lists legal name, date of birth, phone number, address, government ID number, photo ID, and proof of address as possible Stripe verification requests; company tax ID/business registration are “if applicable.” |
| Buyer payments/currencies | Cards, PayPal, and buyer-location-dependent local methods are documented. Exact supported buyer currency list is `UNKNOWN`. |
| India payout | India is listed for local-bank payout in INR. Standard payout minimum is USD 100 unless a country-specific higher minimum is listed; India has no higher minimum displayed. India bank payout day is Tuesday. |
| Settlement / FX | Weekly/monthly/quarterly payouts hold sales at least 7 days; bank arrival may take 2–7 business days. Currency conversion occurs at sale time and Gumroad describes rates as typically mid-market; exact FX/conversion charge is not stated. |
| Fees | Direct-link/profile sale fee: 10% + USD 0.50 per transaction. No separate card-processing fee is stated on the reviewed current pricing page; the separately applicable processing component is therefore `UNKNOWN`. India bank-payout fee is `UNKNOWN`. PayPal payout, not the documented India bank route, has a 2% payout fee. |
| Refundable deposit suitability | Full/partial refunds are possible through Gumroad, but only if the seller balance can cover the refund. Explicit support for a refundable-deposit or pre-order workflow is `UNKNOWN`; refund processing also retains underlying processor fees. |

### 2. Lemon Squeezy

| Field | Verified fact / status |
|---|---|
| Official sources | [Supported countries](https://docs.lemonsqueezy.com/help/getting-started/supported-countries), [Verify identity](https://docs.lemonsqueezy.com/help/getting-started/verify-your-identity), [Getting paid](https://docs.lemonsqueezy.com/help/getting-started/getting-paid), [Fees](https://docs.lemonsqueezy.com/help/getting-started/fees), [Currencies](https://docs.lemonsqueezy.com/help/payments/currencies), [Refund order](https://docs.lemonsqueezy.com/help/orders/refund-order) |
| Publication/update date | Not shown on reviewed pages. |
| Access date | 2026-11-14 (IST). |
| KYC / tax identity | New merchants must provide personal information and a photo of government-issued ID before selling. A verified Personal or Business PayPal account may receive PayPal payouts. Additional documents may be requested. |
| India route | Official supported-countries documentation says India bank payout needs a pre-approved Stripe account; without it, an Indian merchant must use PayPal for payouts. |
| Buyer payments/currencies | Purchases are allowed from all countries except the provider’s listed unsupported customer countries. Store may display one of 130 supported currencies, but all checkout transactions are processed in USD at mid-market conversion with no additional conversion fee stated for checkout. |
| Payout / FX | PayPal payouts are USD. The provider says PayPal may charge conversion/withdrawal fees after receipt; exact amount is `UNKNOWN`. Bank payout conversion uses mid-market at payout, but this is not the documented India fallback. |
| Fees | Platform fee: 5% + USD 0.50. Additional 1.5% applies to international (outside US) transactions; another 1.5% applies to PayPal transactions. Non-US PayPal payout fee: 3%, capped at USD 30 per payout. |
| Threshold / settlement | USD 50 minimum payout. Net sales held 13 days; payouts are created on the 1st and 15th and may take 1–5 days to appear in a bank account. |
| Refundable deposit suitability | Full or partial order refunds are documented at any time; a specific refundable-deposit/pre-order feature is `UNKNOWN`. |

### 3. Payhip + Razorpay

| Field | Verified fact / status |
|---|---|
| Official sources | [Payhip pricing](https://payhip.com/pricing), [Connect Razorpay](https://help.payhip.com/article/368-connect-your-razorpay-account), [How Payhip pays sellers](https://help.payhip.com/article/173-how-do-i-get-paid), [Pre-orders](https://help.payhip.com/article/144-pre-orders), [Refund a transaction](https://help.payhip.com/article/147-how-do-i-refund-a-transaction) |
| Publication/update date | Razorpay connection page: 2025-12-31. Payhip seller-payout page: 2026-03-03. Pre-order page: 2026-03-17. Pricing/refund-page publication date not shown. |
| Access date | 2026-11-14 (IST). |
| KYC / tax identity | `UNKNOWN` from reviewed official Payhip sources. Payhip requires connection to a supported processor; the route needs a Razorpay account. Razorpay acceptance/KYC/tax onboarding facts for this owner were not independently established here. |
| Buyer payments/currencies | India sellers can accept payments from 180+ countries through Razorpay. Cards and regional methods are listed; exact available methods vary by region. Payhip account currency must match Razorpay account currency; exact supported currencies are `UNKNOWN`. |
| Payout | Payhip says Razorpay payments are processed instantly and the seller receives the full payment before Payhip fees; Payhip fees are billed monthly to a preferred credit card. Exact Razorpay settlement currency, payout/withdrawal fee, hold period, and bank timing are `UNKNOWN`. |
| Fees | Payhip Free plan: 5% transaction fee, USD 0 monthly. Razorpay’s standard online fee is described as starting/ranging from 2%, varying by country/region/payment method; exact fee for the owner and buyer route is `UNKNOWN`. |
| Refundable deposit suitability | Payhip documents a pre-order workaround using a placeholder/instructions and says pre-orders can be cancelled by refunding customer payments through the connected provider. This is a documented product mechanism, but legal/ethical use and actual gateway eligibility remain unverified. |

## Unit-economics calculation rule and result

The decision contract requires: `test price − platform fee − payment-processing fee − payout fee − verified FX/conversion charge = estimated net receipt`.

No owner-approved F1 test price exists. No missing value is assumed to be zero.

| Route | Unit-economics status | Missing required inputs |
|---|---|---|
| Gumroad | `INCOMPLETE` | Owner-approved test price; separately stated processing component; India bank payout fee; exact FX/conversion charge; applicable owner tax treatment; refund/chargeback cost. |
| Lemon Squeezy (India PayPal fallback) | `INCOMPLETE` | Owner-approved test price; buyer payment method/location needed to determine surcharges; actual PayPal conversion/withdrawal cost; owner tax treatment; whether this owner’s verified PayPal account is accepted. |
| Payhip + Razorpay | `INCOMPLETE` | Owner-approved test price; actual Razorpay fee for owner/buyer/payment method; settlement/payout/withdrawal cost; FX charge; payout currency; applicable owner tax treatment; owner eligibility. |

## Best-supported future route

**Gumroad is the strongest documented route for this owner’s future experiment.** Its official documentation directly covers India INR bank payout, an individual-resident verification path, direct-sale fee, standard threshold, hold period, and refunds. It remains only **conditionally feasible**, not approved or ready: actual account acceptance, owner tax/GST treatment, exact India payout/FX cost, buyer-currency coverage, and a transparent refundable-deposit workflow still require owner verification and separate approval.

## Gate effect

This verification does not pass F1 gate H or J. It narrows the preferred route for a future approved verification step; it does not create a selling route, calculate a final net receipt, or authorize the F1 experiment.
