# Local runtime state summary

This is a non-secret summary of `my_agent/.runtime/runtime.sqlite3` captured before local cleanup. The raw database and `browser.key` are intentionally excluded from GitHub.

## Counts

| Table | Rows |
|---|---:|
| tasks | 5 |
| events | 15 |
| agent_messages | 11 |
| research_runs | 7 |
| operations | 3 |
| approval_intents | 2 |
| notes | 0 |

## Completed tasks

| Task ID | Goal | Final state |
|---|---|---|
| `e92c0602-eb75-4961-a04a-ead02ecf69b1` | Saved-evidence runtime owner brief — no live actions | COMPLETED / DONE |
| `a3e85d0a-05f0-4af5-84de-6cdc2e40edf5` | Browser verification: replay saved evidence without external actions | COMPLETED / DONE |
| `882caf8a-ea65-4775-8cc9-a787ad45db7d` | Connect saved blueprint workflow to research and task checks | COMPLETED / DONE |
| `fc9e7675-afb5-4a14-baf4-f206a45cb751` | Assess new research candidates with separate evidence records | COMPLETED / DONE |
| `7a30d675-2427-4238-974f-25d220e2b2b1` | Build offline Invoice Follow-up Checker experiment | COMPLETED / DONE |

## Approval records

- One experimental build approval was revoked.
- One exact experimental build approval was consumed.
- Both were limited to `LOCAL_INVOICE_CHECKER_EXPERIMENT` and `local_static_web_project`.
- These records do not authorize future build, outreach, payment, listing, or publishing actions.

## Last operational truth

- Invoice Follow-up Checker: local artifact created; technical acceptance passed; commercial validation not established.
- New candidate assessment: validation protocol draft reached owner-review state.
- Route economics, owner selection for a canonical product, listing, publishing, sales measurement, and improvement loop remained blocked.
- `selected_product` remained null in all saved operation records.

## Exclusion rationale

The raw database includes full local chat bodies, runtime snapshots, approval payloads, absolute paths, and session-linked state. It is not required to rebuild the application and may contain private local context. The portable project decisions are preserved in `CHAT_CONTEXT_INDEX.md`; reproducible research outputs and product receipts are already in the repository.
