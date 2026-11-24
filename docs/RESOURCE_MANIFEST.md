# Resource manifest

## Repository completeness

On 25 November 2026, the local curated project contained 157 portable files. Every one matched the corresponding GitHub blob hash in `winaddu/Earning-Automation@main`. The only repository-only files before this handoff were the root `.gitignore` and minimal `README.md`.

## Included

- `.hermes.md` and `IDEA.md`.
- `my_agent/` source, static dashboard, lockfile, and package metadata.
- `tests/` — 74 passing tests.
- `tools/` opportunity and ledger tooling.
- `research/` specifications, reports, evidence, validation records, ledgers, and workbook prototypes.
- `products/invoice-followup-checker/` source, tests, CSV fixture, reports, receipts, and release ZIP.
- This migration/handoff documentation and environment template.
- A non-secret summary of the excluded local runtime database.

## Intentionally excluded from GitHub

| Resource | Reason |
|---|---|
| `my_agent/.venv/` (~227 MB) | Reproducible local dependencies; platform-specific binaries; not source |
| `my_agent/.runtime/` (~1.3 MB) | Contains local browser access key and SQLite state |
| `my_agent/.git/` | Empty nested repository metadata; no commits/remotes; not project content |
| `__pycache__/` and test caches | Generated files |
| Root `Jama/` empty directories | Git does not preserve empty folders; no portable content |
| Shared Ollama model store | External shared resource, not project-owned and too large/sensitive to migrate |
| ChatGPT/Codex credentials and cookies | Secrets; must never be exported |

The raw runtime database was summarized in `docs/LOCAL_RUNTIME_SUMMARY.md` before cleanup; full message bodies and session-linked state were deliberately not uploaded.

## Rebuild notes

- Python version: 3.12 or newer.
- Dependency lock: `my_agent/uv.lock`.
- Test command: `python3 -m unittest discover -s tests -v`.
- Local dashboard: `python3 -m my_agent.web --port 8765`.
- Hosted deployment needs new production infrastructure; see `WEB_CHATGPT_HANDOFF.md`.

## Evidence caution

Research links are historical evidence records, not guaranteed-current facts. Recheck price, availability, policies, taxes, eligibility, and buyer demand before acting.
