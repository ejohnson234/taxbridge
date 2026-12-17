# Independent reference and verification

Use README commands against an isolated development database. The API integration test rolls back test data using nested transactions. Run the separate browser workflow only on a disposable seeded instance with both servers running, using CHROMIUM=/usr/bin/chromium .venv/bin/python tests/browser_flow.py. Set TEST_URL for another Vite port. The write test leaves a new synthetic engagement.

## Hand calculation from the CSV

Amounts below are in thousands of dollars. Cash 480 + receivables 740 − allowance 20 + inventory 990 + prepayments 40 + equipment 1,200 − accumulated depreciation 430 + deposits 10 = net assets on the asset side of 3,010. Liabilities are 320 + 90 + 520 = 930. Stock 500 and opening retained earnings 1,220 leave 360 current earnings with no dividends. Gross asset debits 3,460 plus expenses 3,850 give 7,310. Credits are 450 contra assets + 930 liabilities + 1,720 opening equity + 4,210 revenue = 7,310.

Sales 4,200 + interest 10 − (2,500 cost of sales + 740 payroll + 350 operations + 110 depreciation + 20 meals + 10 other + 10 bad debts + 30 accrual + 80 federal book provision) = **360**. The provision is already in book earnings. Do not deduct it twice.

| Source | Hypothetical recognition in USD | Type | Signed difference |
|---|---:|---|---:|
| TX 1 / 5800 | 0 against 80,000 provision | Permanent | +80,000 |
| ME 1 / 5400 | 10,000 against 20,000 client meals | Permanent | +10,000 |
| FA 3 / 5300 | 150,000 against 110,000 book charge | Temporary origination | −40,000 |

Use each source description as the supporting fact and record that recognition is an illustrative assumption. For FA 3 document the assumed 40,000 excess of future book charges over remaining deductions. All other amounts are assumed equal. The current-period bridge is 360,000 + 90,000 − 40,000 = **410,000**. Alternative arithmetic gives 4,210,000 − (3,850,000 − 80,000 − 10,000 + 40,000) = 410,000. These are hand-derived checks of the same assumptions. No independent Form 1120 computation exists.

The test suite checks parsers, errors, loss and gain signs, reversal evidence, conflicts, exact totals, immutable history, PostgreSQL persistence and exported cell contents. Workbook figures are literal backend values with no spreadsheet recalculation. The sample import without manual entries is the missing-facts fixture. The intentionally unmapped fixture imports with a warning. Other invalid CSV files should be rejected.

## Recognition control and CI diagnostics

Run `python tests/readiness.py` with the initialized seed and both servers running. It checks the direct API, Vite HTML and module, proxied responses and seed figures before browser assertions. Only temporary connection and gateway failures get a bounded retry. Financial mismatches fail immediately.

The recognition check rebuilds income from the individual ledger rows. It substitutes documented recognition amounts for mapped candidates and retains ordinary balances. It checks allocation identity, source row, category, book balance and signed delta. It returns pending when a mapping or candidate amount is missing. For JR-2025, recognized income of 4,210,000 less expenses of 3,800,000 yields 410,000. F-100 reports the signed bridge at B10, zero cross-foot at B11 and direct recognition at B14 for resolved inputs. The two methods share the same manual assumptions. Neither is an independent tax return.

The initial Actions runs on a7ddba8 reported outdated Node 20 actions and exit code 1 in the combined browser step. GitHub returned 403 for the archived logs. The failing subcommand could not be established. The v6 actions and separated checks on e52a0cc passed. Readiness, seed smoke, browser writes and server logs are now retained for seven days on failure. Check the failed step and its diagnostic artifact before attributing a cause.

Both Actions runs on 109a230 passed readiness and captured a strict locator error. The previous route still had three tables when the smoke test checked depreciation. The regression check now waits for the Adjustments heading and asserts the exact signed cell for account 5300 in the adjustments table. This explains those two runs only. It does not establish the cause on a7ddba8.

## HR-2025 independent reference

Run `CHROMIUM=/usr/bin/chromium .venv/bin/python tests/corporate_flow.py` against a disposable seeded instance. Set WORKBOOK to retain the downloaded XLSX. The original 35 tests retain their assertions. Their PostgreSQL rollback fixture moved to tests/conftest.py so both suites exercise the same services.

The 30 records in data/corporate.csv balance at $6,985,000 on each side. Assets net to $3,015,000. Less liabilities of $930,000, equity contributions of $500,000 and opening earnings of $1,220,000 leaves $365,000. This agrees with $4,215,000 revenue less $3,850,000 expenses. The $80,000 current book estimate produces $445,000 pretax earnings. The $5,000 exempt coupon is excluded from the $4,210,000 receipts test.

- **Asset.** Cost $600,000, January 24 acquisition, February 1 service. Eleven months over 60 give $110,000 book expense. Deduct the $20,000 election, $232,000 transition allowance (40% × $580,000) and $69,600 (20% × $348,000). Total $321,600. Remaining tax basis $278,400 versus $490,000 book carrying amount. The §179 income limit is $248,400 + $20,000 − $10,000 = $258,400.
- **M-1.** $365,000 + $80,000 provision + $16,000 meals and entertainment + $44,000 other addbacks = $505,000. Other addbacks comprise $4,000 fine, $10,000 reserve and $30,000 accrual. Remove $5,000 exempt interest, $211,600 additional depreciation and $40,000 prepaid coverage. Line 9 is $256,600. Line 10 is $248,400. Permanent changes net to +$95,000 and temporary changes to −$211,600.
- **Return.** $4,200,000 sales − $2,500,000 cost + $10,000 taxable interest = $1,710,000. Deductions are $100,000 officer pay, $640,000 payroll, $321,600 depreciation and $400,000 on line 26 ($350,000 operations, $10,000 meals, $40,000 insurance). Line 27 is $1,461,600. Line 28 is $248,400, variance zero. Both line 29 deductions explicitly absent. $248,400 × 21% = $52,164.
- **Election sensitivity.** Electing out leaves $20,000 + $116,000 = $136,000 depreciation, $434,000 income and $91,140 regular tax. The browser tests save both runs and revisit the earlier result.

These fixtures represent different companies. The $410,000 JR-2025 draft remains available for manual calculation regression testing. It has no computed federal tax.
