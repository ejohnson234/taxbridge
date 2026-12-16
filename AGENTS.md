# TaxBridge engineering instructions

Before modifying the application read docs/MASTER_SPECIFICATION.md (sections 1–38), docs/IMPLEMENTATION_STATUS.md and docs/TAX_RESEARCH.md. Maintain the status and methodology when scope changes. Work in the existing checkout and preserve preview ports 5173/8000 and private PostgreSQL on 5432. Never merge automatically.

Support only synthetic standalone domestic calendar 2025 C corporations, US GAAP and accrual books and tax. No real data, credentials, filing advice or production claims. Keep calculation services pure Python, Decimal throughout, PostgreSQL NUMERIC, exact string API amounts. Reject invalid precision, duplicate sources, over-allocation and incomplete classifications. Preserve original evidence, versions and append-only runs. Never silently resolve a missing fact, review or mapping. No frontend tax calculations.

Before enabling any treatment or official line mapping, inspect archived law, regulations, forms, instructions, effective dates, exceptions, elections and taxpayer facts. Document primary links, access dates, scenarios and independent examples in docs/tax_research. Keep pending rules disabled. Never conflate bridge income with tax liability, taxable income or provision.

Run the README migration, tests, lint, type check, production build and browser workflow. Test negative cases and independent reference arithmetic. Keep UI, Swagger, contracts and workbooks consistent. Report actual limitations and unexecuted checks.
