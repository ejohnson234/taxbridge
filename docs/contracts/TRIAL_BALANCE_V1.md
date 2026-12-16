# Trial balance v1

Use UTF-8 CSV or one XLSX worksheet, in the following order. The entire category column may be omitted. Use text for identifiers, particularly leading zeroes. Example fragment from the complete balanced [sample](../../data/sample.csv)

```csv
code,description,class,debit,credit,category,source
1000,Cash,Asset,480000,0,Balance sheet,Bank 12
```

Engagement supplies company, US dollars, accrual basis and calendar 2025. Confirm that context before uploading. No period inference. Supply unique case-insensitive account codes, description, class, both unsigned amounts and source. Fields are trimmed and capped at 160 characters. Use explicit zeros, at most 12 integer digits and two decimals. No formulas, signs, thousands separators, exponent notation, totals rows or simultaneous nonzero sides. Debit sum must equal credit sum. Limit 2 MB, 2,000 records, 100 ZIP entries and 10 MB expanded. Row numbers count logical records including the header. Missing categories warn and prevent completion.

Asset, Liability and Equity use Balance sheet. Revenue and Gain allow Ordinary, Interest, Accrual or Other difference. Expense and Loss also permit Meals, Federal tax, Depreciation and Penalty. Category is a workpaper designation only.

## Proposed exchange envelope

For future integrations pair the file with metadata such as
```json
{"schema":"trial-balance.v1","source_system":"synthetic","company_id":"JR","period_end":"2025-12-31","currency":"USD","basis":"accrual","exported_at":"2026-01-15T12:00:00Z","provenance":{"reference":"GL-12"}}
```
Provenance is optional. Use code as account identifier and number. Preserve exact amounts as decimal strings. Breaking schema changes require a new version. The envelope is a design, not an accepted upload. LedgerLab API.md describes /trial-balance as range movement. A future adapter must reconcile opening balances and closing adjustments before exchange. AuditLens findings may reference source IDs separately. No live integration or shared dataset is assumed.
