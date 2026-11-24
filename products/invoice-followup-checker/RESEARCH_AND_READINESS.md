# Invoice Follow-up Checker — experiment and release record

**Result: local technical build ready, version 1.0.0.** A small offline browser product has been built, packaged and practically checked. This is not a claim that the full earning automation or all commercial gates are complete.

## Why this small product

Recent direct retrieval of public sources documented a relevant invoice-follow-up problem and existing competing workflows:

- [UK government late-payments research](https://www.gov.uk/government/publications/late-payments-research-impact-on-the-uk-economy): commissioned research about late-payment impacts. Its publication date is historical; a fresh retrieval does not make its underlying survey new.
- [Chaser CSV integration documentation](https://help.chaserhq.com/chase-import-csv-uploader): an existing vendor accepts invoice data through CSV. This supports the relevance of the input format, not purchases of this new product.
- [Chaser pricing](https://www.chaserhq.com/chaser-pricing): a commercial alternative exists. Its listed price is not this tool's willingness-to-pay evidence.
- [Gumroad pricing](https://gumroad.com/pricing): a potential distribution route with fees, not an activated seller account or completed sale.

All four pages were captured by the bounded research collector. Snapshot references and hashes are in the project research record linked from WORKFLOW_RUN.json. No paid market research, customer outreach, participant data collection or transactions occurred.

The selected experiment narrows the broad billing-portal idea to a genuinely small local tool: review an invoice CSV and export the overdue list. It does not collect payments or send messages. Owner explicitly authorized choosing and building any simplest research-informed product as a practical experiment on 22 November 2026. That scoped authority is stored separately from market eligibility; original canonical sources/ledger remain unchanged.

## Applicable workflow trace

| Stage | Actual outcome |
|---|---|
| Goal and scope | Explicit small local experimental build; BUILD_SPEC.md |
| Knowledge | Blueprint identity and complete canonical decision contract loaded into the operation |
| Research | Four direct sources freshly captured; limitations retained |
| Candidate and gates | New research assessed separately; market outcome remains VALIDATE_MORE |
| Validation design | Candidate-specific protocol saved; real buyer experiment NOT_RUN |
| Route/economics | Seller account, price, fees and owner costs remain incomplete; no profit claim |
| Owner authority | Explicit user instruction allowed this local experimental build; not a launch approval |
| Build | Exact source payload → approval intent/hash → dispatcher → ZIP and read-back receipt |
| Build recovery | Standalone generation call failed; root coding assistant authored the scoped source. Failed intent revoked; exact repaired source re-entered through the real dispatcher. No model-generation success was fabricated. |
| Technical checks | 10 source tests plus 7 separate acceptance tests ran in a no-network/no-home-files sandbox |
| Practical browser experiment | Synthetic 8-invoice file; 4 overdue rows; USD 299.95 and INR 1325.50; actual CSV download read back |
| Negative browser checks | Invalid date blocked; stale download disabled; markup displayed as text; file input and clear/reset checked |
| Packaging | ZIP content/hash read back and matches tested source |
| Private listing draft | LISTING_DRAFT.md; no published listing, price or sales claims |
| Publishing/payment/delivery | NOT_RUN; no public deployment, seller account action or real orders |
| Improvement | Error paths and generation failure recorded; no loop silently promoted incomplete evidence |

## Verification limits

- The dataset is synthetic. This is a technical usability/functionality experiment, not observed customer demand or revenue.
- The static localhost product worked in the actual browser. Automation could not open a file:// URL because browser policy blocks that protocol; direct-file offline execution was not independently browser-verified. The package contains only local assets and no network requests.
- Generated code is not run on the host directly; source/package tests ran inside bubblewrap isolation. Separate acceptance tests were authored outside the product implementation. These checks do not constitute professional certification.
- HawkScan DAST could not run: executable/runtime and API setup are unavailable. Host/Origin/auth boundaries, static-preview headers, file restrictions, CSV formula protection and HTML text rendering have targeted checks; no scanner pass is claimed.
- No customer data, passwords or connected-account credentials are included in the product ZIP.

## How to use the finished build

Open the product preview at **http://127.0.0.1:8781/**. Click **Load example**, then **Check invoices**, then **Download follow-up CSV**. For personal invoice data, use **Choose invoice CSV**. The ZIP is **Invoice-Followup-Checker-v1.0.zip**. The local preview needs this computer/server on; the files are packaged for local use without that server.
