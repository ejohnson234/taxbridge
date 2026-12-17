# Corporate correction

The [corporate requirements](CORPORATE_ENGINE.md) supersede the historical manual-only scope below. The HR-2025 workflow covers steps 1–15 of section 13 for the [documented subset](tax_research/2025.md). Local verification includes fresh migrations, 85 backend tests, both browser workflows and workbook inspection. See [control figures](TESTING.md). The broader milestone remains partial, including authenticated review, expanded taxpayer scenarios and multi-year assets.

## Historical foundation assessment before US-C-2025.1


Baseline was a README commit and uncommitted Vite JavaScript, FastAPI, a PostgreSQL table with annual totals and a smoke test. The original sample had no trial balance, allocation ledger, verified rules or version history. The proxy and services remain. The old totals endpoint and year switch were retired. This is a **partial milestone**.

Status key follows the requested categories. V = implemented and verified locally. U = implemented but unverified. P = partially implemented. N = not implemented. D = deferred to a subsequent milestone. B = blocked by an environment or research limitation.

| Section | Status | Evidence and remaining scope |
|---|---|---|
| 1 Objective | P | Working educational workpapers. Statutory automation B. |
| 2 Product vision | V / B / D | Steps 1–7, 9–10, 13 and 16 exercised. 8, 12 and verified 14 blocked. 11 manual only. Formal 15 deferred. |
| 3 Ecosystem | V / D | Independent CSV/XLSX and v1 contract. Live integration deferred. |
| 4 GitHub | V | Inspected main, remote branches and open PRs. Foundation branch from initial commit. See GitHub for publication state. |
| 5 Execution | P | Migrated existing app and tested vertical slice. Research gate remains. |
| 6 Scope | V / B | 2025 entity restriction tested. Filing requirements, exemptions, M-3 and M-1 eligibility blocked. |
| 7 Architecture | V / P | React, TypeScript, Router, Query, Tailwind, FastAPI, SQLAlchemy Core, Alembic, PostgreSQL, Compose, OpenPyXL verified. Logging basic. Auth N. |
| 8 Structure | V | Root launchers preserved. Backend modules, frontend, migrations, data, tests and docs. |
| 9 Documentation | V | AGENTS, master, diagrams, methodology, tests and contract saved. |
| 10 Dataset | V / P | Two file formats, 24 accounts, invalid fixtures, arithmetic checks. Limited supporting narratives, no separate evidence files. |
| 11 Database | V / D | Companies, engagements, batches, lines, runs, allocations, indexes, checks, immutable snapshots. Dedicated access, asset, election and review tables deferred. |
| 12 Engagements | V / P | Create, select, reuse named company and revise facts. Fixed scope. No corporate profile editor or approval. |
| 13 Imports | V | Context, file, precision, classifications, equality, duplicate, hash, warnings and trace. No external control-total field. |
| 14 Mapping | V / P | Per-account category, rationale, revision and coverage. No independent reviewer. |
| 15 Differences | V / P | Manual origin, direction, classification, timing and unresolved status. Automated/imported differences and verified evidence unavailable. |
| 16 Integrity | V / P | Decimal, NUMERIC, exact strings, one full-source allocation, signed bridge, losses and snapshots. Split allocations N. |
| 17 Rules | P / B | Versioned pending registry and facts requirements. No enabled evaluators or verified effective dates. |
| 18 Research | B | IRS access denied. All candidates disabled. See TAX_RESEARCH.md. |
| 19 M-1 | V / B / N | Manual bridge, direct ledger recognition cross-check, distinct sources, signs, totals, trace and draft controls verified. Official lines and form correspondence blocked. Independent return computation N. |
| 20 Assets | P / D | Manual depreciation with reversal basis. Asset register and automatic schedules deferred. |
| 21 History | V | Revision snapshots, facts invalidation, original inputs, PostgreSQL update protection and historical export. |
| 22 Workpapers | V / P | Ten worksheets including trial balance, mapping, differences, draft, issues and history. No final sign-off or separate evidence schedules. |
| 23 Review | P / D | Draft, needs information and review required. Formal workflow deferred. |
| 24 Excel | V | Populated selected-run workbook, accounting formats, literal text, frozen headers and stored checks. No formula recalculation needed. PDF deferred. |
| 25 Interface | V / P | Seven connected workspaces. Browser-tested core journey. Advanced review, assets and evidence screens deferred. |
| 26 API | V / P | Versioned reads/writes, validation, Swagger, health, snapshots and export. No pagination. |
| 27 Security | P | Upload limits, formula protection, CORS, transactions. No user authentication or tenant isolation. Local synthetic use only. |
| 28 Exchange | V / D | v1 file specification and proposed envelope. No adapters. |
| 29 Tests | V / B / D | See TESTING.md. Legal cases blocked. Permission and approval tests deferred with features. |
| 30 CI | V | Push and PR runs passed on e52a0cc. See Actions for the current revision and TESTING.md for diagnostics. |
| 31 Scope | P | Accounting and manual preparation implemented. Automated tax treatments and official M-1 blocked. |
| 32 Acceptance | P | See matrix below. |
| 33 Roadmap | D | Sequenced in ROADMAP.md. |
| 34 README | V | Startup, workflow, actual screenshot, scope, examples and limitations. |
| 35 Pull request | V | PR #1 opened against main. Human review pending. |
| 36 Report | P | Local evidence in README, testing notes and delivery report. No final tax result. |
| 37 Principles | P | Draft controls, history and manual trace. Legal verification outstanding. |
| 38 Execution | P | Working foundation delivered within research constraints. |
| 39 Infrastructure | V / U | Ports, Vite proxy, Swagger and private database tested on cloud computer. Hosted owner-session access unverified. |

## Acceptance matrix

- V 1–3 startup, seeded engagement and assumptions, 4–9 sample access, ingestion, errors, sources, mapping and computed earnings, 10–13 facts and manual differences, 17–19 open items, workbook and independent arithmetic.
- B 14 official Schedule M-1. P 15 trace from the draft to sources only. P 16 disabled research records available, verified authority documentation blocked.
- Manual sample access can be checked at /api/v1/samples/csv and /api/v1/samples/xlsx through the Vite proxy. See TESTING.md for the independent control amounts.
