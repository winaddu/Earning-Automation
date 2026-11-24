# Web ChatGPT build handoff

## Objective

Continue this repository as a secure earning-automation platform. Preserve the evidence-first gates while making the system portable from the current local-only prototype to a hosted application that can later run on Render.

## Current working capabilities

- Candidate ledger validation and deterministic opportunity routing.
- Persistent local task/runtime records with fail-closed source snapshots.
- Public-source discovery/capture with provenance and unverified-result labels.
- Conversational research dashboard with owner-only local access.
- Candidate-specific validation protocol drafts.
- Exact-payload approval records with expiry, revocation, and idempotent dispatch.
- Sandboxed packaging for text/Markdown/CSV/JSON bundles, static web products, and small standard-library Python projects.
- Completed experimental static product: Invoice Follow-up Checker.
- 74 passing project tests.

## Important truth labels

- No candidate is a proven market winner.
- Full live earning automation is not complete.
- Research evidence, listing prices, and model outputs are not sales proof.
- The Invoice Follow-up Checker is a tested experiment, not verified revenue.
- No Render deployment exists.
- Current `--chatgpt` integration uses a local Codex login; it cannot be copied to cloud hosting.
- Publishing, payments, outreach, and live account changes require explicit owner approval.

## Recommended hosted build order

1. Preserve the existing 74 tests and gate semantics.
2. Add a production web entry point without exposing the local browser key design.
3. Add real user authentication, secure sessions, HTTPS-only cookies, CSRF protection, rate limiting, and audit logs.
4. Replace local SQLite-only assumptions with a managed database and backups.
5. Add server-side provider configuration through secrets; never reuse or upload local ChatGPT/Codex credentials.
6. Add a background job queue with idempotency and observable retry/failure states.
7. Add a read-only research connector first.
8. Add product-builder jobs only after approval binding and sandbox isolation are preserved.
9. Add listing/publishing connectors last, disabled by default and guarded by exact target/payload approval.
10. Deploy to a Render preview environment, run tests and DAST, then promote only after owner review.

## Entry points

- `my_agent/web.py`: local dashboard and HTTP boundary.
- `my_agent/runtime.py`: persistent task state.
- `my_agent/operations.py`: operational stages and candidate workflow.
- `my_agent/approvals.py`: approval and dispatch guardrails.
- `my_agent/research.py`: public evidence capture.
- `my_agent/codex_model.py`: bounded model bridge and structured outputs.
- `my_agent/artifacts.py`: package validation and sandbox execution.
- `tools/select_opportunity.py`: canonical routing logic.
- `research/ledger/v1/candidate_claim_ledger.v1.json`: candidate/gate data.
- `research/validation/validate_to_build_decision_contract_v1.md`: build eligibility contract.

## First prompt for Web ChatGPT

> Open the private GitHub repository `winaddu/Earning-Automation`. Read `README.md`, `docs/WEB_CHATGPT_HANDOFF.md`, `docs/CONNECTIONS.md`, `.hermes.md`, `my_agent/README.md`, and the canonical decision contract. First run the existing 74-test suite without changing behavior. Then propose a phased Render-ready architecture that preserves all fail-closed evidence and human-approval guarantees. Do not claim market validation or enable publishing/payment actions. Do not use or request local Codex/ChatGPT credentials. Start with production authentication, hosted persistence, and a preview deployment plan.

## Acceptance criteria for the next implementation

- Existing tests remain green.
- New hosted authentication and persistence tests exist.
- Secrets are only server-side environment values.
- No local browser key or credential store is uploaded.
- Approval records bind action, candidate, target, payload hash, expiry, and current source identity.
- Research/model failures remain visible and cannot silently grant BUILD.
- Preview deployment is separate from production.
- Security scan results and unresolved findings are documented.
