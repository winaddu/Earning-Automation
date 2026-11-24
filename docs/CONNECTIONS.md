# Connections and setup

## Connected systems verified during migration

| System | Verified state | Portable item | Do not copy |
|---|---|---|---|
| GitHub | Authenticated as `winaddu`; private repo `winaddu/Earning-Automation`; 157 curated local files matched the repository | Source, tests, research, product artifacts, handoff docs | Local runtime state or credentials |
| Render | Workspace `Addu Stuidio` (`tea-dbf6ema9lscs738vmd40`) is accessible; service list is empty | Workspace identifier and future deployment plan | No deployment or environment secrets exist to export |
| ChatGPT project | `Earning-Projet` (`g-p-6af485db49e881918c0cab1998c74d91`) contains the relevant Web ChatGPT conversations | Decisions and summaries in `CHAT_CONTEXT_INDEX.md` | Raw account/session credentials |
| Codex local project | `Hermes-Earning-Project` (`989f5b46-8675-486e-8dc3-53423b50c72a`) | Current files and extracted decisions | Codex credential store, local chat runtime |
| Local model bridge | Optional local Codex CLI/ChatGPT login and optional API providers | Environment-variable names and code paths | Tokens, cookies, credential stores |
| Gumroad | Owner previously reported account/KYC/payout ready; not independently reverified in this migration | Operational note only | Login, payout, tax, or identity data |
| Notion | Mentioned historically; current project documentation says no Notion connector is required and no new authorization was completed | None required for this build | Any unrelated workspace data |
| Shared Ollama store | External to this repository and protected from project cleanup | Reconfigure separately if local Ollama is desired | Models, blobs, runtime home, or shared-store files |

## Provider variables

Use `.env.example` only as a template:

- `HERMES_LLM_ENABLED`
- `HERMES_LLM_PROVIDER` — supported code paths: `openai`, `mistral`, `groq`, and the local `codex` bridge where available.
- `HERMES_LLM_MODEL`
- `HERMES_LLM_API_KEY`

A ChatGPT subscription is not an API key and does not automatically provide API billing.

## Render gap

There is currently no Render web service, database, key-value store, cron job, workflow, or deployment connected to this project. A hosted build still needs:

- a production start command,
- real authentication,
- managed persistent storage,
- environment secrets,
- HTTPS/session hardening,
- background-job design,
- health checks,
- backups,
- logging/monitoring,
- security scanning.

Do not expose the current loopback dashboard directly to the internet.
