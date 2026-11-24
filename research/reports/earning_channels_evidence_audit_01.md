# Earning Channels Evidence Audit 01

**Audited report:** `research/reports/earning_channels_validation_01.md`  
**Audit/access date:** November 9, 2026  
**Scope:** Evidence audit only. No accounts were opened, no purchases were made, no products were created, no earnings were forecast, and the original earning-channel report was not modified.

## Audit method and classification normalization

The audit checked the 24 unique channels/models in the original report against current official platform, payment-provider, government, marketplace-policy, and first-party company sources where available. Truelancer appears in the original report's India/domestic section and was counted once, not twice.

The source-worker labels were normalized to the seven required classifications:

- `VERIFIED_CURRENT` — current authoritative source directly supports the claim.
- `VERIFIED_BUT_OLD` — source supports the claim, but its publication/update date is materially old.
- `PARTIAL_SUPPORT` — source supports only part of the claim, or important conditions remain unresolved.
- `SECONDARY_ONLY` — claim relies only on secondary material rather than an authoritative source.
- `INACCESSIBLE` — cited source could not be reliably accessed or extracted.
- `CONTRADICTED` — current authoritative evidence conflicts with the original report's claim.
- `UNSUPPORTED` — no adequate source supports the claim.

Absence of a GSTIN or company requirement in a platform page was not treated as proof that no GSTIN or company is required.

## Channel-level audit summary

| Channel/model | Original readiness | Audited readiness | Important claim result | Main issue |
|---|---|---|---|---|
| Upwork | REQUIRES_SKILL_OR_PORTFOLIO_BUILDING | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT | Individual access, INR payout, and no Upwork GSTIN prerequisite are supported; beginner demand/conversion and Indian tax position remain unresolved. |
| Fiverr | POSSIBLE_WITH_BASIC_VERIFICATION | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT | Individual path and payout mechanics are current; India GSTIN treatment, onboarding acceptance, and beginner conversion are not fully established. |
| Freelancer.com | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | CONTRADICTED / PARTIAL_SUPPORT | Current official fees expose a USD 20 bidding-balance requirement, 10% or USD 5 minimum project fee, and USD 50 withdrawal minimum, contradicting the report's incomplete-fee treatment. |
| Contra | REQUIRES_FURTHER_VALIDATION | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT | Self-employed individual access and 180+ payout countries are supported; India tax, exact payout currency/minimum, and live activation remain incomplete. |
| Guru | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | CONTRADICTED / VERIFIED_BUT_OLD | Current pricing exposes a 9% free-plan job fee; payout minimum/fee pages are mixed-age and India-local-bank details remain incomplete. |
| Google Business Profile + direct UPI | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT | Free profile and external UPI collection are supported, but eligibility requires a genuine in-person/service-area business and no-company/no-GSTIN status is not explicitly stated. |
| Justdial Free Listing | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT / INACCESSIBLE | Free listing and OTP flow are supported by official snippets, but the live free-listing page could not be exercised and no-GSTIN/no-company status is not explicit. |
| Sulekha | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | VERIFIED_BUT_OLD / CONTRADICTED | FAQ is visibly old; free trial is conditional, paid providers receive priority, and some categories may provide no free-trial leads. |
| Urban Company Partner | REQUIRES_SKILL_OR_PORTFOLIO_BUILDING | NOT_CONFIRMED_YET | PARTIAL_SUPPORT | Partner application exists, but skill/category/city, KYC, commission, tools, training, deductions, and payout requirements remain unresolved. |
| Truelancer | POSSIBLE_WITH_BASIC_VERIFICATION | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT / CONTRADICTED | Current fee page and older terms conflict; 20 free proposals and INR withdrawal support controlled testing, but KYC and no-GSTIN status are not explicit. |
| Internshala | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | CONTRADICTED | Free individual job applications are supported, but current terms prohibit freelancing opportunities; it is not a direct freelance-service marketplace. |
| Gumroad | POSSIBLE_WITH_BASIC_VERIFICATION | START_NOW_WITH_BASIC_VERIFICATION | PARTIAL_SUPPORT / INACCESSIBLE | India bank payout and headline fees are current; exact payout timing and some Help Center claims were not fully extractable, and Discover is not immediate. |
| Lemon Squeezy | REQUIRES_FURTHER_VALIDATION | START_NOW_WITH_BASIC_VERIFICATION | VERIFIED_CURRENT / PARTIAL_SUPPORT | India is now listed for bank payouts; new Indian Stripe accounts are invite-only, so PayPal may be the practical route. GSTIN position remains unresolved. |
| Payhip with Razorpay or PayU | REQUIRES_FURTHER_VALIDATION | START_NOW_WITH_BASIC_VERIFICATION | CONTRADICTED / PARTIAL_SUPPORT | Razorpay individual/unregistered-business onboarding is documented; processor KYC and PayU India requirements remain unresolved. |
| Etsy | REQUIRES_GSTIN | CURRENTLY_BLOCKED | VERIFIED_CURRENT / UNSUPPORTED | GSTIN and Payoneer are current hard requirements for new Indian shops; “strong discovery” was not established by the cited source. |
| Creative Market | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | VERIFIED_CURRENT / PARTIAL_SUPPORT | PAN/tax identity and payout rules are documented, but India payout method and shop approval remain account-level unknowns; local-currency payout threshold can be high. |
| Ko-fi Shop | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | PARTIAL_SUPPORT | Individual creator model and direct payouts are current; Indian PayPal/Stripe receiving and domestic-payment limitations require confirmation. |
| Instamojo Digital Products/Online Store | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | PARTIAL_SUPPORT / CONTRADICTED | Current digital-product fee may be 10% + INR 3 on the free/basic plan, not the report's 5% + INR 3; individual/no-GSTIN eligibility remains unresolved. |
| Razorpay Payment Links/Pages | REQUIRES_REGISTERED_BUSINESS | NOT_CONFIRMED_YET | CONTRADICTED / PARTIAL_SUPPORT | Current material describes individual/unregistered-business onboarding; KYC is still required, and the product supplies collection rather than digital delivery or discovery. |
| PLR.me | REQUIRES_PAID_SETUP | CURRENTLY_BLOCKED | VERIFIED_BUT_OLD / UNSUPPORTED | Commercial license rights and prices are visible, but the license was last updated October 22, 2020 and India payment/no-company/no-GSTIN startability is unsupported. |
| IDPLR | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | PARTIAL_SUPPORT / UNSUPPORTED | Product-specific rights are documented; current lifetime price is promotional/reference-dependent and India payment/no-company/no-GSTIN launchability is unsupported. |
| PLRProducts.com | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | PARTIAL_SUPPORT / UNSUPPORTED | Product licenses support different rights; current FAQ does not confirm all payment methods claimed, and India launchability is unsupported. |
| Resell Rights Weekly | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | PARTIAL_SUPPORT / INACCESSIBLE / UNSUPPORTED | Free membership is current, but individual licenses control, provenance is user responsibility, cited terms were not independently confirmed, and India payment/tax launchability is unsupported. |
| Direct creator/publisher license | REQUIRES_FURTHER_VALIDATION | NOT_CONFIRMED_YET | UNSUPPORTED | No specific licensor, contract, price, rights chain, or India compliance path was identified; this remains a proposed model, not a verified channel. |

## START_NOW recheck

| Channel | Original classification | Audited classification | Evidence reason | Major blocker | Next verification needed |
|---|---|---|---|---|---|
| Google Business Profile + direct UPI | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | Free profile and external UPI collection are supported; the owner can begin only with a genuine eligible in-person/service-area service. | Online-only services are not eligible; no-company/no-GSTIN status is not explicitly ruled out. | Confirm the exact service category, service-area eligibility, Google verification method, and Indian tax position. |
| Justdial Free Listing | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | Free listing and OTP onboarding are supported by official materials/snippets. | Live free-listing page returned an access error; lead quality and no-GSTIN/no-company status are not verified. | Exercise the live listing flow with the owner's actual service details and confirm current verification requirements. |
| Internshala | START_NOW | START_NOW_WITH_BASIC_VERIFICATION | Individual job/internship applications are free and do not require a company account. | Current terms prohibit freelancing opportunities; it cannot be treated as a direct freelance-service marketplace. | Use only for legitimate jobs, internships, remote employment, or part-time roles; do not use it to sell freelance gigs. |

**START_NOW result:** All three original `START_NOW` classifications survive only as qualified `START_NOW_WITH_BASIC_VERIFICATION`; none is `CONFIRMED_START_NOW`.

## High-impact contradictions and unsupported claims

1. **Internshala as a freelance/service channel — CONTRADICTED.** Current terms prohibit freelancing opportunities. It may remain an early-cash-flow job channel, not a direct freelance marketplace or service-validation channel.
2. **Freelancer.com fee uncertainty — CONTRADICTED.** Current official fees expose a USD 20 minimum account balance before bidding, a 10% or USD 5 minimum project fee, and a USD 50 minimum withdrawal after fees.
3. **Guru fee uncertainty — CONTRADICTED.** Current official pricing exposes a 9% job fee on the free Basic plan; the original report understated current fee evidence.
4. **Payhip/Razorpay registered-business blocker — CONTRADICTED.** Current Razorpay material describes individual/unregistered-business onboarding, though KYC and approval remain required.
5. **Payhip payout uncertainty — CONTRADICTED.** Current Payhip integration pages state Razorpay and PayU transactions are processed instantly and funds are received immediately after each transaction, subject to processor holds/KYC.
6. **Etsy “strong marketplace discovery” — UNSUPPORTED.** The cited source establishes listing/search mechanics, not strong discovery, qualified demand, conversion, or profitability.
7. **Instamojo fee claim — CONTRADICTED.** Current evidence indicates 10% + INR 3 for digital products on the free/basic plan; 5% + INR 3 applies to a paid plan.
8. **PLR.me current-license assumption — VERIFIED_BUT_OLD.** The official license page states last updated October 22, 2020.
9. **Legal-reselling India readiness — UNSUPPORTED across providers.** Provider checkout methods do not establish that an Indian individual without a company or GSTIN can purchase, pass KYC, receive payouts, or legally operate under Indian tax/foreign-exchange rules.
10. **No-company/no-GSTIN claims — generally PARTIAL or UNSUPPORTED.** The absence of a stated requirement is not affirmative proof that the owner's exact account can start without those documents.

## Evidence totals

- **A. Total important claims audited:** 130
- **B. VERIFIED_CURRENT:** 48
- **C. VERIFIED_BUT_OLD:** 8
- **D. PARTIAL_SUPPORT:** 50
- **E. SECONDARY_ONLY:** 0
- **F. INACCESSIBLE:** 3
- **G. CONTRADICTED:** 7
- **H. UNSUPPORTED:** 14

The totals count unique claim instances across the 24 unique channels/models. Claims duplicated across the original report's Truelancer references were counted once.

## Channels needing fresh evidence

- **Number of channels needing fresh evidence:** 24

Every audited channel has at least one claim requiring live onboarding, current account-specific confirmation, a current tax/compliance check, stronger demand evidence, or replacement of old/partial/contradicted documentation. This does not mean every channel is unusable; it means no channel is fully cleared for action from public evidence alone.

## Dates

- **Oldest source still materially relied upon:** 2019 — Sulekha FAQ copyright/operational material. Its age is a material limitation.
- **Newest source used:** November 9, 2026 — audit access date and current official-source review.
- Other materially relevant dates include Truelancer terms last updated April 27, 2020; PLR.me license last updated October 22, 2020; Guru job-fee page updated September 18, 2024; Creative Market payout guide updated January 29, 2025; Truelancer withdrawal article June 3, 2025; Payhip PayU page updated December 17, 2025; Contra payout article August 6, 2026; and current 2026 platform pages.

## Audit status

**PASS_WITH_GAPS**

The original report contains substantial current official evidence, but no channel is fully cleared as `CONFIRMED_START_NOW`. The three original START_NOW channels survive only with basic verification and important scope limits. High-impact fee, eligibility, platform-role, payout, and licensing claims require correction or live verification before spending money, opening accounts, or selecting a channel.

## Source register used in the audit

Representative authoritative sources checked include:

- Upwork Help: https://support.upwork.com/hc/en-us/articles/360041114713-How-India-GST-works-for-freelancers
- Fiverr Help: https://help.fiverr.com/hc/en-us/articles/6348992414097-Verifying-your-identity-as-a-new-freelancer
- Freelancer fees: https://www.freelancer.com/feesandcharges
- Contra terms/payouts: https://contra.com/policies/terms and https://client-help.contra.com/en/articles/9708244-payout-options-for-contractors
- Guru pricing: https://www.guru.com/pricing-freelancer/
- Google Business Profile eligibility: https://support.google.com/business/answer/13763036?hl=en-IN
- NPCI UPI FAQs: https://www.npci.org.in/what-we-do/upi/faqs
- Justdial listing: https://www.justdial.com/Free-Listing
- Sulekha FAQ: https://www.sulekha.com/local-services/business-owners/business/faq
- Urban Company partner signup: https://partner.urbancompany.com/professional-sign-up
- Internshala terms: https://internshala.com/terms/
- Truelancer fees: https://www.truelancer.com/legal/fee-charges
- Gumroad payout/fees: https://gumroad.com/help/article/13-getting-paid and https://gumroad.com/help/article/66-gumroads-fees
- Lemon Squeezy supported countries/payouts/fees: https://docs.lemonsqueezy.com/help/getting-started/supported-countries and https://docs.lemonsqueezy.com/help/getting-started/getting-paid
- Payhip integrations: https://help.payhip.com/article/368-connect-your-razorpay-account and https://help.payhip.com/article/370-connect-your-payu-account
- Razorpay onboarding: https://razorpay.com/blog/minimum-documents-payment-gateway-onboarding-india/
- Etsy India seller requirements: https://help.etsy.com/hc/en-in/articles/6742925359255-How-to-Accept-Payments-as-a-Seller-in-India
- Creative Market tax/payouts: https://support.creativemarket.com/hc/en-us/articles/115004015634-Shop-Owner-Guide-to-Taxes-Payouts
- Ko-fi payment methods: https://help.ko-fi.com/hc/en-us/articles/24482435253661-What-payment-methods-are-available-on-Ko-fi
- Instamojo pricing/payments: https://www.instamojo.com/online-payments/
- PLR.me license: https://www.plr.me/license
- IDPLR terms: https://www.idplr.com/product-terms-explained
- PLRProducts FAQ: https://www.plrproducts.com/product-orders-faq
- Resell Rights Weekly disclosure: https://resell-rights-weekly.com/members/disclosure.php

All web checks were accessed on November 9, 2026 unless a different publication/update date is stated above. No account onboarding was completed.
