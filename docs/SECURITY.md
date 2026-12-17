# Local demonstration boundary

Use only synthetic records on an isolated, owner-controlled computer. No authentication, company authorization, preparer identity or sign-off exists. Any API caller with access can read and write every engagement. CORS and same-origin write checks reduce accidental browser exposure but do not authenticate clients. Native app listeners bind all interfaces for the private preview. Use network isolation. Never publish as a public service.

The native cluster rejects TCP authentication and uses a Unix socket under owner-only .pgdata. Compose uses an internal network and requires a local password. Never commit environment files. Restrict access to the database and backups. The owner can bypass application protections. Append-only triggers are not tamper-proof against administrators.

Threats include malformed workbooks, oversized uploads, spreadsheet formulas, stale edits and duplicate allocations. Controls include request and parser limits, ZIP bounds, defused XML, literal spreadsheet strings, exact source retention, typed requests, SQL parameters, transactional locks, unique constraints and version checks. Before production add user isolation, least privilege, malware scanning, quotas, independent audit storage, encryption and retention policies, hardened ingress, backups and recovery exercises.
