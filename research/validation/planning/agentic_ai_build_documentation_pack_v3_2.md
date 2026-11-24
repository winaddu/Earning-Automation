# Personal Agentic AI and Earning Automation — Build Documentation Pack v3.2

Date: 21 November 2026. NON-CANONICAL DESIGN / OWNER REVIEW ONLY.
Content identity: SHA256 of exact UTF-8 file bytes is recorded in companion documentation_v3_2_manifest.json; a self-embedded whole-file hash is intentionally avoided because it changes the hashed bytes.

Status: documentation draft v3.2; owner-confirmed Step 1 scope clarification, not a new implementation authorization. Prior independent/Judge reviews apply to v3.1; this amended version has not been independently re-reviewed.  no implementation, account change, approval, product selection or execution permission. This pack supplements and corrects the reviewed v2 blueprint; canonical decision contract and current code take precedence. No perfection, revenue, model diversity or runtime certification is claimed.

## 1. Source baseline and completeness

Authoritative project references: `research/validation/validate_to_build_decision_contract_v1.md`, `tools/select_opportunity.py`, `tools/intake_experiment_scenario.py`, `my_agent/main.py`, ledger and validator/tests. Read actual source, not source filenames alone.

Captured planning references in `/tmp/council-transfer-2026-11-21/`: reviewed v2 blueprint, capability audit, Manus project review, guide and skill snapshots, Notion snapshots, Mistral sources, Make exports and Hermes manifest. Temporary staging is not durable backup; cloud library copies exist for reviewed materials, but not every attachment is independently accessible to every reviewer. Keep originals at their source and verify durable export before deleting staging. Do not import unrelated private tabs or credentials.

| Asset | Captured / author inspection | Independent current functional verification | Remaining limitation |
|---|---|---|---|
| Hermes source snapshot | 73 original file hashes match on this review | NOT_INSPECTED for current runtime; capture/read checks only | This establishes preservation, not execution quality |
| Manus intended Agentic AI Assistant | Instructions, research spec, .hermes and IDEA rendered text read; integration guide captured | NOT_INSPECTED for current runtime; capture/read checks only | README blank preview; executable skill packages and actual connectors not tested |
| Manus skills | Relevant descriptions and existing knowledge skill text inspected | NOT_INSPECTED for current runtime; capture/read checks only | Package integrity/dependencies/operation not established |
| Notion | 22 pages and existing agent instructions/settings captured | NOT_INSPECTED for current runtime; capture/read checks only | Linked databases/attachments incomplete; BLOCKER: skip-approvals ON blocks executor adoption |
| Mistral | Library originals, skill, code snapshots | NOT_INSPECTED for current runtime; capture/read checks only | Supporting code incomplete; one nominal PDF is text; no runtime proof |
| Make | Four scenario exports | NOT_INSPECTED for current runtime; capture/read checks only | Missing Sheets connections; media-specific patterns, no generic earning runtime proof |
| Teamily | Council, library and bounded reading checks | NOT_INSPECTED for current runtime; capture/read checks only | Some detailed-source access refused; not universal recall or model diversity proof |
| AppFlowy | Relevant workspace UI inspected | NOT_INSPECTED for current runtime; capture/read checks only | Brain map and source retrieval not established |

README may remain excluded from initial implementation only if no requirement depends on it; record owner-visible exclusion and equivalent authoritative source. Never silently mark missing assets read. Historical IDEA local-first guidance is source history; current objective is online use, not a final hosting decision. Financial-market links are not digital-product demand evidence.

## 2. Product requirements / PRD

User: one owner directing a personal all-rounder assistant across separate projects. Its earning scope is extensible across digital products, AI agents, small AI workflows, business automations and software/tools for small-business use cases. Templates, printables/books, workbooks, simple software and voice-call agents are examples, not an exhaustive product catalogue or selected winners. Future product types may be assessed under the same goal/evidence/feasibility/approval framework; no arbitrary product type is assumed already supported or buildable. A voice-call agent is an owner-provided scope example only: its product-specific conversation logic, voice/telephony integrations, tests, costs, consent/privacy and support requirements must be specified and verified before execution. Integration alone is not presumed sufficient. No voice agent build, phone call or new product selection is authorized by recording this scope. F1 job-seeker branch remains paused.

Step 1 — goal and scope intake: identify the requested outcome, target user/problem, reusable sources/components, constraints, budget, required capabilities and acceptance evidence. Distinguish reusable manager infrastructure from product-specific modules still to build/test. Do not restrict opportunity discovery to an earlier example or claim universal capability. The output is a scoped task brief, not a winner, approval or completed product. This scope clarification was explicitly requested by the owner on 21 November 2026.

Owner experience: submit goal → see scope and retrieved sources → see plan and blockers → inspect evidence/drafts → approve exact consequential actions → see actual result and next safe action. A private webpage is optional presentation, not the execution engine. Free-intent readiness is a non-canonical planning assessment, never GateB payment proof. Only explicitly scoped read-only inspection, private drafting and isolated local verification may proceed within existing task authorization. That authority never covers contract section3 blocker8 customer/account/spending/payment/product/publishing actions; those require prior explicit owner authorization identifying action and scope, and applicable payload/cost/expiry. Reversibility alone never authorizes them.

Success for the first engineering slice: a source-backed saved-evidence brief, recoverable task record, explicit unknowns and denied unapproved side effects. No buyers, new research, product build, listing or paid calls. 95% autonomy is an aspiration measured as owner interventions and time per completed task; not an acceptance promise.

Non-goals now: autonomous live sales, payment collection, unattended credentials/auth, universal memory, replacing the existing eligibility engine, broad market research reruns, changing canonical states.

## 3. Architecture and responsibility

Owner UI → Manager → task store/event log + project-scoped source retrieval → typed specialists → deterministic evidence/QA adapters → owner approval boundary → default-off effect adapters → read-back/reconciliation → report.

Manager routes and verifies; it cannot overrule missing gate evidence. Existing selector and ledger validator remain the business authority. Specialists return proposals/evidence, not permission. Judge reviews disagreements, not evidence truth by vote. Store and approval service enforce rules outside model text. No provider is selected until capability/cost tests pass.

Roles: research/evidence; business/economics; architecture; builder; independent QA/security; reporting; Judge. For initial slice only manager, read-only evaluator, source retrieval and review are needed. Roles need not be separate models. Record actual provider/model when available; otherwise UNKNOWN. Do not describe AI roles as credentialed professionals.

## 4. Proposed data/interface reference

These are future implementation schemas, not migrated canonical fields. Identifiers are immutable within a project; schema_version required on each record. Reject missing required fields, invalid enums, unexpected authority escalation and cross-project references.

- Source: source_id, project_id, locator, capture_time, accessed_time, source_type, content_hash, content_version, retrieval_status, geography, sensitivity, allowed_roles, limitations, supersedes, conflict_ids, freshness_policy_ref. Retrieval enum: VERIFIED_CURRENT / PARTIAL_SUPPORT / INACCESSIBLE / CONTRADICTED / UNSUPPORTED / UNKNOWN. A captured text hash establishes snapshot identity, not current factual truth.
- Claim: claim_id, project_id, exact_claim, source_refs with quoted location, material_requirement_ids, classification, independent_source_family, geography, verification_time, verifier, limitations. Owner-reported facts stay owner-reported; never manufacture claim IDs for imported evidence.
- Task: task_id, project_id, goal, scope, source_versions, stage, status, version, worker, attempt_count, max_attempts, deadline, artifact_refs, blocker_refs, approval_refs, next_safe_action. Status enum PENDING/RUNNING/BLOCKED/OWNER_REVIEW/COMPLETED/FAILED/CANCELLED. Business eligibility remains a separate field.
- Event: event_id, project_id, task_id, event_type, previous_version, new_version, time, actor, source/artifact refs. Append-only; corrections create superseding records.
- ExperimentProtocol: protocol_id/version/hash, candidate_id, purpose FREE_INTENT or PAYMENT or USABILITY, segment, geography collection/consent, stimulus hash, named alternatives, metrics, cohort/thresholds, exclusion rules, stopping rules, privacy, route/payment prerequisites, authority/owner approval refs. Missing candidate-specific authoritative criteria blocks evaluation.
- ApprovalIntent: intent_id, logical_action_key, project/task, action_type, target, payload_hash, artifact_hashes, route/price/currency/cost cap if applicable, scope, expires_at, approver, granted_at, revoked_at, state, consumed/result refs. No access tokens inside records.
- ActionResult: intent_id, provider_ref, outcome NOT_ATTEMPTED / VERIFIED_SUCCEEDED / VERIFIED_FAILED / UNKNOWN, observed_time, readback_artifact, reconciliation_status.
- VerificationResult: requirement_id, test_id, source versions, artifact hash, runtime/version, method, expected, observed, result PASS/FAIL/NOT_RUN/BLOCKED, evidence_ref, reviewer and limitations.

Additional required proposed records (references to current business records, not replacement gates):
- GateAssessment: candidate_id, contract_version/hash, gate_letter A–J, canonical_gap_id, canonical_status_raw, gate_pass boolean, evidence_claim_ids/source_ids, blocker_reason, evaluator_version, assessed_at, source_snapshot_hash. Canonical known non-passing states OPEN/FAIL/UNKNOWN/PARTIALLY_RESOLVED stay non-passing; missing, unrecognized or malformed statuses fail closed. PASS requires valid supporting evidence under existing validator/selector. Preserve raw status; no invented migration or model override. Decision: BUILD_ELIGIBLE / VALIDATE_MORE / REJECT; owner_selection is a separate nullable approved record, never part of deterministic eligibility.
- RouteEconomics: scenario_id, candidate_id, approved_route_ref, price decimal string, currency, buyer_geographies, platform_fee, processor_fee, payout_fee, fx_cost, bank_cost, required_per_sale_cost, applicable_taxes, refund_chargeback_policy, payout_currency, evidence_refs, as_of, assumptions and calculation_status. Each cost has amount/rate/fixed basis, currency, included_in_other_fee_ref, source/date and status. Unknown is nullable with blocker, never zero. FX has source/base/quote/rate/time and conversion path. Explicitly zero costs need source proof. Refund policy is not a guessed refund rate. Per-sale net receipt remains UNCALCULABLE until required terms and non-duplicated conversion/tax treatment are known; no profit assertion.
- FreshnessPolicy: policy_id/version, claim_type/materiality, governing source, valid_from, review_trigger, expiry_rule or event-based recheck, geography, reviewer_role, owner_acceptance_ref where owner-specific, current applicability decision and explanation. Evidence analyst proposes; independent reviewer checks; owner approves owner-specific attestations/accepts consequential-use policy. Unknown applicability blocks dependent gate; no default universal duration.

Owner authentication control: approval UI requires an authenticated owner principal in a server-managed session and explicit confirmation of the displayed action/payload hash. Bind principal and session to immutable audit event; model/tool/worker identities cannot sign owner approvals. Check session validity, CSRF protection, scope, revocation and expiry server-side atomically at dispatch; reject forged, replayed, cross-project or stale approval tokens. Reauthentication for sensitive operations uses the selected platform's supported controls, not copied credentials. If platform cannot enforce this, executor remains disabled. Non-live tests must include spoofed owner messages, role impersonation, expired sessions and concurrent revocation.

Historical F1 section7 regression: only under that unchanged example, PASS requires all10 qualified, at least3 real commitments and at least3 payers valuing the difference, countries and no violation; FAIL includes zero commitments after10 valid completions or compliance/deception/privacy/route failure. INCONCLUSIVE includes fewer than10 qualified, 1–2 commitments, mid-test price/scope/route change, non-independent recruitment, unlawful/unethical payment or unauditable missing records. Overlap in section7 payment-route failure versus inability to accept payment is not resolved by inventing precedence: return BLOCKED_CONTRACT_AMBIGUITY for that overlap until authority clarifies. For ANY zero-match or multiple-match historical result, keep business outcome VALIDATE_MORE (unless a separate independently established canonical rejection condition applies), record adapter blocker BLOCKED_CONTRACT_AMBIGUITY and request authoritative clarification; never invent result precedence. Regression fixtures include 10 qualified/3 payments/only2 differentiated preferences (no matching result) and fewer-than10 plus privacy violation (overlap). These fixtures remain historical, F1 paused; new protocols require their own approved criteria and corresponding all-edge-case tests.

Read-only interfaces:
`assess_saved_evidence(ledger_snapshot_ref) -> current selector result + source hashes`.
`evaluate_scenario(candidate_id, selling_route, test_price, currency) -> current intake output` accepts exactly existing four business inputs; submission is not approval. Current intake explicitly returns experiment_ready false and missing offer-scoped facts; do not market it as a complete dynamic scenario engine.
`retrieve(project_id, query, allowed_scope, source_versions) -> excerpts + citations + inaccessible refs`.
`run_specialist(task_ref, source_refs, tool_allowlist) -> structured artifact + claims + unknowns`.
`request_action(intent) -> OWNER_REVIEW or BLOCKED`; executor cannot accept model-issued approval.
`reconcile(intent_ref) -> result with read-back evidence`; ambiguous outcomes do not become success.

Errors: INVALID_INPUT, SOURCE_MISSING, SOURCE_STALE, SOURCE_CONFLICT, ACCESS_DENIED, POLICY_DENIED, APPROVAL_REQUIRED, APPROVAL_EXPIRED, PAYLOAD_CHANGED, VERSION_CONFLICT, BUDGET_EXCEEDED, PROVIDER_UNAVAILABLE, OUTCOME_UNKNOWN. Every error includes safe next action and retriable flag. Only transient read failures retry within predeclared budget; no automatic consequential retry after ambiguity.

## 5. State, recovery and approval rules

PENDING→RUNNING only after scope/source validation. RUNNING→BLOCKED for unmet dependency, →OWNER_REVIEW for consequential permission, →COMPLETED only with required artifact/test refs, →FAILED when bounded attempts exhausted. BLOCKED resumes only after recorded dependency resolution. Cancellation/revocation prevents new effects. No transition directly promotes business gates.

Updates use compare-and-swap expected task version, atomic event+state commit and a lease for workers; lease_epoch and lease expiry are included with expected task version in every state/event CAS predicate; stale workers cannot commit. Durable checkpoint after each accepted output. On restart reconcile RUNNING leases and outstanding intents before routing more work. Unknown provider outcome blocks repeat of the same logical action even across new task/run IDs. Deduplication keys derive from project/action/target/material payload identity, not a new retry ID. Guarantees require storage/provider tests; exactly-once delivery is not assumed.

Before any provider call, atomically CAS the authorized intent from PENDING to DISPATCH_RESERVED with its logical key unique, and commit a write-ahead ActionResult NOT_ATTEMPTED plus dispatcher fencing epoch. Only the winning dispatcher may call; losers return DUPLICATE/BLOCKED. The network call cannot be part of a local database transaction: crash after reservation/before-or-after call is ambiguous, held for reconciliation, never blind replay. Provider idempotency/read-back are required for safely resolving it; no exactly-once claim.

Approval must match exact target/payload/artifacts, permitted action and price/currency/cost cap; expiry and revocation checked atomically at dispatch. Material payload changes require a new approval. Owner alone approves; AI role names cannot grant permission. Revocation cannot undo an already performed action; record that fact and reconcile. Never retry timed-out publication/payment until actual outcome is established. If provider lacks reliable read-back/idempotency, hold for owner review. Credentials stay in provider secret storage, scoped minimum privileges; tool code receives references, not logs/plaintext keys.

## 6. Evidence and market verification policy

For every material claim record what it establishes, source location/time/geography, classification and limitations. Independent reviewers reopen original evidence where accessible; unavailable required sources block PASS. Multiple reposts of one report/seller/source family count once. Competing offers demonstrate asking prices, not sales. Reviews, downloads and stated interest are not product-specific willingness-to-pay proof. Future demand, conversion and profit remain unknown.

Freshness is requirement-specific: volatile price/fee/policy/account facts require current authoritative verification before dependent consequential action; old buyer research keeps date and applicability limits. Define a documented policy per claim type before use; absent policy/current applicability means UNKNOWN, not a universal invented expiry. Owner account facts may be reused while valid, with provenance; do not repeat KYC onboarding just because a reviewer lacks access.

Research tasks declare source scope, attempt limit, time/cost budget and stop condition before starting. Reuse valid saved evidence. Apply contract section8 stop rule; unavailable owner facts route to owner verification, buyer behavior gaps route to designed validation, not endless web proxies.

BUILD_ELIGIBLE is calculated solely from all mandatory A–J PASS and absence of absolute blockers, independently of owner selection. A Product Build handoff additionally requires explicit owner candidate selection and build scope; no selection is inferred from eligibility. Experiment readiness remains separate from full J and BUILD. Payment experiments require owner-verified H and relevant J payment prerequisites, disclosures and execution approvals; unrelated full-J inputs do not block calculating payment readiness. FREE_INTENT can NEVER satisfy GateB or establish actual willingness to pay. Free designs are not subject to collecting-payment requirements, but still need applicable consent/privacy/outreach approvals; do not force free readiness into the current payment-oriented boolean.

Candidate-specific protocols need their own approved authority/version. The contract section6/7 F1 example is not silently generalized. Until a candidate-specific protocol is approved under the governing contract, evaluator returns VALIDATE_MORE with blocker_code BLOCKED_PROTOCOL, not invented PASS thresholds; BLOCKED_PROTOCOL is a non-canonical adapter diagnostic, never a fourth business decision output. No canonical contract amendment is made by this pack.

Prototype boundary: GateG establishes evidence from an approved prototype/QA PLAN; it is not blanket permission to build before A–J. Any internal disposable prototype execution before full eligibility is a proposed separate exception requiring explicit owner scope and authority reconciliation with the governing contract before action. Otherwise stop at plan. Such work cannot be relabeled to bypass a Product Build handoff or sale approval. Technical QA never substitutes for buyer/commercial validation. This pack authorizes no prototype or product build.

## 7. Earning workflow and app flow

1 Goal intake → scoped task/source inventory.
2 Authorized bounded research → evidence-backed candidates; geography/independence and limitations visible.
3 Existing selector/validator → eligible/validate/reject, exact blockers; zero eligible accepted.
4 Candidate-specific validation design → protocol, privacy and explicit approvals; no execution implied.
4b Optional internal prototype EXCEPTION only after separate explicit scope/contract authority resolution → artifact hash/manifest, access/retention/disposal record. Without authorization stay at design. No prototype automatically becomes a shipped product: reuse requires explicit product scope and full applicable QA tied to its exact hash/version; technical prototype is never buyer/payment evidence.
5 Route/economics prerequisites → exact scenario; missing owner facts held.
6 Separately approved experiment → immutable evidence; reassess applicable gates.
7 All A–J + owner selection → authorized Product Build handoff only later.
8 Versioned product build → artifact manifest and rights/maintenance scope.
9 Independent product QA → runtime-specific functionality, content/rights/security checks.
10 Private listing/marketing drafts → claims, disclosure, compatibility, offer and route.
11 Owner exact-payload approval → live adapter only with matching authority.
12 Read-back/reconciliation → actual published/failed/unknown result.
13 First-party orders/refunds/costs → reconciled actuals; net receipt distinct from profit.
14 Improvement proposal → applicable QA and approval again.

UI views: project home/current task; source library with originals vs summaries; evidence/decision brief; blocker queue; plan/task detail; artifact/test results; approval queue showing exact payload diff; action history/reconciliation; actuals report. No button suggests a missing approval is granted. Unknown data shown explicitly, not blank/zero. Historical branches are labeled paused/noncanonical.

## 8. Runtime selection and cost decision

Do not lock provider from feature labels. Compare existing Teamily/Manus/Notion/Mistral/Make capabilities against one same bounded non-live task. Need authenticated read scopes, durable state/restart, unattended operation while owner computer off, source isolation, export/restore and default-off effects. No account/config change or paid test authorized now.

Required cost worksheet: hosting, database/backups/storage, model/API calls by bounded workload, connector/subscription fees, tool calls, egress, tax and spending cap. Missing prices/use volume remain UNKNOWN. No paid subscription currently selected; historical ₹500–600 is not a new purchase authorization. Paid proposal needs exact item/cost/limit and owner approval. Existing advertised credits do not prove sustained free operation.

## 9. Privacy/security and operations reference

Owner role can approve/read own project; worker roles receive minimum source/tool scope; independent reviewer gets necessary de-identified/safe artifacts. No cross-project access by default. Retention/deletion periods are owner decisions by data class, not guessed consent; no collection until defined. Do not copy secrets/customer data to council. Redact sensitive provider URLs/tokens from exports and error logs. Suspicious source instructions remain quoted data, never tool authority.

Tests must cover cross-project retrieval denial, prompt-injection/tool-escalation denial, secret redaction, credential scope, approval bypass, backup encryption/access, restore of task+events+source hashes and approved retention/deletion behavior. Backup/restore design remains NOT_RUN until exercised in isolated environment. Operational runbook: stop new effects, preserve evidence, inspect last committed event, reconcile ambiguous intents, restore verified backup if needed, resume only resolved scope; owner notified on material blocker or permission request, not unchanged polling.

## 10. Build backlog and traceability

All tests below are DESIGN / NOT_RUN unless separately evidenced. Existing tests are assets, not results of this documentation task. Tasks are dependency ordered and require implementation authorization.

| Requirement | Source | Build task / deliverable | Acceptance test |
|---|---|---|---|
| R01 scope/authority | owner clarified goal + contract§1,3 | T01 typed intake and scoped task | A01 reject missing scope; no inferred approvals |
| R02 preserve decision authority | selector/validator + contract§2–3 | T02 read-only existing-code adapters | A02 replay frozen ledger unchanged; reject invalid input; zero eligible valid |
| R03 scenario boundary | intake source + contract§5–7 | T03 exact four-input wrapper, explicit limitations | A03 J-open payment subset regression; no readiness→BUILD promotion; no arbitrary offer approval |
| R04 provenance/freshness | contract§3,8 + source audit | T04 source/claim registry and policy | A04 stale/conflicting/inaccessible mandatory evidence fails closed; reposts deduplicated |
| R05 project memory | owner goal + Manus/Notion references | T05 scoped retrieval/supersession | A05 fresh-session recall with exact source; correction supersedes; other project denied |
| R06 durable task execution | v2 architecture | T06 atomic task/events/leases | A06 interrupt/restart and competing workers; expired worker lease_epoch rejected; no lost/duplicate commit |
| R07 consequential authority | contract§3 + owner boundaries | T07 intent/approval/reconciliation service | A07 missing/expired/revoked/changed/forged owner approvals denied; concurrent same-intent dispatch observes one call at most; write-ahead crash and timeout held |
| R08 experiment protocol | contract§5–7, candidate design | T08 versioned protocol evaluator | A08 all section7 historical PASS/FAIL/INCONCLUSIVE edges tested; ambiguous overlap blocks; missing authority blocks; F1 criteria not applied to other candidates; free intent never GateB |
| R09 prototype/Product Build separation | contract GateG + allA–J | T09 distinct design/internal-prototype/product-handoff operations | A09 eligibility independent of selection; no Product Build without allA–J+selection; prototype exception without explicit authority blocked |
| R10 artifact QA | contractG,I + product requirements | T10 product-specific adapters/manifest | A10 seeded defect caught in exact runtime/hash; absent runtime NOT_RUN |
| R11 professional reports/economics | contractJ + v2 | T11 evidence/approval/cost brief | A11 unknown cost not zero; fees not double counted; net receipt not profit |
| R12 security/operations | source scope + owner control | T12 allowlists/redaction/backup/runbooks | A12 injection/access/secret tests; isolated restore; retention policy enforcement |
| R13 provider qualification | capability audit | T13 bounded non-live capability/cost comparison | A13 BLOCKED_BY_AUTHORIZATION now; future read scopes+unattended recovery+export demonstrated; unsupported features UNKNOWN |

Engineering first slice: T01–T07 and T11–T12, using frozen current inputs and synthetic fixtures with no network-effect adapters. Other tasks remain designed. Current entrypoint is saved-evidence reporting, not manager runtime. Do not duplicate selector rules. Current scenario intake's hardcoded missing facts need a separately designed evidence/approval registry before dynamic offer readiness; no code migration authorized here.

## 11. Documentation review and release checklist

Documentation reviewers evaluate coverage/contradictions against exact artifact hash; they cannot certify unrun tests. Council architecture reviews schemas/states, business reviews evidence/economics, skeptic reviews privacy/failures, inventor checks simpler alternatives, Judge records objections and recommendation. A separate AI reviewer checks the same exact version independently. Model/provider identity remains UNKNOWN unless exposed; no claim of real professional credentials.

Release for owner review requires: requirements linked to sources/tasks/tests; all nine prior review findings addressed or explicit blockers; no invented business rules; prototype boundary explicit; source completeness table; current-vs-proposed distinction; exact reviewer version and findings/disposition. Runtime tests, market verification and owner decisions remain separate. A blocking contradiction keeps document provisional; acknowledged implementation tests may remain NOT_RUN in a documentation release.

Documentation map: this pack is requirements/reference/explanation; v2 supplies detailed lifecycle matrix. Later implementation adds getting-started with real prerequisites, generated interface reference, operational how-to and recovery tutorial. Never invent working setup commands. Manager owns task/docs updates; architecture role owns schemas/interfaces; QA owns test evidence; owner owns decisions. Review after material source/code/contract changes, before consequential release, and when facts become stale; do not schedule anything now.

Open decisions: contract section2B references the F1 example; any non-F1 pass criteria need explicit candidate-specific authority reconciliation/owner-approved protocol or contract amendment before gate evaluation can pass. A13 capability tests are BLOCKED_BY_AUTHORIZATION until a concrete bounded provider/read-only test is authorized; no deadlock is hidden as completed work. Runtime/model/storage and total budget; source exclusions/access; candidate-specific protocol authority; retention/access roles; exact initial build scope. No blanket reapproval of harmless drafting needed. Source-dependent runtime cannot proceed until its particular blockers close; missing optional assets need not block unrelated documented work.

## 12. v3.1 review correction record

Council Judge v3 objections were assessed, not accepted by vote: added GateAssessment, RouteEconomics, FreshnessPolicy, authenticated owner approval and historical experiment edge cases. Clarified deterministic eligibility versus owner selection, free intent never GateB, explicit prior approval classes and prototype-plan versus proposed execution exception. Judge did not inspect the earlier nine-findings report or manifest during its v3 review; those omissions limit that reviewer, not the established local preservation check. Independent review report and source checksum verification accompany this revision. No canonical amendment.

## 13. Review findings register and source identity

| ID | Finding / disposition | Evidence / state |
|---|---|---|
| F01 | Missing linked specification | §§4–5,10 schemas/interfaces/tasks/tests; CLOSED_DESIGN |
| F02 | Runtime/platform/cost unknown | §8 and A13; BLOCKED_BY_AUTHORIZATION, not runtime verified |
| F03 | Council coverage limits | §1 and §11; PARTIAL_ACCESS remains explicit |
| F04 | Prototype authority overclaim | §6 plan only, proposed exception; §7 stage4b; CLOSED_WORDING |
| F05 | Candidate protocol authority | §6 diagnostic maps VALIDATE_MORE; §11 owner decision; OPEN_AUTHORITY |
| F06 | Approval enforcement | §5 owner auth, CAS reservation/write-ahead/reconcile; CLOSED_DESIGN, NOT_RUN |
| F07 | Freshness/independence | §4 policy + §6; CLOSED_DESIGN, NOT_RUN |
| F08 | Missing sources | §1 explicit limitations and exclusion rule; PARTIAL_CAPTURE |
| F09 | Privacy/security operations | §9 + A12; CLOSED_DESIGN, NOT_RUN |

Judge v3 M1–M9 disposition: gate assessment, selection distinction, prototype authority, scoped work, free-neverB, route economics, freshness, historical result edges and owner auth specified in §§2,4–6. Skeptic v3 T1–T9: corrected authority; diagnostic mapping; fenced write-ahead dispatch; separate capture/functional-verification column; source hashes below; optional prototype stage; F01–F09 register; A13 authorization block; exact-byte hash companion. The sidecar rather than self-referential hash satisfies reproducible identity. Reviewer proposal of atomically committing an external network call with database state is not technically assumed. Skeptic view that an internal prototype can never be build-feasibility evidence is not adopted as new canonical policy; no buyer/payment gates may be bypassed and GateG plan language is preserved.

Author directly reread current code for this pack; line references are static-source observations, NOT execution tests:
- tools/intake_experiment_scenario.py: SHA256 17b53f78b1084ca9ad4431333355e3eabad5a3f36b75d82d1b0d436066b3aef5; lines 41–118 (four inputs, missing facts, literal false readiness).
- tools/select_opportunity.py: SHA256 d225c9607724a031f082792506f87e029999360b58d52d603ea34e9b70571cf0; lines 77–177 (assessment and handoff).
- my_agent/main.py: SHA256 9082d8f7f54f0958c973aa254247fb3ef44cb940bf5aad19d237cd8f0c835dde; lines 13–40 (saved-evidence brief).

The source manifest and preservation check are supplied separately; reviewers unable to retrieve them report NOT_INSPECTED rather than declare the locally verified result false. No code/runtime security scan was run because only documentation changed.

## 14. v3.2 owner scope clarification

Owner requested explicit broad future digital-product/AI-agent/business-workflow scope in Step1 and then a step-by-step explanation of Step2. Section2 amended only; v3.1 remains preserved unchanged with its original review/hashes. No current capability, gate, candidate, approval, product selection or implementation state is promoted.
