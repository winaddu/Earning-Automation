# Run the Hermes decision workflow

From the project root, run:

```bash
python3 my_agent/main.py
```

The command reads the saved candidate ledger and shows each candidate's
eligibility, blocking gates, evidence references, and next validation gates.
A successful exit means the assessment ran. Build eligibility is shown
separately in the brief. An unreadable or invalid ledger exits with code 2.

If the workflow pauses at H and J, confirm one candidate ID, selling route,
and test price with currency for evaluation. The brief points to the saved
owner checkpoint. The current workflow stops at the decision brief.

## Non-live persistent runtime

The stdlib-only manager is implemented in `runtime.py`. It reuses the existing
selector without changing the ledger. No LLM, arbitrary command execution,
network connector, approval-granting API or external action adapter is present.
This is the first deterministic engineering slice, not the finished online AI.

From the project root:

```bash
python3 -m my_agent.runtime start "Replay saved evidence only"
python3 -m my_agent.runtime resume TASK_ID
python3 -m my_agent.runtime status TASK_ID
python3 -m my_agent.runtime search TASK_ID "BUILD_ELIGIBLE"
python3 -m my_agent.runtime request-action TASK_ID publish
```

Replace TASK_ID with the ID returned by start. Use `step` instead of `resume`
to advance exactly one stage and exercise restart. `resume` is safe to repeat
on completed tasks. `request-action` always returns DENIED; it does not grant
or record owner approval. The task goal is a label, never executable input.

State defaults to `~/.local/state/hermes-earning/runtime.sqlite3`; use
`--state /absolute/path/runtime.sqlite3` before the command for isolated state.
New database files use owner-only permissions. Snapshots contain only four
explicit project sources. No secrets or unrelated project folders are indexed.
The local user controls this database; this is not authenticated cloud storage.

A changed, missing or invalid source blocks continued assessment and preserves
the original snapshot. Start a new task after reviewing the change. Reports
only replay saved evidence classifications, not fresh market verification.
Completed manager work never means a candidate is BUILD_ELIGIBLE.

Verification: `python3 -m unittest discover -s tests -v`. Recovery/concurrency,
fail-closed evidence, source provenance and denied actions have regression tests.
Online hosting, LLM/tool adapters, real owner authentication, backups and
cross-project isolation are not implemented by this slice. HawkScan could not
run because the executable is unavailable; no DAST security certification.

## Private browser dashboard and existing ChatGPT login

```bash
python3 -m my_agent.web --port 8765 --chatgpt
```

Open `http://127.0.0.1:8765`. The owner-only access key is stored in
`my_agent/.runtime/browser.key`; it is not printed, uploaded or committed.
The dashboard provides task creation/resume, source search, unverified project
notes and source-backed model answers. Browser login, task execution and source
search were checked in the real Chrome UI. Do not expose this loopback server
through a public tunnel; it has no production TLS/hosting configuration.

`--chatgpt` uses the locally installed Codex CLI's existing ChatGPT login. It
consumes that account's usage allowance; it is not an OpenAI API key or an
unlimited/free API. User config, external apps/plugins, shell execution,
browser/computer use and web search are disabled on this bounded bridge;
read-only sandbox and ephemeral temporary directory are used. Only provided
source excerpts go into the prompt; no owner login tokens are copied.
An actual smoke response and a browser source-backed response were verified.
One model call at a time; a failed/timeout call is not automatically retried.
Outputs remain unverified model explanations, never gate decisions/approvals.
Do not export the local Codex credential store to cloud hosting.

Without `--chatgpt`, optional explicit API configuration uses
HERMES_LLM_ENABLED=1, HERMES_LLM_PROVIDER (openai/mistral/groq),
HERMES_LLM_MODEL and HERMES_LLM_API_KEY through server-side environment/secrets.
A ChatGPT web subscription does not automatically enable API billing. No API
key was configured or separate API call billed in this verification.

Current tests: 41 passing. Real browser verification is recorded separately.
Cloud deployment, production authentication/TLS, durable hosted storage,
provider access on that host, connector adapters, autonomous actions and DAST
remain incomplete. The current local Codex bridge requires this computer on.

## Current public market evidence capture

`python3 -m my_agent.research research/validation/planning/market_research_trial_brief_2026-11-22.json`

The new collector reads up to ten discovered public HTTPS source URLs and saves
separate source text, retrieval date, hashes and a report under
`research/validation/market_runs/`. It does not change the canonical ledger.
Private addresses, credentialed URLs, redirects and oversized/nontext responses
are refused. Failed captures remain visible; there is no automatic retry.
Optional excerpts must match captured text exactly; a match proves quotation
provenance only, not interpretation, demand, sales or profitability. Publication
dates remain unknown unless separately checked. Source contents are untrusted.

The collector is now connected to optional source discovery through the local
Codex web-search bridge. The dashboard can search from an idea and capture the
returned pages. Independent claim review and full gate qualification remain
unimplemented. Search leads never count as verified evidence.
The report always stays VALIDATE_MORE and never grants build/launch authority.
A real two-source capture succeeded on 22 November 2026 (India time), separately
from the 43 passing regression tests. HawkScan executable is unavailable; no
security-scan pass is claimed.

Research capture is now available in the authenticated dashboard. Saved research reports survive reload through SQLite history. Browser capture verified on port 8766, with 44 passing tests; the old task evaluator remains a separate saved-evidence flow. Automatic discovery is connected; independent claim verification is still incomplete.

Automatic discovery: with the owner-configured local ChatGPT/Codex bridge, the dashboard search button makes one bounded web-search call (existing account usage), validates returned URLs and captures up to eight sources. Shell/apps/browser/computer tools remain disabled. The source-only answer path keeps web search disabled. Failures and search limitations are preserved. Browser test found 8 sources, captured 5, and recorded 3 inaccessible; 47 regression tests pass. No demand or profitability claim was approved.

## Conversational research assistant
The main dashboard now opens with a persistent chat. "Baat karo / result samjhao" reads recent messages and the latest research; "Is par research karo" explicitly runs source discovery/capture followed by a source-backed model explanation. The owner does not need to operate the advanced panels. Actual browser discussion returned a source-backed answer; 48 tests pass. This is a research assistant, not yet a universal builder or sales executor. Full research-to-chat synthesis still needs its own browser acceptance run.

Owner chat policy (22 November): one Send button, full saved conversation. Every submitted normal-chat question runs new public source discovery and capture; prior results are historical context, not fresh evidence. Repeated-question HTTP regression verifies two independent discovery/capture calls. 51 tests pass. A fresh retrieval date does not establish a newly published source or verified demand.

## Blueprint-bound operational procedures (22 November)
Every agent task now loads fixed local project references: the v3.3 plan with its manifest identity, the canonical decision contract and market research specification. Plan context is classified separately from action authority. Intake creates a durable runtime task and operational stage record; research is linked to the existing evaluator without writing new market claims into canonical gates. Unknown economics inputs block calculation rather than becoming zero. Owner approvals bind exact payload, candidate, target and expiry. Revocation, changed source identities and payload mismatches block execution.

The actual local executor is limited to versioned text/Markdown/CSV/JSON download bundles. It validates formats, builds a ZIP, hashes and reads back contents, and stores an idempotent completion receipt. This is technical packaging verification, not independent product QA, rights clearance, sales or launch readiness. It requires an eligible owner-selected candidate and matching approval; no real candidate has passed those gates. Owner-only artifact downloads verify the recorded archive hash. General software building, full product QA and live posting/payment/delivery adapters remain unimplemented.

Research runs at most two rounds with source deduplication, exact-quote checking and explicit stop reasons. One live run completed 16-source discovery and 9 readable captures, then final explanation failed at the provider. Fallback reports now preserve available findings and missing evidence without inventing an answer. 63 regression tests pass; HawkScan remains unavailable. The local project does not require a Notion connector; the owner's Notion reference was an example, not a selected architecture. No new Notion authorization completed.

### Local Python software builder
The owner-approved dispatcher now also accepts `local_python_project`: either exact Python source files, or a `python_project_spec` scoped specification. One bounded source-only model call produces files/tests/README; files are validated and archived; package tests execute inside bubblewrap with no network, no home mounts, a readonly project, timeout and resource limits. No unisolated fallback. Completion is saved once and repeat dispatch returns the same receipt. Changed source snapshots, expired/revoked/wrong-payload approvals block dispatch.

A real source-generation component check produced app.py, test_app.py and README.md and passed seven isolated tests. The disposable fixture was not retained and was not a commercial product selection. Project regression suite: 68 tests passing. This supports small standard-library Python projects, not arbitrary hosted/web/mobile applications or dependency installs. Generated tests are not independent product acceptance, security certification, rights review or market evidence; launch remains blocked. HawkScan is unavailable.

### New research candidate intake
Research options now become separate candidate records with stable identities, captured source references, an unverified shared evidence pool, and their own A–J records loaded from the canonical contract. The existing evaluator assesses this new ledger without changing the old ledger. Shared quotes never silently pass candidate-specific gates. Validation selection creates an unapproved candidate-specific plan, not build selection or outreach authority. Build approval can resolve a new candidate only through its own evaluated ledger and binds that ledger version. Actual saved research created three new candidates, all VALIDATE_MORE; build requests were blocked. 70 tests pass; browser candidate cards verified.

Candidate validation selection now produces a persisted structured protocol with buyer, offer, neutral questions, explicitly proposed experiment criteria, missing evidence and owner facts. The complete canonical decision contract is attached (regression guarded against partial-contract retrieval). Draft schema output is parsed without silently truncating JSON. Protocol drafts cannot grant build, outreach or payment authority. Actual detailed protocol generation completed; market experiment remains NOT_RUN. 71 regression tests pass; HawkScan unavailable.

## Completed small product experiment
`products/invoice-followup-checker` contains the working browser product, downloadable v1.0 ZIP, practical fixture, separate acceptance tests, research/readiness notes, workflow receipts and final verification. Owner explicitly authorized choosing one simplest local experimental product; canonical market gates were not bypassed or edited. The real workflow dispatched an exact-source static web bundle after a bounded generation call failed and the root coding assistant authored the scoped source. Product package tests: 10; separate acceptance checks: 7; project tests: 74. Actual browser CSV input, four-overdue result, export download, invalid data, stale-result prevention and clear/reset passed. Local preview on port 8781; owner dashboard on 8766 has the download card. Full live earning automation and independent market validation remain incomplete.
