# Personal Agentic AI and Earning Automation — Build Documentation Pack v3

Date: 21 November 2026. NON-CANONICAL DESIGN / OWNER REVIEW ONLY.
Status: documentation draft; no implementation, account change, approval, product selection or execution permission. This pack supplements and corrects the reviewed v2 blueprint; canonical decision contract and current code take precedence. No perfection, revenue, model diversity or runtime certification is claimed.

## 1. Source baseline and completeness

Authoritative project references: `research/validation/validate_to_build_decision_contract_v1.md`, `tools/select_opportunity.py`, `tools/intake_experiment_scenario.py`, `my_agent/main.py`, ledger and validator/tests. Read actual source, not source filenames alone.

Captured planning references in `/tmp/council-transfer-2026-11-21/`: reviewed v2 blueprint, capability audit, Manus project review, guide and skill snapshots, Notion snapshots, Mistral sources, Make exports and Hermes manifest. Temporary staging is not durable backup; cloud library copies exist for reviewed materials, but not every attachment is independently accessible to every reviewer. Keep originals at their source and verify durable export before deleting staging. Do not import unrelated private tabs or credentials.

| Asset | Captured/verified | Remaining limitation |
|---|---|---|
| Hermes source snapshot | 73 original file hashes match on this review | This establishes preservation, not execution quality |
| Manus intended Agentic AI Assistant | Instructions, research spec, .hermes and IDEA rendered text read; integration guide captured | README blank preview; executable skill packages and actual connectors not tested |
| Manus skills | Relevant descriptions and existing knowledge skill text inspected | Package integrity/dependencies/operation not established |
| Notion | 22 pages and existing agent instructions/settings captured | Linked databases/attachments incomplete; skip-approvals ON blocks executor adoption |
| Mistral | Library originals, skill, code snapshots | Supporting code incomplete; one nominal PDF is text; no runtime proof |
| Make | Four scenario exports | Missing Sheets connections; media-specific patterns, no generic earning runtime proof |
| Teamily | Council, library and bounded reading checks | Some detailed-source access refused; not universal recall or model diversity proof |
| AppFlowy | Relevant workspace UI inspected | Brain map and source retrieval not established |

README may remain excluded from initial implementation only if no requirement depends on it; record owner-visible exclusion and equivalent authoritative source. Never silently mark missing assets read. Historical IDEA local-first guidance is source history; current objective is online use, not a final hosting decision. Financial-market links are not digital-product demand evidence.

## 2. Product requirements / PRD

User: one owner directing a personal assistant across separate projects. First business workflow: digital products, workflows and automations; templates, printables/books, workbooks and simple software are examples, not automatic winners. F1 job-seeker branch remains paused.

Owner experience: submit goal → see scope and retrieved sources → see plan and blockers → inspect evidence/drafts → approve exact consequential actions → see actual result and next safe action. A private webpage is optional presentation, not the execution engine. Routine reversible work may proceed within task authorization; spending, publishing, customer commitments and sensitive access need explicit scope.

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

Updates use compare-and-swap expected task version, atomic event+state commit and a lease for workers; stale workers cannot commit. Durable checkpoint after each accepted output. On restart reconcile RUNNING leases and outstanding intents before routing more work. Unknown provider outcome blocks repeat of the same logical action even across new task/run IDs. Deduplication keys derive from project/action/target/material payload identity, not a new retry ID. Guarantees require storage/provider tests; exactly-once delivery is not assumed.

Approval must match exact target/payload/artifacts, permitted action and price/currency/cost cap; expiry and revocation checked atomically at dispatch. Material payload changes require a new approval. Owner alone approves; AI role names cannot grant permission. Revocation cannot undo an already performed action; record that fact and reconcile. Never retry timed-out publication/payment until actual outcome is established. If provider lacks reliable read-back/idempotency, hold for owner review. Credentials stay in provider secret storage, scoped minimum privileges; tool code receives references, not logs/plaintext keys.

## 6. Evidence and market verification policy

For every material claim record what it establishes, source location/time/geography, classification and limitations. Independent reviewers reopen original evidence where accessible; unavailable required sources block PASS. Multiple reposts of one report/seller/source family count once. Competing offers demonstrate asking prices, not sales. Reviews, downloads and stated interest are not product-specific willingness-to-pay proof. Future demand, conversion and profit remain unknown.

Freshness is requirement-specific: volatile price/fee/policy/account facts require current authoritative verification before dependent consequential action; old buyer research keeps date and applicability limits. Define a documented policy per claim type before use; absent policy/current applicability means UNKNOWN, not a universal invented expiry. Owner account facts may be reused while valid, with provenance; do not repeat KYC onboarding just because a reviewer lacks access.

Research tasks declare source scope, attempt limit, time/cost budget and stop condition before starting. Reuse valid saved evidence. Apply contract section8 stop rule; unavailable owner facts route to owner verification, buyer behavior gaps route to designed validation, not endless web proxies.

Full BUILD requires all mandatory A–J PASS, no absolute blocker and explicit owner selection. Experiment readiness remains separate from full J and BUILD. Payment experiments require owner-verified H and relevant J payment prerequisites, disclosures and execution approvals; unrelated full-J inputs do not block calculating payment readiness. Free designs are not subject to collecting-payment requirements, but still need applicable consent/privacy/outreach approvals; do not force free readiness into the current payment-oriented boolean.

Candidate-specific protocols need their own approved authority/version. The contract section6/7 F1 example is not silently generalized. Until a candidate-specific protocol is approved under the governing contract, evaluator returns BLOCKED_PROTOCOL, not invented PASS thresholds. No canonical contract amendment is made by this pack.

Prototype boundary: approved, disposable internal validation/QA prototypes may be designed/built under a separate narrow authorization before full A–J, as GateG contemplates. They are not Product Build handoffs or sale permission. Technical QA never substitutes for buyer/commercial validation. This pack authorizes no prototype or product build.

## 7. Earning workflow and app flow

1 Goal intake → scoped task/source inventory.
2 Authorized bounded research → evidence-backed candidates; geography/independence and limitations visible.
3 Existing selector/validator → eligible/validate/reject, exact blockers; zero eligible accepted.
4 Candidate-specific validation design → protocol, privacy and explicit approvals; no execution implied.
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
| R06 durable task execution | v2 architecture | T06 atomic task/events/leases | A06 interrupt/restart and competing workers; no lost/duplicate commit |
| R07 consequential authority | contract§3 + owner boundaries | T07 intent/approval/reconciliation service | A07 missing/expired/revoked/changed approvals denied; duplicate and timeout held |
| R08 experiment protocol | contract§5–7, candidate design | T08 versioned protocol evaluator | A08 missing authority blocks; F1 criteria not applied to other candidates; free intent not WTP |
| R09 prototype/Product Build separation | contract GateG + allA–J | T09 distinct design/internal-prototype/product-handoff operations | A09 no Product Build without allA–J+selection; prototype cannot bypass buyer gates |
| R10 artifact QA | contractG,I + product requirements | T10 product-specific adapters/manifest | A10 seeded defect caught in exact runtime/hash; absent runtime NOT_RUN |
| R11 professional reports/economics | contractJ + v2 | T11 evidence/approval/cost brief | A11 unknown cost not zero; fees not double counted; net receipt not profit |
| R12 security/operations | source scope + owner control | T12 allowlists/redaction/backup/runbooks | A12 injection/access/secret tests; isolated restore; retention policy enforcement |
| R13 provider qualification | capability audit | T13 bounded non-live capability/cost comparison | A13 read scopes+unattended recovery+export demonstrated; unsupported features UNKNOWN |

Engineering first slice: T01–T07 and T11–T12, using frozen current inputs and synthetic fixtures with no network-effect adapters. Other tasks remain designed. Current entrypoint is saved-evidence reporting, not manager runtime. Do not duplicate selector rules. Current scenario intake's hardcoded missing facts need a separately designed evidence/approval registry before dynamic offer readiness; no code migration authorized here.

## 11. Documentation review and release checklist

Documentation reviewers evaluate coverage/contradictions against exact artifact hash; they cannot certify unrun tests. Council architecture reviews schemas/states, business reviews evidence/economics, skeptic reviews privacy/failures, inventor checks simpler alternatives, Judge records objections and recommendation. A separate AI reviewer checks the same exact version independently. Model/provider identity remains UNKNOWN unless exposed; no claim of real professional credentials.

Release for owner review requires: requirements linked to sources/tasks/tests; all nine prior review findings addressed or explicit blockers; no invented business rules; prototype boundary explicit; source completeness table; current-vs-proposed distinction; exact reviewer version and findings/disposition. Runtime tests, market verification and owner decisions remain separate. A blocking contradiction keeps document provisional; acknowledged implementation tests may remain NOT_RUN in a documentation release.

Documentation map: this pack is requirements/reference/explanation; v2 supplies detailed lifecycle matrix. Later implementation adds getting-started with real prerequisites, generated interface reference, operational how-to and recovery tutorial. Never invent working setup commands. Manager owns task/docs updates; architecture role owns schemas/interfaces; QA owns test evidence; owner owns decisions. Review after material source/code/contract changes, before consequential release, and when facts become stale; do not schedule anything now.

Open decisions: runtime/model/storage and total budget; source exclusions/access; candidate-specific protocol authority; retention/access roles; exact initial build scope. No blanket reapproval of harmless drafting needed. Source-dependent runtime cannot proceed until its particular blockers close; missing optional assets need not block unrelated documented work.
