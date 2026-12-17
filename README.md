# TaxBridge

TaxBridge prepares review workpapers for a narrow calendar 2025 domestic C corporation scenario. Select **HR-2025 · Harbor Ridge Supply Inc.** for the automated demonstration. Use synthetic data only. The regular federal tax calculation excludes credits, CAMT, BEAT and payments. There is no filing, authentication or reviewer sign-off.

![Federal tax review for Harbor Ridge](docs/corporate.png)

## Accounting methodology

The 30-row adjusted trial balance totals $6,985,000 on each side. Revenue less book expenses yields $365,000. Permanent differences add $95,000. Temporary differences subtract $211,600 including the excess of $321,600 tax depreciation over $110,000 book depreciation. Schedule M-1 line 10 equals $248,400. Separately, $1,710,000 of Form 1120 income less $1,461,600 of deductions yields the same line 28 amount. With confirmed zero line 29 deductions, line 30 times 21% gives **$52,164** regular tax.

```mermaid
flowchart TD
    UI[React via Vite] --> API[FastAPI]
    API --> DB[(PostgreSQL revisions)]
    API --> Gate[Validated ledger, eligibility and facts]
    Gate --> Rules[Versioned rules and asset elections]
    Rules --> Bridge[Book earnings plus signed differences]
    Rules --> Return[Recognized income less deductions]
    Bridge --> Match{M-1 line 10 equals 1120 line 28?}
    Return --> Match
    Match -->|Yes| Tax[Line 29 checks and regular tax]
    Match -->|No| Stop[Reconciliation exception]
    Tax --> DB
    DB --> Excel[Saved run to Excel]
```

Both paths share facts and recognition decisions. Agreement checks classification and arithmetic and cannot establish that the facts are true. See the [independent calculation](docs/TESTING.md), [authority register](docs/TAX_RESEARCH.md) and [limits](docs/LIMITATIONS.md). The engine requires explicit confirmations and restricts asset dates, classes, methods and elections. Unsupported situations require further review.

## Start locally

Use Linux x86-64, Bash, Node 24 and Python 3.12 as a non-root user. From the repository root run

```bash
npm ci --cache /tmp/taxbridge-npm
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
bash db.sh
.venv/bin/alembic upgrade head
.venv/bin/python api.py
.venv/bin/python -m uvicorn api:app --host 0.0.0.0 --port 8000
```

In another terminal run `npm run dev`. Open port 5173. For Codex first export CODEX_PREVIEW_HOST with the exact assigned 5173 HTTP preview hostname, excluding scheme and path. Swagger is on port 8000 at /docs. Check both servers with `curl -fsS http://127.0.0.1:5173/api/health`. Ctrl+C stops each server. Use `bash db.sh stop` for the private PostgreSQL 17 cluster. For restarts repeat from `bash db.sh` onward. Seeding skips existing JR-2025 and HR-2025 records.

The browser sends same-origin /api requests. Set VITE_API_BASE_URL to an alternate API root including /api only for a separate origin. Export CORS_ORIGINS as comma-separated exact origins on FastAPI. API_PROXY_TARGET changes Vite's internal forwarding target. DATABASE_URL accepts a PostgreSQL URL for a dedicated development database in place of db.sh. Export variables in the shell. See [.env.example](.env.example). Do not supply real data or expose unauthenticated writes on untrusted networks.

### Docker Compose

Use a separate checkout or stop the native servers first. Set POSTGRES_PASSWORD to a random URL-safe value in an ignored .env file and keep it for the life of the volume. Run `docker compose up --build`. On managed Linux machines needing the host CA bundle use `docker compose -f compose.yaml -f compose.ca.yaml up --build`. The database has no published port. Web and API ports publish on loopback. Use `docker compose down` to stop. Rebuild after code changes.

## Reproduce the corporate calculation

1. Create a new engagement under Overview. Download and import Corporate CSV under Trial balance. Review all 30 mappings.
2. Under Taxpayer eligibility load the synthetic facts and elections for the matching sample and assess filing. Review evidence and confirmations under Automatic rules.
3. Inspect the $600,000 computer, $20,000 section 179 election and 40% transition allowance under Fixed assets. Compute the 2025 return.
4. Trace Schedule M-1 to source rows and authorities. Compare Form 1120, Federal tax, Timing rollforward and Permanent differences. Download the 21-sheet workbook from History & export.
5. Elect out of bonus and recompute. Regular tax rises to $91,140. Compare the prior saved run.

## Manual regression example

![Juniper Ridge overview](docs/overview.png)

Juniper Ridge has $360,000 book earnings, +$90,000 permanent and −$40,000 temporary differences for a $410,000 manual draft.


1. Select JR-2025, inspect the assumptions and download the CSV or Excel sample under Trial balance.
2. Create a separate engagement under Overview with a unique reference. Import the sample. For a mapping exercise use data/invalid/unmapped.csv and assign 1000 to Balance sheet with a rationale. Verify the full ledger totals.
3. Under Adjustments supply the three documented entries in [Testing](docs/TESTING.md). The import alone leaves them unresolved. Expand each source under M-1 preparation.
4. Inspect an earlier import in History & export. Compare the missing-information status with the completed arithmetic. Download the ten-sheet Excel draft for either run.
5. Try an unbalanced fixture and confirm the prior version remains available.

## Engineering

React, TypeScript, Tailwind, Router and TanStack Query use a versioned FastAPI service. SQLAlchemy Core and Alembic manage PostgreSQL. Decimal services calculate exact cents. Immutable snapshots retain the inputs behind each OpenPyXL export. See the [architecture](docs/ARCHITECTURE.md), [data dictionary](docs/DATA_DICTIONARY.md), [exchange contract](docs/contracts/TRIAL_BALANCE_V1.md), [security](docs/SECURITY.md), [scope and gaps](docs/IMPLEMENTATION_STATUS.md) and [roadmap](docs/ROADMAP.md).

```bash
.venv/bin/alembic check
.venv/bin/ruff check api.py backend migrations tests data smoke.py
.venv/bin/python -m pytest -q
npm run lint && npm run typecheck && npm run build
.venv/bin/python -m pip install playwright==1.66.0
CHROMIUM=/usr/bin/chromium .venv/bin/python smoke.py
# Disposable seeded database only
CHROMIUM=/usr/bin/chromium .venv/bin/python tests/corporate_flow.py
```

The browser smoke check expects both servers, Chromium and an unchanged seed. The separate write test creates a synthetic engagement. See [test instructions](docs/TESTING.md). Read [AGENTS.md](AGENTS.md) before contributing.
