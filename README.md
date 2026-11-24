# Hermes Earning Automation

Private, evidence-first automation workspace for researching, validating, building, and packaging small digital products.

## Verified snapshot

- GitHub mirror: `winaddu/Earning-Automation` (private).
- Local curated source mirror: 157/157 files matched GitHub blob hashes before this handoff.
- Regression suite: 74 tests passed on 25 November 2026.
- Render: account connected, but no service is deployed.
- Current product experiment: `products/invoice-followup-checker/`.
- Market and product status: experimental/validation only; no proven earnings and no autonomous publishing.

## Start here for Web ChatGPT

1. Read [Web ChatGPT handoff](docs/WEB_CHATGPT_HANDOFF.md).
2. Read [connections and setup](docs/CONNECTIONS.md).
3. Read [chat-derived context](docs/CHAT_CONTEXT_INDEX.md).
4. Read [resource manifest](docs/RESOURCE_MANIFEST.md).
5. Read [tools, platforms, and connection references](docs/TOOLS_AND_PLATFORM_REFERENCES.md).
6. Use [all external evidence links](docs/ALL_EXTERNAL_LINKS.md) as historical leads that must be rechecked.

## Run locally

```bash
python3 -m unittest discover -s tests -v
python3 my_agent/main.py
python3 -m my_agent.web --port 8765
```

The `--chatgpt` mode depends on a local Codex login and is not portable to Render. For hosted use, add production authentication, HTTPS, persistent storage, explicit provider secrets, backups, and a security scan.

## Security

Never commit `.env`, `my_agent/.runtime/`, browser keys, local SQLite state, Codex/ChatGPT credentials, or shared Ollama model data. Keep publishing, spending, outreach, and payment actions behind explicit human approval.
