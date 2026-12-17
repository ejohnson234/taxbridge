# PostgreSQL entities

```mermaid
erDiagram
 company ||--o{ engagement : owns
 engagement ||--o{ batch : imports
 batch ||--|{ ledger : contains
 batch ||--|{ run : versions
 run ||--o{ allocation : supports
```

Every table uses an integer id and a timezone-aware creation timestamp. Company names and engagement references are unique. An engagement stores the original facts and a 2025 check. The fixed scope is copied into the snapshot. A batch stores exact original bytes, filename and SHA-256 unique within the engagement. Ledger lines carry unique account code per batch, NUMERIC(14,2) debit and credit and JSONB detail with row, classification and source.

A run records an event and JSONB snapshot including profile, mappings, input rows, rules, rationale, method, time, limitations, issues and string amounts. Latest run by id per engagement is working state. Each allocation stores NUMERIC(14,2) book, tax and signed delta unique by run and code. The code refers to the same batch through the run. The service enforces that association. Triggers reject updates/deletes of batches, rows, runs and allocations. The archived taxbridge_demo table on older installations is ignored. No 2024 data enters this model.

Migrations 27d33687cff7 and 441ca52e9814 create the core and backfill the allocation index from existing snapshots. The API uses /api/v1/engagements and nested imports, mapping, facts, adjustments, remove and export paths. GET with rid selects a past run. Swagger documents requests. A 409 indicates a duplicate or stale write and 422 indicates invalid input.

## Corporate run

The existing JSONB snapshot carries an optional corporate object. Absent on manual runs, it preserves the submitted plan, confirmations, authority records, asset elections, schedules, temporary balances and reconciliation results. Monetary amounts use decimal strings. Source account references resolve within the associated ledger version. No schema migration is needed.
