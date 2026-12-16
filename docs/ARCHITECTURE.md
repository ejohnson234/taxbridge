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

## Future asset design

Link an asset to company, source document and cost account. Record category, acquisition and service dates, cost, residual value, book life and method, business use and disposal. Separate annual tax records hold basis, recovery period, system, convention, elections and evidence for special allowances. Retain dated book and tax schedules including current charges, accumulated balances, carrying value, adjusted basis and reversal roll-forward. Require verified rules and elections before generating charges. Only manual aggregate recognition is available now.
