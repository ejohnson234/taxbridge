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
