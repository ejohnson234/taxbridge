# TaxBridge

TaxBridge prepares draft corporate book-to-tax workpapers from a balanced adjusted trial balance. A preparer can trace each manual difference to its source account, inspect prior calculations and export a review copy. This educational prototype uses synthetic data only. It cannot determine filing requirements, prepare a final Schedule M-1, calculate tax liability or file returns.

![Seeded engagement overview](docs/overview.png)

## Supported scenario

Juniper Ridge Industrial Supply Inc. is a fictional standalone domestic C corporation with calendar 2025 US GAAP accrual books and accrual federal assumptions. The reference ledger has 24 accounts and $7,310,000 on each side. Revenue of $4,210,000 less expenses of $3,850,000 gives $360,000 net book income. Manual permanent differences of +$90,000 and a temporary difference of −$40,000 produce a $410,000 draft bridge. These are example recognition amounts. No authority or eligibility has been verified. See [reference arithmetic](docs/TESTING.md) and [research controls](docs/TAX_RESEARCH.md).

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

In another terminal run `npm run dev`. Open port 5173. For Codex first export CODEX_PREVIEW_HOST with the exact assigned 5173 HTTP preview hostname, excluding scheme and path. Swagger is on port 8000 at /docs. Check both servers with `curl -fsS http://127.0.0.1:5173/api/health`. Ctrl+C stops each server. Use `bash db.sh stop` for the private PostgreSQL 17 cluster. For restarts repeat from `bash db.sh` onward. Seeding skips an existing JR-2025.

The browser sends same-origin /api requests. Set VITE_API_BASE_URL to an alternate API root including /api only for a separate origin. Export CORS_ORIGINS as comma-separated exact origins on FastAPI. API_PROXY_TARGET changes Vite's internal forwarding target. DATABASE_URL accepts a PostgreSQL URL for a dedicated development database in place of db.sh. Export variables in the shell. See [.env.example](.env.example). Do not supply real data or expose unauthenticated writes on untrusted networks.

### Docker Compose

Use a separate checkout or stop the native servers first. Set POSTGRES_PASSWORD to a random URL-safe value in an ignored .env file and keep it for the life of the volume. Run `docker compose up --build`. On managed Linux machines needing the host CA bundle use `docker compose -f compose.yaml -f compose.ca.yaml up --build`. The database has no published port. Web and API ports publish on loopback. Use `docker compose down` to stop. Rebuild after code changes.

## Try the workflow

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
```

The browser smoke check expects both servers, Chromium and an unchanged seed. The separate write test creates a synthetic engagement. See [test instructions](docs/TESTING.md). Read [AGENTS.md](AGENTS.md) before contributing.
