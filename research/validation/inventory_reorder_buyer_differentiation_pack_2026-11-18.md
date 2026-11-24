# Inventory reorder workbook buyer differentiation pack

**NON-CANONICAL · NON-LIVE · OWNER REVIEW ONLY · NOT EXECUTED**

Candidate: Small-business inventory, stock-level, and reorder-alert workbook. The source is the existing `sandbox/inventory_reorder_sandbox_prototype_v3.xlsx`. This is a free usability and stated-preference check with five independent sellers.

## 1. Eligibility screener

Ask after consent, before opening the workbook.

1. Are you 18 or older?
2. Do you currently run or help operate a small online resale business that sells physical products and holds stock it can replenish?
3. Do you personally enter or reconcile stock records manually, for example in a spreadsheet, notebook, or manually maintained tool?
4. Do you personally decide when and how much to reorder, using those records and your own judgment?
5. To your knowledge, are you the only person from your business taking part?
6. Have you already taken this study, helped develop or test this workbook, or seen its answer key?

Eligible means Yes to 1–4, one participant per independent business, and no previous participation, development, prior testing or answer-key exposure. Automated inventory features elsewhere in the business are compatible with eligibility if the participant manually maintains the stock records and owns the reorder decision being tested. Age floor and independence checks are proposed safeguards for owner review. Screen without requesting a shop name or business identifiers. A qualifying incident is scored later, so participants without one remain eligible.

## 2. Participant consent and privacy notice

[Researcher identity] is studying how small online resellers decide when to reorder. This is a voluntary, unpaid study using fictional inventory. You may skip questions or stop. With your consent, we will record a study ID, screening answers, country only, a de-identified summary of your workflow and incident, your choices and reasons for both cases, and your preference. Country is optional, but missing country means the full validation check cannot use the session as one of its five valid completions. We may report otherwise usable answers separately.

Do not share real inventory files, customer data, supplier details, financial records, credentials, identifying screenshots, store links or names. We use private storage at [approved location], with raw access limited to [approved roles]. Raw records will be deleted [approved retention rule], and only de-identified summaries will be retained as approved. To withdraw, use your study ID through [approved private withdrawal method] by [approved cutoff]. There is no recording, public response, product purchase, real reorder or marketing reuse.

Ask separately: “Do you consent to participate?” and “May we record your country for this study?” Continue the session only with participation consent. Ask “What country are you based in?” only after country consent. Record country only, or leave it blank.

## 3. Standardized participant instructions

“First answer a few questions about your usual stock workflow. Then open the supplied workbook and read its Instructions sheet. Work through both fictional scenarios on the Inventory sheet in the order given. Use the workbook and its written instructions only. For each case, tell us what you would do and what in the row led you to that decision. Leave the workbook cells unchanged. If you get stuck or see an error, report what happened. You can stop at any time. There are no real orders.”

Evaluator protocol: use the same existing v3 file, spreadsheet application and version, task order and instructions for everyone. Read the prompts verbatim, allow repetition of a prompt, and give no hints, formula explanations, cell directions or feedback until both answers and preference are recorded. Use a proposed 10-minute total limit for the two cases, subject to owner approval. Record timeouts as task failures if the workbook was functional. Stop and record technical interruption if access or rendering prevents the test. Keep the answer key private.

## 4. Pre-workbook questions

1. In the last 90 days, did you have a stockout, late reorder, or avoidable overstock? Describe one incident, what led to it, and the consequence. Say if none happened. Use a de-identified summary without actual business figures.
2. What method or tool do you currently use to record stock in and stock out, and where do you check current stock?
3. How do you decide when to reorder and how much to order? Which signals or rules do you use, and what step is difficult?

## 5. Ordinary reorder case

“At the end of a routine stock review, find synthetic SKU BELOW-01 on the Inventory sheet. Would you reorder now, wait, or do something else? If reordering, how many units does the workbook suggest? Explain the trigger.”

## 6. Oversold case

“Now review synthetic SKU NEG-01 on the Inventory sheet. What would you do now, and how many units does the workbook suggest for reorder? Explain what happened to the stock and what triggered your decision.”

## 7. Post-task questions

After each task, record action, suggested quantity and trigger using the task prompt. Ask once after both tasks:

- Which would you use for your next stock review: this workbook, the current method you described earlier, or neither? Why?
- Which exact step became easier, harder, or stayed the same? What specifically changed in that step?

## 8. Response schema

One row per pseudonymous study ID. Blank means unavailable or withheld. Use de-identified notes only.

| Field | Values |
|---|---|
| study_id | Random or sequential pseudonymous code without embedded personal data |
| participation_consent, country_consent | yes/no |
| country | Self-reported country or blank |
| adult, current_small_online_reseller, manually_tracks_stock, makes_reorder_decisions, independent_and_unexposed | yes/no/unconfirmed per field |
| incident_type, incident_summary, incident_consequence | stockout/late reorder/avoidable overstock/none/blank, with de-identified notes |
| current_stock_tracking_method, current_reorder_method | De-identified text |
| ordinary_action, ordinary_quantity, ordinary_trigger | Text, units, text |
| oversold_action, oversold_quantity, oversold_trigger | Text, units, text |
| preference, step_and_why | workbook/current method/neither/blank, with specific de-identified reason |
| administration_outcome, exclusion_or_incomplete_reason | valid/invalid/incomplete, with a short reason such as coaching, technical issue, withdrawal, or missing consented country |
| criterion_1_pain, criterion_2_tasks, criterion_3_preference | yes/no/not scorable per field |

## 9. Evaluator-only scoring

Freeze the workbook file and an answer key against the chosen runtime before recruitment. These values were read from the saved v3 file.

1. **Pain:** Yes only if the respondent describes one concrete stockout, late reorder or avoidable overstock in the previous 90 days and a real consequence. Generic complaints or no incident score No.
2. **Independent task success:** Yes only if both case responses give the correct action, quantity and trigger, using the workbook instructions alone.
   - **BELOW-01, Inventory row 3:** Reorder now, 6 units. Current stock is 4, below the reorder point of approximately 13.43. Accept equivalent wording and reasonable rounding.
   - **NEG-01, Inventory row 10:** Flag or reconcile the oversold condition and act on the reorder alert, with 10 units as the workbook’s suggested quantity. Stock-out of 10 against 5 available leaves raw stock of −5, so the workbook flags OVERSOLD and shows current stock as zero. Accept an equivalent explanation that usage exceeded stock available. Score the Inventory row only. NEG-01 is outside the current dashboard totals.
3. **Specific preference:** Yes only if the respondent chooses the workbook over their named current method for their next stock review and identifies a concrete step the workbook improves. Generic praise, choosing the current method or neither, or failing to name an improved step scores No.

Count a respondent toward the threshold only when all three criteria are Yes. Report the three criterion counts separately and retain anonymized counterexamples. With exactly five valid completions, **PASS** requires at least four all-Yes records and **FAIL** means three or fewer. Fewer than five valid completions is **INCOMPLETE**. This is observed workbook use plus stated comparative preference. No matched current-method task, actual willingness to pay, sales, buyer distribution or BUILD decision is established.

## 10. Exclusion and incomplete rules

- Ineligible, duplicate or non-independent participants, prior exposure, lack of consent or withdrawal are excluded from scoring. Follow the approved deletion procedure on withdrawal.
- Missing consented country, an unfinished session, evaluator coaching, a changed case or a workbook/runtime failure makes the session invalid for the five-person threshold. Otherwise usable results may be summarized separately if consent permits.
- Wrong answers, inability to solve a task on a functioning workbook within the approved time cap, absence of recent pain and preference for the current method remain valid negative findings. A reported inability or refusal to choose a preference after answering the question is a No for criterion 3. An unanswered required question makes the completion incomplete.
- Stop at five valid completions or the owner-approved recruitment/session limit, whichever is earlier. Record exclusions without replacing valid negative results. Pause for privacy or consent incidents. Do not score affected data.

## 11. Owner review before recruitment

- [ ] Approve the screener wording, adult safeguard, independence/exposure rule, and 90-day incident window.
- [ ] Approve the recruitment venue, channel, exact invitation, maximum recruitment effort and duration, and any community or moderator permission required.
- [ ] Approve the same existing v3 file and a supported spreadsheet application/version. Before recruitment, verify opening, recalculation and both scored rows in that runtime. The original v3 package contains saved errors in other Reorder Qty cells O5–O9. Agree how to handle these if visible, and pause the pilot if they affect the scored workflow. The QA copy is separate from the proposed participant file.
- [ ] Approve the exact participant instructions, case order, prompts, 10-minute time limit, no-coaching rule, answer key, and exclusion and stopping rules.
- [ ] Confirm the existing five-person threshold and scoring interpretations. Approve the evaluator and reviewer of de-identified results.
- [ ] Approve researcher identity, private method and tool, schema, country-consent step, and final notice. Confirm settings and metadata do not undermine the privacy notice.
- [ ] Approve private storage, raw-access roles, retention, deletion including exports, and pseudonymous withdrawal method and cutoff. Fill all bracketed values before recruitment.
