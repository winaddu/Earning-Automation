# F1 free buyer-intent execution pack

**NON-CANONICAL · DESIGN/REVIEW ONLY · OWNER APPROVAL PENDING**

Source: `f1_free_buyer_intent_draft_2026-11-18.md`. Before any use, resolve the bracketed fields and complete the owner checklist. Use the same screener, questionnaire and concept for every participant.

## A. Recruitment copy

**Currently applying for jobs?** We're reviewing how people track applications and follow-ups. If you're 18 or older, currently applying, submitted at least 20 applications in the past 90 days, and ran into at least two tracking problems such as missed follow-ups, unclear stages or difficulty finding a past application, you can check eligibility at [owner-approved private response link]. Please keep personal examples out of the comments. Participation is voluntary and unpaid. There is no product offer or waitlist.

## B. Consent and privacy notice

[Researcher or team] is studying how job seekers organize applications and follow-ups. Before you start, please read this notice. Taking part is voluntary. You may skip any question or stop. If we cannot confirm eligibility, we will stop the screener there.

We use a participant ID instead of your name. We collect your consent and screening answers, optional country, an anonymized example of your workflow and a tracking problem, tools or methods you use, feedback on the proposed workflow and a hypothetical price, and whether the response was completed or excluded. Please leave out names, email addresses, résumés, job or application links, screenshots, employer names and real interview notes.

Responses are stored privately in [approved storage]. Only [approved roles] can access raw responses. We plan to delete raw responses within 30 days after analysis and keep only de-identified counts and paraphrases. You may request withdrawal using your participant ID via [approved method] until [approved cutoff]. We use responses for this study only. There are no recordings, direct quotations, marketing reuse or additional third-party uploads under this notice. There is no payment, order, waitlist, product access or promise of a job outcome.

**Consent:** Do you agree to take part under this notice? **Yes / No.** Continue only after Yes.

## C. Eligibility screener

1. Are you 18 or older? **Yes / No.**
2. Are you currently applying for jobs? **Yes / No.**
3. How many job applications did you submit in the past 90 days?
4. Which of these did you experience in the past 90 days? Select all that apply: missed or uncertain follow-up, lost job description, unclear application stage, unclear résumé version, difficulty finding a previous application, or none of these.

Screen each person once. Continue only with consent, Yes to questions 1 and 2, at least 20 applications, and at least two of the five issues. If an answer is missing and eligibility cannot be verified, stop the screener.

## D. Final questionnaire

Show the screener first. Use Q1–Q3 below before showing the concept in E. Then ask Q4–Q6.

1. Walk through how you recorded and followed up on your most recent application. Where did you keep its stage, follow-up date, job description, résumé version and interview notes? Describe where you kept them without sharing any actual documents, links, names or notes.
2. In the last 30 days, how many applications had at least one of the screening problems? Describe one specific incident, what you did and what it cost you in time, a missed action or duplicate work. If there was no consequence, say so. Omit identifying details.
3. Which tool or method do you use now? What other free or paid tool or method have you tried or considered? What works well in each? Which step remains hard or missing?
4. For the incident you described, rate the proposed workflow against your current method and against the specific alternative you named. For each, choose **meaningfully better / about the same / worse**. Which step would change, and why? Where would F1 add friction or still fall short?
5. If a finished tracker with only those features were offered at a **hypothetical one-time USD 10 price**, would that feel like **good value / fair / poor value / unclear**? Would you **consider it / be unsure / rule it out** at that price? Why? This is a stated opinion. There is no order, waitlist or payment.
6. What country are you in? You may decline. Please do not provide a city or address.

## E. Standardized F1 concept

> F1 is a proposed tracker. When you apply, you create one record with the application stage, next follow-up date, job-description reference, and résumé version. You add interview notes to that same record. This is a research description only. No tracker is being offered.

## F. Response-record schema

Use nullable fields for skipped answers and steps never reached. Unconfirmed eligibility never qualifies. Free text contains anonymized summaries only.

| Fields | Type or values |
|---|---|
| participant_id | Pseudonymous identifier |
| consent, adult_eligible, currently_applying | Boolean or null |
| applications_last_90_days | Non-negative integer or null |
| screening_issues | List of the five screener values, empty for none, null if unanswered |
| country | Country only or null, optional |
| workflow_summary, incident_summary, incident_consequence | Anonymized text or null |
| affected_applications_last_30_days | Non-negative integer or null |
| current_method, named_alternative, remaining_gap | Anonymized text or null |
| rating_vs_current, rating_vs_alternative | meaningfully better, about the same, worse, or null |
| comparison_rationale | Anonymized text or null |
| hypothetical_usd_10_value | good value, fair, poor value, unclear, or null |
| hypothetical_usd_10_consideration | consider it, unsure, rule it out, or null |
| hypothetical_usd_10_reason | Anonymized text or null |
| completed, exclusion_reason | Boolean completion flag and optional brief reason |

## G. Owner review checklist

- [ ] Approve the target segment and intended geography.
- [ ] Approve the 10-person cap and stopping rule, including the proposed one recruitment post and seven calendar days.
- [ ] Approve the exact concept, screener and questionnaire, including hypothetical USD 10 wording.
- [ ] Approve the decision thresholds below.
- [ ] Approve one recruitment channel, the exact copy and the private response method. Obtain moderator or community permission where required.
- [ ] Approve the consent and withdrawal notice. Resolve researcher identity, withdrawal method and cutoff, and all other bracketed fields before use.
- [ ] Approve the collection tool and exact fields. Check its metadata and disable automatic email collection where possible.
- [ ] Approve private storage, access roles, retention and deletion, including the proposed raw-response deletion within 30 days of analysis.
- [ ] Approve who reviews de-identified results.

**Scoring for owner review only.** Use the first 10 independent, eligible, consenting valid completions. Pain-positive requires problems on at least two applications in 30 days and a concrete consequence. Differentiation-positive requires pain-positive, a current method and one named alternative, a meaningfully better rating against both for the incident, and a specific explanation. **PASS** requires ten valid completions, at least six pain-positive and at least five differentiation-positive. **FAIL** requires ten valid completions and two or fewer pain-positive or two or fewer differentiation-positive. **MIXED** covers every other ten-person result or fewer than ten valid completions within the cap. Stop for privacy or consent issues and exclude affected material. Price opinions do not affect scoring or establish willingness to pay. A later paid test requires separate approvals.
