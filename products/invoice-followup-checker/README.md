# Invoice Follow-up Checker

Open **index.html** in a modern desktop browser. No install, signup or internet required. The sample uses 22 November 2026 so its results stay reproducible.

1. Choose your invoice CSV, or click **Load example**.
2. Choose **Check as of**, then **Check invoices**.
3. Review balances by currency. Click **Download follow-up CSV** for your follow-up list.

Required columns (any order): `invoice_id,customer,due_date,amount_due,currency,status`.

- `amount_due` is the outstanding balance, not the invoice's original value. Use a nonnegative decimal with up to two decimal places; no currency symbols or exponent notation.
- Dates use YYYY-MM-DD. Currency uses three uppercase letters such as USD, EUR or INR. Status is unpaid, partial or paid. Paid invoices must have zero outstanding balance.
- Invoice IDs must be unique (case-insensitive). Empty customer names and invalid records stop the entire check with a row-specific error.
- Due today, future, paid and zero-balance invoices do not appear in the overdue list. Oldest overdue invoices appear first.
- Amounts are calculated using integer cents. Different currencies are never combined or converted. Amounts with more than two decimal places are rejected; currencies needing three fractional digits are outside this tool's scope.
- Limit: 2 MB UTF-8 CSV and 5,000 data rows. Quoted commas, escaped quotes, multiline quoted fields, UTF-8 BOM and CRLF are supported.

Your CSV stays in this browser tab's memory. Nothing is uploaded or sent, and invoice data is not saved to browser storage. Clear or reload to remove it. Exported formula-like text is prefixed with an apostrophe to reduce spreadsheet formula injection risk. Keep your own backups.

This is a review aid: it does not verify bank transactions, change accounting records, send reminders, take payments or promise recovery of unpaid invoices.

For a developer check, run `node --test test_core.js` with Node.js 22 or newer. The app itself needs only a browser. All sample customers/invoices are synthetic.
