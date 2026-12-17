# Architecture

```mermaid
flowchart LR
 UI[React workspace] --> V[Vite 5173]
 V -->|/api| A[FastAPI 8000]
 A --> S[Transaction service]
 S --> I[CSV and XLSX validation]
 S --> D[Decimal bridge]
 S --> P[(PostgreSQL 5432)]
 A --> X[OpenPyXL export of saved run]
```

The root entry points preserve the preview configuration. backend/ingest.py validates before persistence. backend/domain.py holds pure functions, bounded input models and pending research. backend/service.py locks an engagement row and compares the supplied revision before writing. All child writes commit together. A fresh import starts with no manual allocations. Reclassification drops the affected working allocation and changing facts clears all working allocations. Prior runs remain available. The export renderer reads a selected snapshot without recalculating against current data. Rendered files are generated on demand and may vary in layout across releases.

## Corporate computation

POST /api/v1/eligibility screens the filing scenario. POST /api/v1/engagements/{eid}/corporate accepts a revision and plan. backend/corporate.py evaluates confirmed facts against backend/authority.py, ties assets to the ledger, calculates section 179, bonus and MACRS in sequence and retains basis differences. Separate totals for the signed bridge and recognized return amounts must reconcile. The persisted calculation includes the schedules and rule version. A mapping or fact change invalidates active corporate results. Manual and automatic allocations cannot be combined.
