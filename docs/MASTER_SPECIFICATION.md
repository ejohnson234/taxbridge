# TAXBRIDGE — MASTER PRODUCT SPECIFICATION & CODEX DEVELOPMENT INSTRUCTIONS

## Milestone 1: Corporate Tax Accounting Foundation, Book-to-Tax Reconciliation & Tax Workpaper Engine

---

## 1. Role and Project Objective

You are my lead tax technology engineer, corporate income tax specialist, financial accounting systems architect, database architect, and senior full-stack software developer.

Build a sophisticated, functional, production-inspired corporate tax accounting application named **TaxBridge** inside my GitHub repository:

`ejohnson234/taxbridge`

TaxBridge is an independent professional portfolio project demonstrating the intersection of:

- U.S. federal corporate income taxation.
- Financial accounting under U.S. GAAP.
- Corporate tax compliance.
- Tax research and statutory interpretation.
- Book-to-tax reconciliation.
- Financial reporting for income taxes.
- Accounting information systems.
- Relational database architecture.
- Deterministic financial calculation engines.
- Professional tax workpaper preparation.
- Financial data integrity and internal controls.
- Full-stack software engineering.

I am pursuing a BSBA in Accounting at Old Dominion University, with an expected graduation date of December 2027. I intend to pursue CPA licensure and develop substantive expertise relevant to corporate taxation, tax technology, financial advisory, and eventually tax law.

My target employers include Deloitte, PwC, EY, KPMG, and other major professional services firms.

This project must demonstrate genuine accounting and taxation knowledge alongside sophisticated technical implementation.

**Do not build a generic tax calculator, a static dashboard, a superficial Form 1120 imitation, or a collection of disconnected frontend demonstrations.**

Build a credible, functional tax technology application with transparent calculations, defensible tax treatments, professional workpapers, and strong engineering foundations.

The application is educational and production-inspired. It must not be represented as commercial tax preparation software, certified tax software, or software suitable for filing actual taxpayer returns.

---

## 2. Product Vision

TaxBridge transforms corporate accounting records into transparent, traceable, documented, and reviewable federal corporate income tax reconciliations.

Imagine that a corporate tax associate receives an adjusted trial balance from a company's financial accounting department.

Although the company's financial statements are prepared under U.S. GAAP, its financial accounting income differs from its federal tax-return income because financial accounting standards and tax laws recognize certain revenues, expenses, gains, losses, and deductions differently.

The tax department needs a system that allows professionals to:

1. Create a corporate tax engagement.
2. Import an adjusted trial balance.
3. Validate financial records.
4. Map financial accounts to tax workpaper classifications.
5. Determine net income per books.
6. Identify potential book-to-tax differences.
7. Collect supporting taxpayer facts.
8. Apply verified tax rules.
9. Calculate supported adjustments.
10. Distinguish permanent and temporary differences.
11. Prepare depreciation and other supporting schedules.
12. Generate a reconciliation aligned with Form 1120 Schedule M-1.
13. Trace calculations to original accounting records.
14. Document applicable tax authorities.
15. Review and approve workpapers.
16. Export professional tax documentation.

Every material adjustment should answer:

- What accounting amount originated the adjustment?
- Why does the book treatment differ from the tax treatment?
- What tax authority supports the treatment?
- What taxpayer facts establish eligibility?
- How was the adjustment calculated?
- Is the difference permanent or temporary?
- What documentation supports the conclusion?
- Which tax rule version was applied?
- Who prepared and reviewed the adjustment?

TaxBridge should automate appropriate calculations without eliminating professional judgment.

---

## 3. Relationship to Other Portfolio Applications

TaxBridge belongs to a broader accounting technology ecosystem consisting of three independently branded applications.

### LedgerLab

A financial accounting and accounting information systems application responsible for:

- General ledger management.
- Journal entries.
- Accounting transactions.
- Trial balances.
- Financial statements.
- Business accounting operations.

Repository:

`ejohnson234/ledgerlab`

### AuditLens

An audit analytics and risk intelligence application responsible for:

- Transaction testing.
- Risk identification.
- Financial anomaly detection.
- Audit evidence.
- Internal control analysis.
- Audit documentation.

### TaxBridge

A corporate tax technology application responsible for:

- Importing accounting data.
- Book-to-tax reconciliation.
- Corporate tax adjustments.
- Supporting tax schedules.
- Tax authority documentation.
- Professional tax workpapers.

Each application must function independently.

Design documented, versioned data contracts that allow future integration without duplicating accounting business logic.

Inspect any existing accessible shared dataset specifications or accounting data contracts before creating new ones.

Do not assume that another repository, service, or integration is available.

If access to LedgerLab or AuditLens is unavailable, create an independent synthetic dataset and document the proposed integration contract.

Do not invent an umbrella company, parent organization, unrelated branding, or artificial commercial affiliation.

---

## 4. Repository and GitHub Instructions

Begin by inspecting:

`ejohnson234/taxbridge`

Inspect the existing repository structure, current branch, documentation, configuration, and implementation status.

Then:

1. Use the current `main` branch as the starting point.
2. Create the development branch `feat/taxbridge-foundation`.
3. Preserve existing valid files and repository history.
4. Establish a professional repository structure.
5. Create persistent product and engineering documentation.
6. Implement actual functional software.
7. Execute automated tests.
8. Run applicable code quality checks.
9. Commit completed work using descriptive commit messages.
10. Push the development branch.
11. Create a pull request targeting `main`.
12. Do not merge the pull request automatically.

Do not force-push, delete existing branches, overwrite unrelated work, or remove valid existing functionality.

Do not attribute project authorship to Codex, ChatGPT, or an invented development organization in the README, application branding, repository metadata, or portfolio documentation.

If repository permissions or environment limitations prevent pushing or opening a pull request, identify the exact blocker and preserve the completed implementation.

Do not claim that a branch, commit, deployment, or pull request exists unless it actually exists.

---

## 5. Development Execution Strategy

Treat this specification as the long-term product requirements document.

Do not attempt to implement every advanced feature superficially in one pull request.

The immediate objective is:

**Milestone 1: Corporate Tax Accounting Foundation and Initial Book-to-Tax Reconciliation.**

Build a complete, functional vertical slice extending from imported financial records through backend calculations, database persistence, reconciliation, frontend presentation, and Excel workpaper export.

Prioritize:

1. Accounting correctness.
2. Tax accuracy.
3. Calculation integrity.
4. Source traceability.
5. Maintainable software architecture.
6. Reliable automated testing.
7. Professional interface design.

Advanced features must be documented as planned rather than represented as completed.

If the entire immediate scope cannot be implemented reliably in one reviewable change, deliver the strongest complete vertical slice possible and document remaining tasks.

Never introduce unsupported financial calculations merely to satisfy a feature checklist.

Do not stop after planning, architecture design, documentation creation, or frontend mockups.

Proceed with implementation.

---

## 6. Initial Tax Scope and Taxpayer Assumptions

Use federal tax year **2025** as the initial supported historical tax year.

The application must be designed to support additional tax years through explicit configuration and versioned tax rules.

The initial taxpayer should be:

- A fictional domestic United States C corporation.
- A calendar-year taxpayer.
- A corporation preparing financial statements under U.S. GAAP.
- An accrual-basis financial accounting entity.
- An accrual-basis federal income tax taxpayer.
- A standalone corporation rather than a consolidated tax group.
- A taxpayer with straightforward domestic business operations.
- A taxpayer whose facts support the intended Schedule M-1 reconciliation.

If an established synthetic company already exists in the related project ecosystem, prefer reusing it where appropriate.

Otherwise, create a realistic fictional corporation operating in an industry such as wholesale distribution, industrial supplies, or manufacturing.

Verify applicable:

- Form 1120 filing requirements.
- Schedule M-1 filing requirements.
- Schedule M-3 thresholds and requirements.
- Relevant exemptions.
- Tax-year-specific rules.

Document why the fictional corporation uses Schedule M-1.

Do not initially support:

- Individual income taxation.
- Partnerships.
- S corporations.
- International taxation.
- Foreign tax credits.
- Multistate taxation.
- State apportionment.
- Complex consolidated returns.
- Electronic filing.
- Unverified aggressive tax planning strategies.

These limitations must be documented and reflected in application behavior.

---

## 7. Technical Architecture

Implement a modular monolithic architecture with clearly separated domain services.

### Frontend

- React.
- TypeScript.
- Vite.
- Tailwind CSS.
- React Router.
- TanStack Query or an appropriate equivalent for server-state management.
- Accessible, reusable interface components.

### Backend

- Python.
- FastAPI.
- Pydantic.
- SQLAlchemy 2.
- Alembic.
- Structured application configuration.

### Database

- PostgreSQL.
- Foreign key constraints.
- Unique constraints.
- Transaction integrity.
- Appropriate indexes.
- Exact monetary data types.

### Data Processing and Reporting

- Python Decimal.
- Pandas where useful for tabular ingestion and transformation.
- OpenPyXL for Excel ingestion and workpaper exports.
- ReportLab or an appropriate PDF library in later milestones.

### Testing

- Pytest.
- Backend unit tests.
- Database integration tests.
- API integration tests.
- Frontend component tests where appropriate.
- End-to-end workflow tests as the application matures.

### Engineering Infrastructure

- Docker.
- Docker Compose.
- GitHub Actions.
- API documentation.
- Environment-based configuration.
- Dependency version management.
- Structured logging.
- Secure configuration.

Separate application responsibilities into:

- Authentication and authorization.
- Company management.
- Tax engagement management.
- Financial data ingestion.
- Trial balance validation.
- Account mapping.
- Tax-year configuration.
- Tax authority management.
- Tax rule evaluation.
- Adjustment calculations.
- Reconciliation services.
- Depreciation services.
- Workpaper generation.
- Review workflows.
- Evidence management.
- Reporting and exports.
- Audit history.
- External data contracts.

Tax calculations must occur in backend domain services.

Do not place authoritative tax logic inside React components.

The financial calculation engine should be independently executable and testable without launching the frontend or connecting to a production database.

---

## 8. Repository Structure

Establish a maintainable structure similar to:

```text
taxbridge/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   ├── api/
│   │   │   └── v1/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   ├── services/
│   │   │   ├── companies/
│   │   │   ├── engagements/
│   │   │   ├── ingestion/
│   │   │   ├── mapping/
│   │   │   ├── reconciliation/
│   │   │   ├── depreciation/
│   │   │   ├── workpapers/
│   │   │   ├── review/
│   │   │   └── exports/
│   │   └── tax_engine/
│   │       ├── registry.py
│   │       ├── evaluator.py
│   │       ├── classifications.py
│   │       └── rules/
│   │           └── ty2025/
│   ├── migrations/
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── fixtures/
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── features/
│   │   ├── layouts/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── types/
│   └── package.json
├── data/
│   ├── synthetic/
│   ├── templates/
│   └── test_fixtures/
├── docs/
│   ├── architecture/
│   ├── tax_research/
│   ├── workpapers/
│   └── contracts/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── AGENTS.md
├── LICENSE
└── README.md
```

Adapt this structure where justified by existing repository conventions.

Avoid unnecessary abstractions, empty architectural layers, and premature microservices.

---

## 9. Persistent Project Documentation

Create and maintain:

- `AGENTS.md`
- `docs/PRODUCT_REQUIREMENTS.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_DICTIONARY.md`
- `docs/TAX_RESEARCH.md`
- `docs/ROADMAP.md`
- `docs/TESTING.md`
- `docs/LIMITATIONS.md`
- `docs/SECURITY.md`
- `docs/contracts/TRIAL_BALANCE_V1.md`

The documentation must explain:

- Product objectives.
- Supported workflows.
- Tax accounting methodology.
- Architectural decisions.
- Database relationships.
- Taxpayer assumptions.
- Tax authorities actually verified.
- Calculation conventions.
- Testing methodology.
- Known limitations.
- Future milestones.
- Development environment setup.

Include architecture and entity relationship diagrams using Mermaid or another maintainable documentation format.

AGENTS.md should preserve essential project-specific instructions for future development sessions.

Distinguish implemented, partially implemented, planned, and unsupported functionality.

---

## 10. Synthetic Corporate Dataset

Create a realistic, internally consistent adjusted trial balance for the fictional corporate taxpayer.

Include appropriate accounts for:

- Cash.
- Accounts receivable.
- Allowance for doubtful accounts.
- Inventory.
- Prepaid expenses.
- Fixed assets.
- Accumulated depreciation.
- Accounts payable.
- Accrued liabilities.
- Other assets and liabilities.
- Common stock.
- Retained earnings.
- Sales revenue.
- Cost of goods sold.
- Payroll expenses.
- Operating expenses.
- Book depreciation expense.
- Meals expenses.
- Entertainment expenses where appropriate.
- Potentially nondeductible penalties.
- Interest income.
- Bad debt expense.
- Accrued expenses.
- Federal income tax expense where appropriate.

The adjusted trial balance must satisfy:

- Total debits equal total credits.
- Income statement balances produce the documented net book income.
- Balance sheet accounts reconcile under the stated accounting assumptions.
- Account classifications are consistent.
- Taxpayer facts support each implemented tax adjustment.
- Workpaper totals reconcile to source balances.

Create supporting synthetic records, such as:

- Expense descriptions.
- Business purpose records.
- Asset purchase records.
- Placed-in-service dates.
- Tax-exempt interest documentation.
- Penalty descriptions.
- Deduction eligibility facts.
- Relevant accounting estimates.
- Supporting tax elections where applicable.

Do not infer tax treatments solely from account names.

Create both CSV and Excel sample datasets.

Create separate invalid datasets for testing:

- Unbalanced trial balances.
- Duplicate accounts.
- Invalid monetary values.
- Missing required fields.
- Unsupported classifications.
- Incorrect signs.
- Inconsistent totals.
- Missing mappings.
- Unresolved taxpayer facts.

Document an independently calculated reference reconciliation.

Expected results must not be generated exclusively by the same calculation engine they are intended to test.

Use synthetic data only.

---

## 11. Database Architecture

Design a normalized PostgreSQL database.

Use third normal form where practical, with deliberate immutable snapshots where historical reproducibility requires them.

The initial and future data model should accommodate the following entities.

### Organization and Access

- Companies.
- Users.
- Roles.
- Company memberships.
- User permissions.

### Tax Engagements

- Tax years.
- Tax engagements.
- Taxpayer profiles.
- Taxpayer assumptions.
- Tax elections.

### Financial Data

- Source files.
- Import batches.
- Trial balance imports.
- Trial balance lines.
- General ledger account definitions.
- Account classifications.
- Tax categories.
- Account mappings.
- Mapping versions.

### Tax Rules

- Tax authorities.
- Tax rules.
- Tax rule versions.
- Rule-authority relationships.
- Required taxpayer facts.
- Rule parameters.
- Rule verification status.

### Tax Adjustments

- Book-to-tax adjustments.
- Adjustment versions.
- Adjustment source allocations.
- Adjustment classifications.
- Calculation runs.
- Calculation inputs and outputs.
- Temporary difference rollforwards.

### Fixed Assets

- Fixed assets.
- Book depreciation profiles.
- Tax depreciation profiles.
- Depreciation schedules.
- Asset classification.
- Asset-level tax elections.

### Reconciliation and Workpapers

- Reconciliation runs.
- Reconciliation lines.
- Reconciliation adjustment relationships.
- Workpapers.
- Workpaper versions.
- Evidence documents.
- Evidence relationships.
- Review comments.
- Approval records.
- Review issues.
- Audit events.
- Export records.

Do not create redundant copies of permanent and temporary adjustment data where a normalized common adjustment model is appropriate.

Use specialized schedules for additional information, such as temporary difference reversals.

Implement only the tables required for the current milestone while documenting the intended future schema.

Enforce:

- Foreign key integrity.
- Appropriate unique constraints.
- Company-level data separation.
- Precise monetary storage.
- Transaction boundaries.
- Explicit record statuses.
- Version history.
- Source traceability.
- Protection against unintended destructive changes.

Use Alembic migrations.

Do not rely exclusively on automatic table creation as a replacement for database migrations.

---

## 12. Company and Tax Engagement Management

Implement functional company and engagement management.

An engagement should identify:

- Company.
- Legal entity type.
- Tax year.
- Fiscal period.
- Federal tax jurisdiction.
- Book accounting method.
- Tax accounting method.
- Engagement reference.
- Engagement status.
- Relevant taxpayer assumptions.

Support engagement statuses such as:

- Draft.
- Data imported.
- Mapping in progress.
- Adjustments in progress.
- Reconciliation prepared.
- Review required.
- Approved where review controls are implemented.

Prevent unsupported tax years or taxpayer structures from silently proceeding through the calculation engine.

Provide a seeded demonstration engagement.

---

## 13. Trial Balance Import Engine

Implement functional CSV and XLSX imports.

Support fields including:

- Company identifier.
- Tax year or fiscal period.
- Account number.
- Account description.
- Account classification.
- Debit balance.
- Credit balance.
- Optional mapping category.
- Source reference.

Company and period metadata may be supplied through the engagement context rather than repeated in every row, provided the import contract is explicit.

Validate:

- Required columns.
- File type.
- File size.
- Empty imports.
- Duplicate account codes under the supported import format.
- Invalid monetary values.
- Unsupported precision.
- Incorrect sign conventions.
- Invalid account classifications.
- Unsupported fiscal periods.
- Company identification.
- Inconsistent imported totals.
- Trial balance equality.

Distinguish import-blocking errors from nonblocking warnings.

An otherwise valid trial balance containing unmapped accounts may be imported, but required unresolved mappings must prevent reconciliation finalization.

Preserve:

- Original file name.
- File hash.
- Import timestamp.
- Source row numbers.
- Original imported values.
- Validation results.
- Import version.
- Associated company and engagement.

Do not silently modify accounting amounts.

Do not silently round invalid source values to force a trial balance to reconcile.

Do not interpret blank, malformed, or missing fields as valid monetary amounts unless the documented import contract explicitly allows that treatment.

Provide meaningful error responses that identify the affected rows and validation failures.

Implement duplicate import detection.

Provide downloadable sample import templates.

---

## 14. Account Mapping Engine

Build an account mapping workspace.

Allow users to classify imported general ledger accounts into appropriate financial and tax workpaper categories.

Support:

- Revenue accounts.
- Expense accounts.
- Gains and losses.
- Asset accounts.
- Liability accounts.
- Equity accounts.
- Tax adjustment candidates.
- Unmapped accounts.
- Reviewed mappings.
- Mapping explanations.

Distinguish financial account classification from tax treatment classification.

A general ledger account name may suggest a potential adjustment category, but it must not determine deductibility automatically.

Where tax treatment depends on facts absent from the accounting records, require supporting information.

Record:

- Original account.
- Assigned tax category.
- Mapping rationale.
- Mapping status.
- User or process responsible.
- Mapping timestamp.
- Mapping version.

Prevent unresolved material classifications from being overlooked.

Provide a clear mapping coverage indicator based on actual imported records.

---

## 15. Book-to-Tax Adjustment Classification Framework

Support independent classification dimensions.

### Difference Type

- Permanent.
- Temporary.
- Unresolved.

### Adjustment Direction

- Increase.
- Decrease.
- Zero.

### Origin

- Rule-generated.
- Manually supplied.
- Imported.

### Timing

- Origination.
- Reversal.
- Not applicable.

### Calculation Status

- Calculated.
- Needs information.
- Review required.
- Unsupported.
- Invalid.

### Evidence Status

- Complete.
- Incomplete.
- Missing.

### Review Status

- Draft.
- Prepared.
- Submitted.
- Approved.
- Returned for correction.

### Reconciliation Classification

- Applicable Schedule M-1 line.
- Supporting subcategory.
- Workpaper reference.

Do not assume that permanent differences always increase reconciled income or temporary differences always decrease it.

Both difference types may produce positive or negative adjustments.

A temporary difference should not be classified as reversing merely because a ledger account has a timing-related description.

Require a documented basis for its expected reversal.

---

## 16. Monetary Calculation Integrity

All authoritative monetary calculations must use Python Decimal and appropriately configured PostgreSQL NUMERIC fields.

Do not use binary floating-point arithmetic for authoritative financial calculations.

Preserve monetary precision through:

- Import.
- Validation.
- Database storage.
- API serialization.
- Calculation services.
- Workpaper generation.
- Export.

Define explicit monetary precision and rounding policies.

Distinguish internal calculation precision from tax-return presentation rounding.

Use signed adjustment conventions:

- Positive adjustments increase reconciled income.
- Negative adjustments decrease reconciled income.

For expense adjustments:

`Adjustment = Book Expense - Tax Deduction`

For income adjustments:

`Adjustment = Tax Income Recognition - Book Income Recognition`

The general reconciliation is:

`Reconciled Income = Net Book Income + Sum of Signed Adjustments`

Support:

- Net book losses.
- Negative adjustments.
- Zero adjustments.
- Appropriate reversals.
- Partial deductibility.
- Explicit allocation of accounting balances.

Prevent:

- Duplicate adjustment identifiers.
- Double-counting of source amounts.
- Over-allocation of source balances.
- Applying incompatible rules to the same amount.
- Unsupported calculations being treated as complete.
- Recalculations silently overwriting historical results.

Preserve separate book amounts, tax amounts, and calculated differences.

Record sufficient source allocations to explain how each adjustment relates to the original trial balance.

---

## 17. Versioned Tax Rules Engine

Implement a configurable, deterministic tax rules engine.

Use a registry of structured tax rule metadata and explicitly implemented, maintainable calculation handlers.

Do not execute arbitrary user-supplied Python code or untrusted dynamic formulas.

Each tax rule should specify:

- Unique rule identifier.
- Rule name.
- Applicable jurisdiction.
- Tax year.
- Effective dates.
- Expiration date where applicable.
- Legal authority.
- Treasury Regulation references where applicable.
- Relevant IRS instructions or guidance.
- Authoritative source URLs.
- Research verification date.
- Taxpayer eligibility requirements.
- Required factual inputs.
- Exceptions.
- Calculation method.
- Applicable parameters.
- Difference classification.
- Schedule M-1 classification.
- Adjustment direction methodology.
- Rounding policy.
- Known limitations.
- Rule version.
- Associated automated tests.
- Verification status.

The engine must select the appropriate rule version based on the engagement's tax year and other applicable effective-date requirements.

A rule must not become active merely because its metadata exists.

Implement verification statuses such as:

- Pending research.
- Verified for supported scenario.
- Disabled.
- Superseded.
- Unsupported.

When required facts are missing, return a structured NEEDS_INFORMATION or REVIEW_REQUIRED result.

Never silently substitute a zero adjustment for an unresolved tax treatment.

Implement a small collection of verified rules during Milestone 1 rather than a large collection of unreliable rules.

Potential initial candidates include:

- Federal income tax expense.
- Certain government fines and penalties.
- Qualifying business meals subject to applicable deduction limitations.
- Certain nondeductible entertainment expenses.
- Qualifying tax-exempt interest.

Potential later candidates include:

- Book and tax depreciation differences.
- Accrued expense timing differences.
- Bad debt timing differences.
- Prepaid expense treatment.
- Section 179 deductions.
- Special depreciation allowances.
- Additional corporate tax adjustments.

Do not treat these candidate categories as automatically deductible or nondeductible.

Enable only those specific treatments supported by verified tax authorities and documented taxpayer facts.

For initial temporary difference functionality, allow explicitly supplied, documented book and tax recognition amounts with appropriate review status if automatic legal treatment has not yet been implemented.

Clearly distinguish manually documented adjustments from verified automated tax rules.

---

## 18. Authoritative Tax Research Standards

Before implementing a definitive tax treatment:

1. Identify the relevant federal tax year.
2. Identify the applicable Internal Revenue Code provisions.
3. Review relevant Treasury Regulations.
4. Review official IRS forms and instructions.
5. Identify effective dates.
6. Identify statutory exceptions.
7. Determine required taxpayer facts.
8. Identify necessary elections.
9. Document assumptions and limitations.
10. Create independently verifiable calculation examples.

Use authoritative sources including:

- Internal Revenue Code.
- Treasury Regulations.
- Official IRS Form 1120.
- Official Form 1120 instructions.
- Official Schedule M-3 instructions.
- IRS Publication 946 where relevant.
- Other applicable official IRS guidance.
- FASB accounting guidance for financial reporting tax concepts.

Distinguish:

- Statutes.
- Regulations.
- Administrative guidance.
- IRS form instructions.
- Secondary explanations.
- Financial accounting guidance.

Do not invent legal citations, statutory interpretations, filing requirements, deduction limits, effective dates, or authoritative references.

Do not claim a source has been independently reviewed unless it was actually accessed.

If network access or research limitations prevent verification:

- Document the limitation.
- Identify the affected rule.
- Preserve it as a disabled research record where appropriate.
- Do not implement it as definitive automated tax treatment.

Maintain tax research records in `docs/tax_research/`.

For each verified rule, document the authority, relevant facts, calculation methodology, applicable year, and independent test cases.

Use archived tax-year-specific sources where available.

Do not use current-year rules automatically for historical engagements.

---

## 19. Schedule M-1 Reconciliation Engine

Build a functional reconciliation engine aligned with the verified Form 1120 Schedule M-1 structure for the selected tax year.

Support applicable reconciliation categories for:

- Net income or loss per books.
- Federal income tax expense recorded on books.
- Excess capital losses where supported.
- Income included in return income but absent from book income.
- Expenses recorded on books but not deductible in the applicable return.
- Income recorded on books but excluded from return income.
- Deductions on the return not charged against current book income.
- Required reconciliation subtotals.
- Final reconciled return-income measure.

Use explicit line-level mapping.

Verify the applicable Schedule M-1 form structure and the corresponding Form 1120 line before implementing the reconciliation.

Distinguish Schedule M-1 reconciliation income from:

- Final taxable income.
- Taxable income after applicable deductions.
- Federal income tax liability.
- Current tax expense.
- Deferred tax expense.
- An ASC 740 income tax provision.

Do not represent these amounts as interchangeable.

Maintain separate identification of federal income tax expense and other nondeductible expenses.

For depreciation and other differences with specific supporting classifications, preserve their appropriate line or subline detail.

Each reconciliation line should allow source-level drill-down to:

- Supporting adjustments.
- Original trial balance lines.
- Book amounts.
- Tax amounts.
- Calculation rationale.
- Applicable rule version.
- Supporting authority.
- Review status.

Where an independent Form 1120 income computation is implemented, compare its corresponding income amount with the Schedule M-1 result.

If an independent return-income computation has not been implemented, identify that cross-check as unavailable.

Do not describe a sum of adjustments as an independently verified return reconciliation when both results originate from the same calculation pathway.

Block reconciliation finalization when:

- Material adjustments remain unresolved.
- Required account mappings are missing.
- Required taxpayer facts are missing.
- Source allocations fail validation.
- Reconciliation checks fail.
- Required review controls have not been satisfied.

Allow draft calculations to display known amounts while clearly identifying unresolved items.

Do not present draft or incomplete calculations as finalized tax workpapers.

---

## 20. Fixed Asset and Depreciation Workpaper Architecture

Design the fixed asset module to support:

- Asset identifier.
- Asset description.
- Asset category.
- Acquisition date.
- Placed-in-service date.
- Original book cost.
- Tax basis.
- Book residual value.
- Book useful life.
- Book depreciation method.
- Tax recovery period.
- Applicable tax depreciation system.
- Applicable depreciation convention.
- Business-use percentage.
- Section 179 elections.
- Special depreciation eligibility.
- Special depreciation elections.
- Book accumulated depreciation.
- Tax accumulated depreciation.
- Book carrying amount.
- Adjusted tax basis.
- Current-year depreciation.
- Cumulative book-to-tax differences.
- Asset disposal information.
- Supporting documentation.

Research applicable:

- IRC Sections 167 and 168.
- MACRS.
- Applicable depreciation methods and conventions.
- Section 179.
- Special depreciation allowances.
- Tax-year-specific legislative changes.

Do not assume universal eligibility for MACRS methods, bonus depreciation, Section 179, or a specific convention.

Where treatment requires additional facts or elections, collect explicit inputs or return a review-required status.

The initial milestone may support manually documented book and tax depreciation amounts rather than a comprehensive automatic depreciation engine.

Implement automatic depreciation calculations only if the supported scenario and expected calculations have been independently verified.

Advanced depreciation methods, asset disposals, election optimization, and cumulative reversal schedules belong to subsequent milestones.

Document the planned architecture without falsely representing unimplemented methods as functional.

---

## 21. Historical Calculation Reproducibility

Implement a calculation history model.

A saved calculation should preserve:

- Calculation identifier.
- Company.
- Tax engagement.
- Tax year.
- Original input values.
- Source-account references.
- Relevant taxpayer facts.
- Applicable tax rule identifier.
- Rule version.
- Calculation method.
- Calculated outputs.
- Rounding convention.
- Calculation timestamp.
- Calculation status.

Use immutable calculation snapshots.

Changing a rule, taxpayer fact, source amount, or adjustment must not silently alter historical calculations.

Where a reconciliation is regenerated, retain its relationship to the relevant input and adjustment versions.

Approved records must remain historically reproducible.

Document the distinction between:

- Current working data.
- Saved calculation runs.
- Historical workpaper versions.
- Approved records.

---

## 22. Professional Tax Workpaper Management

Design TaxBridge around professional tax workpapers rather than generic dashboard summaries.

Use a structured workpaper index such as:

| Reference | Workpaper |
|---|---|
| A-100 | Engagement Summary |
| A-110 | Taxpayer Assumptions |
| B-100 | Adjusted Trial Balance |
| B-110 | Trial Balance Validation |
| B-120 | Account Mapping |
| C-100 | Book-to-Tax Reconciliation |
| C-110 | Permanent Differences |
| C-120 | Temporary Differences |
| D-100 | Fixed Asset Register |
| D-110 | Book Depreciation |
| D-120 | Tax Depreciation |
| D-130 | Depreciation Reconciliation |
| E-100 | Meals and Entertainment |
| E-110 | Penalties and Fines |
| E-120 | Bad Debt Adjustments |
| E-130 | Accrued Expenses |
| F-100 | Schedule M-1 |
| G-100 | Tax Authority Index |
| H-100 | Review Notes |
| H-110 | Final Approval and Sign-Off |

Each implemented workpaper should contain appropriate:

- Workpaper reference.
- Company identification.
- Tax year.
- Source accounts.
- Adjustment descriptions.
- Book amounts.
- Tax amounts.
- Calculated differences.
- Calculation rationale.
- Tax authority references.
- Rule versions.
- Supporting facts.
- Preparation status.
- Review status.
- Preparation and review timestamps.

Provide workpapers for the supported Milestone 1 workflows.

Do not generate fake workpapers for unimplemented features.

---

## 23. Review and Approval Workflow

Design a professional review process supporting:

- Draft preparation.
- Prepared status.
- Submission for review.
- Reviewer assignment.
- Reviewer comments.
- Returned-for-correction status.
- Approval.
- Rejection.
- Open issue tracking.
- Review timestamps.
- Version history.
- Supporting evidence.
- Sign-off records.

Where formal review is implemented:

- Prevent preparers from approving their own work.
- Enforce reviewer permissions.
- Prevent approval of unresolved material calculations.
- Prevent approval where required evidence is missing.
- Preserve approved workpaper versions.
- Require new review after material changes.
- Maintain immutable approval history.

For Milestone 1, prioritize accurate preparation statuses, calculation history, and basic review-ready workpapers.

Comprehensive reviewer collaboration, evidence attachments, permission administration, and formal approval workflows may be completed in subsequent milestones.

Do not display an approved status merely because a calculation was successfully executed.

If role-based access or reviewer separation is incomplete, do not claim that professional segregation-of-duties controls are implemented.

---

## 24. Professional Excel Workpaper Exports

Implement functional Excel exports using OpenPyXL.

The exported workbook must contain real financial data and calculated results from the backend.

Include worksheets appropriate to the supported workflow, such as:

- Engagement Summary.
- Adjusted Trial Balance.
- Import Validation.
- Account Mapping.
- Permanent Differences.
- Temporary Differences.
- Schedule M-1.
- Tax Authority References.
- Calculation History.
- Open Issues and Limitations.

Include:

- Company identification.
- Tax year.
- Workpaper references.
- Source accounts.
- Calculation explanations.
- Book amounts.
- Tax amounts.
- Adjustment amounts.
- Reconciliation totals.
- Preparation status.
- Review status.
- Applicable tax authorities.

Apply professional spreadsheet formatting:

- Consistent typography.
- Clear worksheet titles.
- Accounting number formats.
- Right-aligned monetary amounts.
- Negative amounts displayed consistently.
- Appropriate column widths.
- Frozen headers where useful.
- Clear subtotal and total formatting.
- Print settings.
- Source references.
- Distinct presentation of unresolved items.

Include formulas where they add value.

Provide independently calculated expected results and explicit reconciliation checks.

OpenPyXL does not itself evaluate spreadsheet formulas. Do not falsely claim formulas were recalculated unless an appropriate spreadsheet calculation environment was actually used.

Ensure authoritative calculation results are available independently of workbook recalculation.

Protect against spreadsheet formula injection through user-controlled text.

Do not generate a workbook containing static placeholder financial figures unrelated to the active engagement.

PDF workpaper generation may be implemented in a later milestone.

---

## 25. User Interface and Design System

Build a polished, professional enterprise tax technology interface.

The application should resemble serious accounting and corporate tax workpaper software rather than a decorative analytics dashboard.

Use:

- Restrained professional colors.
- Deep teal, slate, neutral backgrounds, and white where appropriate.
- Consistent typography.
- Persistent sidebar navigation.
- Compact financial tables.
- Right-aligned monetary values.
- Clear workpaper identifiers.
- Professional accounting number formats.
- Meaningful preparation and review statuses.
- Contextual validation messages.
- Clear empty states.
- Accessible form controls.
- Responsive layouts.
- Consistent visual hierarchy.
- Expandable supporting calculations.
- Source-level drill-down.

Avoid:

- Excessive gradients.
- Decorative financial charts.
- Oversized metric cards.
- Unnecessary animations.
- Generic SaaS landing pages.
- Fake testimonials.
- Artificial customer counts.
- Invented commercial claims.
- Hardcoded financial metrics.
- Simulated successful API responses.

### Planned Navigation

**Engagement**

- Overview.
- Company Profile.
- Taxpayer Assumptions.
- Trial Balance.
- Account Mapping.

**Tax Workpapers**

- Book-to-Tax Adjustments.
- Permanent Differences.
- Temporary Differences.
- Fixed Assets.
- Depreciation.
- Schedule M-1.

**Research and Review**

- Tax Rule Library.
- Tax Authorities.
- Review Center.
- Calculation History.

**Reporting**

- Workpaper Index.
- Export Center.

Only present modules as operational if they are connected to actual backend functionality.

Unimplemented modules should be omitted or clearly identified as planned.

### Engagement Overview

Display meaningful figures derived from actual application data, including where available:

- Net book income.
- Total positive adjustments.
- Total negative adjustments.
- Net permanent differences.
- Net temporary differences.
- Reconciled return-income measure.
- Mapping completion.
- Unresolved adjustments.
- Workpaper preparation progress.

Do not confuse net temporary differences of zero with the absence of underlying temporary differences.

### Trial Balance Workspace

Provide:

- File upload.
- Import instructions.
- Sample data downloads.
- Validation results.
- Searchable accounting tables.
- Debit and credit totals.
- Source information.
- Import history.

### Account Mapping Workspace

Provide:

- Original financial account.
- Assigned tax category.
- Mapping status.
- Mapping rationale.
- Filters for unmapped or unresolved accounts.
- Mapping completion summary.

### Adjustment Workspace

Provide:

- Adjustment identifier.
- Source account.
- Book amount.
- Tax amount.
- Signed difference.
- Permanent or temporary classification.
- Rule reference.
- Supporting facts.
- Calculation status.
- Review status.

### Schedule M-1 Workspace

Provide:

- Line-level reconciliation.
- Supporting subcategories.
- Reconciliation subtotals.
- Calculated final amount.
- Source-level drill-down.
- Unresolved item warnings.
- Calculation timestamp.
- Workpaper export action.

Ensure these pages support real workflows rather than displaying static representations.

---

## 26. API Design

Implement documented REST API endpoints appropriate to the current milestone.

Use an explicitly versioned API, such as `/api/v1/`.

Potential endpoint groups include:

- Companies.
- Tax engagements.
- Trial balance imports.
- Trial balance validation.
- Account mappings.
- Tax rules.
- Tax authorities.
- Adjustments.
- Reconciliations.
- Workpapers.
- Calculation history.
- Exports.

Provide:

- Typed request schemas.
- Typed response schemas.
- Input validation.
- Structured errors.
- Appropriate HTTP status codes.
- Pagination where useful.
- Consistent identifiers.
- Monetary values serialized without precision loss.
- API documentation.

Do not expose internal exception traces or sensitive configuration values to users.

Ensure frontend state reflects actual backend responses.

Provide a health endpoint and documented application startup checks.

---

## 27. Security and Data Integrity

Implement appropriate foundational security controls.

Include:

- Secure environment configuration.
- Input validation.
- File upload restrictions.
- File size limits.
- File type validation.
- Safe file handling.
- Resource limits for spreadsheet parsing.
- Protection against formula injection.
- Duplicate import detection.
- Source-file hashing.
- Database transaction integrity.
- Appropriate CORS configuration.
- Secure error handling.
- Access restrictions appropriate to the implemented environment.

When authentication is implemented:

- Use secure password hashing.
- Enforce authorization in backend services.
- Prevent cross-company access.
- Apply least-privilege permissions.
- Prevent authorization bypass through direct API requests.

Do not rely solely on hiding frontend navigation elements as an authorization mechanism.

Never commit:

- Credentials.
- API keys.
- Database passwords.
- Production connection strings.
- Private taxpayer records.
- Personal financial information.
- Sensitive environment files.

Provide `.env.example` containing safe configuration examples.

If authentication or company-level authorization is incomplete, explicitly restrict the application to local demonstration use and document the limitation.

Do not expose an unauthenticated application containing privileged workflows as production-ready software.

Document the threat model and planned security improvements.

---

## 28. LedgerLab and AuditLens Integration Architecture

Create a versioned trial balance exchange specification.

The initial data contract should identify:

- Schema version.
- Source system.
- Company identifier.
- Fiscal period.
- Currency.
- Accounting basis where relevant.
- Account identifier.
- Account number.
- Account description.
- Account classification.
- Debit balance.
- Credit balance.
- Source reference.
- Export timestamp.
- Optional provenance metadata.

Preserve exact monetary precision.

Document:

- Required fields.
- Optional fields.
- Validation rules.
- Compatibility expectations.
- Unsupported values.
- Example payloads.
- Versioning strategy.

TaxBridge must continue to support independent CSV and Excel imports.

Do not require a working LedgerLab deployment during Milestone 1.

Do not invent integration endpoints that have not been implemented.

Future integrations should allow:

- LedgerLab to provide accounting balances.
- AuditLens to provide relevant audit findings or reviewed financial data references.
- TaxBridge to prepare tax reconciliation workpapers.

Keep accounting, audit, and tax responsibilities clearly separated.

---

## 29. Automated Testing and Independent Verification

Create meaningful automated tests.

### Trial Balance Tests

Cover:

- Valid balanced trial balances.
- Invalid unbalanced trial balances.
- Duplicate accounts.
- Missing required columns.
- Empty imports.
- Invalid account classifications.
- Invalid monetary values.
- Nonfinite values.
- Unsupported precision.
- Invalid debit and credit combinations.
- Duplicate imports.
- Source-row traceability.
- CSV imports.
- XLSX imports.

### Accounting Calculation Tests

Cover:

- Debit and credit equality.
- Net book income calculation.
- Net book losses.
- Revenue and expense classifications.
- Gains and losses.
- Signed adjustment calculations.
- Permanent differences.
- Temporary differences.
- Zero adjustments.
- Negative adjustments.
- Duplicate adjustment prevention.
- Source allocation validation.
- Rounding.

### Tax Rule Tests

Cover:

- Verified supported scenarios.
- Required taxpayer facts.
- Missing information.
- Statutory exceptions where implemented.
- Unsupported rules.
- Unsupported tax years.
- Appropriate rule version selection.
- Rule eligibility.
- Historical calculation reproducibility.

### Schedule M-1 Tests

Cover:

- Correct line classifications.
- Federal income tax expense classification.
- Positive adjustments.
- Negative adjustments.
- Reconciliation subtotals.
- Final reconciliation amount.
- Missing mappings.
- Unresolved adjustments.
- Source-level traceability.
- Finalization restrictions.

### Database and API Tests

Cover:

- Database migrations.
- Company creation.
- Engagement creation.
- Trial balance persistence.
- Account mapping.
- Adjustment persistence.
- Reconciliation generation.
- Calculation snapshot preservation.
- Excel export generation.
- API validation.
- Appropriate access controls where implemented.

### Review and Security Tests

Where the relevant features are implemented, cover:

- Unauthorized access.
- Cross-company access.
- Self-approval restrictions.
- Review status transitions.
- Changes to approved workpapers.
- Invalid file uploads.
- Spreadsheet formula injection.

Use independently calculated expected results.

Do not calculate expected test values exclusively by invoking the function being tested.

Do not weaken correct tests, suppress failures, or replace integration tests with trivial mocks merely to produce a passing test suite.

Run applicable:

- Backend unit tests.
- Backend integration tests.
- Frontend tests.
- TypeScript type checking.
- Linting.
- Production frontend build.
- Database migration checks.
- End-to-end workflow checks where supported.

Report actual commands and actual outcomes.

Clearly identify any checks that could not be executed.

---

## 30. Continuous Integration

Create a GitHub Actions workflow appropriate to the implemented stack.

Include applicable:

- Backend dependency installation.
- Backend linting.
- Backend test execution.
- PostgreSQL integration testing.
- Migration checks.
- Frontend dependency installation.
- Frontend linting.
- TypeScript checks.
- Frontend tests.
- Production build verification.

Use reproducible configuration.

Avoid introducing CI steps that require unavailable secrets unless explicitly documented.

Do not claim CI passes until its actual execution has been verified.

---

## 31. Milestone 1 Implementation Scope

The immediate milestone must prioritize the following functional deliverables.

### Application Foundation

- Professional repository structure.
- FastAPI backend.
- React and TypeScript frontend.
- PostgreSQL database.
- SQLAlchemy models.
- Alembic migrations.
- Docker Compose development environment.
- Safe environment configuration.
- Project documentation.
- Continuous integration configuration.

### Accounting Foundation

- Company management.
- Tax engagement management.
- Synthetic corporate taxpayer.
- Complete balanced adjusted trial balance.
- CSV import.
- XLSX import.
- Validation.
- Source traceability.
- Account mapping.
- Net book income calculation.

### Corporate Tax Foundation

- Tax-year configuration.
- Tax authority registry.
- Versioned tax rule framework.
- A small collection of verified automated tax treatments where research access permits.
- Explicitly documented manual adjustments.
- Permanent and temporary classification.
- Signed adjustment calculations.
- Calculation history.
- Initial Schedule M-1 reconciliation for the supported scenario.
- Unresolved-item controls.

### Workpapers and Reporting

- Trial balance workpaper.
- Account mapping workpaper.
- Permanent difference workpaper.
- Temporary difference workpaper.
- Schedule M-1 workpaper.
- Tax authority references.
- Professional Excel export.

### Functional Frontend

- Engagement overview.
- Trial balance import.
- Account mapping.
- Adjustment workspace.
- Schedule M-1 reconciliation.
- Tax rule library.
- Workpaper export.

### Quality Assurance

- Independently calculated reference fixture.
- Automated accounting calculation tests.
- Tax calculation tests.
- Import validation tests.
- API tests.
- Relevant database tests.
- Frontend type checks.
- Documented limitations.

Do not prioritize a comprehensive automatic depreciation engine, full ASC 740 provision, advanced evidence collaboration, or production deployment over this foundation.

---

## 32. Milestone 1 Acceptance Criteria

Milestone 1 is successful when a user can:

1. Start the application using documented instructions.
2. Open a fictional corporate tax engagement.
3. Inspect the taxpayer assumptions.
4. Download a sample adjusted trial balance.
5. Import valid accounting records.
6. Receive meaningful validation errors for invalid imports.
7. Inspect source accounting balances.
8. Map financial accounts to tax categories.
9. Calculate net book income from imported balances.
10. Provide supporting taxpayer facts.
11. Enter documented adjustments or evaluate supported verified rules.
12. Distinguish permanent and temporary differences.
13. Inspect signed book-to-tax adjustments.
14. Generate a supported Schedule M-1 reconciliation.
15. Trace reconciliation amounts to underlying source records.
16. Inspect relevant tax rule documentation.
17. Identify unresolved calculations.
18. Export populated professional Excel workpapers.
19. Reproduce the documented independently calculated reference results.

The application must not report an unresolved or unsupported reconciliation as finalized.

All implemented pages must use real backend functionality.

Do not declare Milestone 1 complete if material acceptance criteria have not been demonstrated.

If necessary, report a partially completed milestone with a precise explanation of what remains.

---

## 33. Future Development Roadmap

### Milestone 2: Expanded Corporate Tax Rules and Reconciliation Intelligence

Implement:

- Expanded verified corporate tax rules.
- More sophisticated fact-dependent adjustments.
- Accrued expense timing differences.
- Bad debt adjustments.
- Prepaid expense treatments.
- Additional permanent and temporary differences.
- Tax-year-specific rule selection.
- Rule supersession management.
- Independent return-income computation where supported.
- Enhanced reconciliation validation.

### Milestone 3: Fixed Asset and Tax Depreciation Engine

Implement:

- Comprehensive fixed asset register.
- Book depreciation.
- Supported MACRS methods.
- Applicable conventions.
- Tax basis calculations.
- Section 179 eligibility and elections.
- Special depreciation allowance eligibility.
- Asset-level tax elections.
- Current-year differences.
- Cumulative temporary differences.
- Asset-level depreciation workpapers.
- Reversal schedules.
- Supported disposal scenarios.

Every implemented depreciation treatment must be researched, documented, and independently tested.

### Milestone 4: Professional Tax Workpapers, Evidence and Review

Implement:

- Authentication.
- Robust role-based permissions.
- Preparer and reviewer separation.
- Evidence document management.
- Reviewer assignments.
- Workpaper comments.
- Open issue tracking.
- Approval workflows.
- Immutable approved versions.
- Review history.
- PDF exports.
- Comprehensive workpaper package generation.
- Engagement-level audit history.

### Milestone 5: Advanced Corporate Tax Accounting and ASC 740

Implement carefully scoped functionality for:

- Current income tax expense.
- Deferred tax assets.
- Deferred tax liabilities.
- Temporary difference rollforwards.
- Expected reversal schedules.
- Enacted tax rate configuration.
- Valuation allowance concepts.
- Effective tax rate reconciliation.
- Net operating loss carryforwards.
- Tax provision workpapers.
- Reconciliation between tax provision and return-related calculations.

Treat financial reporting tax provisions and federal income tax-return reconciliations as distinct but related processes.

Do not represent a basic Schedule M-1 reconciliation as a complete ASC 740 provision.

Research applicable authoritative financial accounting guidance before implementing these features.

Clearly document the limits of simplified educational ASC 740 scenarios.

### Milestone 6: Enterprise Integration, Deployment and Portfolio Release

Implement:

- LedgerLab integration.
- Appropriate AuditLens integration.
- Shared synthetic accounting dataset.
- Versioned cross-application data contracts.
- Security hardening.
- Performance optimization.
- Comprehensive end-to-end testing.
- Secure deployment.
- Seeded demonstration environment.
- Professional portfolio case study.
- Product walkthrough.
- Architecture documentation.
- Final résumé descriptions.
- Technical interview preparation materials.

Do not describe future functionality as currently complete.

---

## 34. README and Professional Portfolio Standards

Create a professional README that accurately describes the application's current implementation.

Include:

- Product overview.
- Business problem.
- Tax accounting objectives.
- Implemented functionality.
- Supported tax scope.
- Application architecture.
- Technology stack.
- Database overview.
- Tax rule methodology.
- Financial calculation integrity.
- Synthetic dataset.
- Sample reconciliation.
- Installation instructions.
- Environment configuration.
- Database migration instructions.
- Application startup instructions.
- Testing commands.
- Example workflow.
- Screenshots where available.
- Known limitations.
- Development roadmap.
- Educational-use disclaimer.

Distinguish implemented features from planned features.

Do not fabricate:

- User counts.
- Commercial adoption.
- Financial savings.
- Performance improvements.
- Test coverage percentages.
- Tax accuracy certifications.
- Employer endorsements.
- Production usage.
- Successful integrations.
- Deployment status.

The repository should be suitable for examination by accounting professionals, corporate tax associates, tax technology consultants, software engineers, and technical recruiters.

---

## 35. Pull Request Requirements

Create a professional pull request targeting `main`.

The pull request description must include:

### Summary

Explain the business objective and implemented functionality.

### Accounting and Tax Methodology

Describe:

- Fictional taxpayer.
- Selected tax year.
- Accounting assumptions.
- Supported tax adjustments.
- Reconciliation methodology.
- Applicable tax authorities actually verified.
- Important limitations.

### Architecture

Describe:

- Backend components.
- Frontend components.
- Database changes.
- Calculation services.
- Data contracts.
- API endpoints.

### Financial Verification

Include:

- Sample net book income.
- Individual adjustment amounts.
- Permanent difference total.
- Temporary difference total.
- Reconciled return-income amount.
- Independent expected results.
- Reconciliation checks.

### Testing

Report:

- Commands executed.
- Actual test results.
- Actual build results.
- Actual type-checking results.
- Checks that could not be executed.

### Security and Data Integrity

Explain implemented controls and remaining security limitations.

### Known Limitations

Identify incomplete or unsupported functionality.

### Screenshots

Include actual screenshots where the environment permits.

Do not use fabricated screenshots or represent mockups as implemented functionality.

### Follow-Up Work

Identify specific tasks for the next milestone.

Do not merge the pull request automatically.

---

## 36. Final Implementation Report

After completing the available work, provide a structured report containing:

1. Repository and branch information.
2. Pull request link if successfully created.
3. Implementation summary.
4. Features completed.
5. Features partially implemented.
6. Features deferred.
7. Architecture decisions.
8. Files created or modified.
9. Database schema and migrations.
10. Fictional taxpayer assumptions.
11. Tax year selected.
12. Tax authorities actually reviewed.
13. Tax rules implemented.
14. Tax rules disabled or unsupported.
15. Sample adjusted trial balance results.
16. Independent calculation verification.
17. Sample Schedule M-1 reconciliation.
18. Workpaper export functionality.
19. Tests executed and actual results.
20. Frontend build and type-checking results.
21. Database migration results.
22. Security controls implemented.
23. Known limitations.
24. Environment or repository blockers.
25. Exact local startup instructions.
26. Instructions for manually verifying the completed workflow.
27. Recommended next development milestone.

Explain important accounting and tax principles sufficiently for me to understand and defend the implementation during professional interviews.

Do not provide only a generic summary of code changes.

---

## 37. Mandatory Implementation Principles

Throughout development:

- Financial correctness takes precedence over appearance.
- Verified tax treatment takes precedence over feature count.
- Professional judgment must not be replaced with unsupported assumptions.
- Every authoritative monetary calculation must be traceable.
- Every implemented tax rule must have documented authority.
- Missing information must remain visibly unresolved.
- Historical calculations must remain reproducible.
- Approved records must not be silently overwritten.
- Tests must use independent expected results.
- User interfaces must communicate with actual backend functionality.
- Documentation must reflect actual implementation status.
- Security limitations must be disclosed.
- Unsupported features must never be represented as completed.
- Existing valid repository work must be preserved.

Build TaxBridge as a substantive financial technology application that demonstrates both corporate tax accounting competence and disciplined software engineering.

---

## 38. Final Execution Instruction

Begin by inspecting the repository and its current implementation state.

Create the persistent product documentation and a concise implementation plan.

Then immediately proceed with implementation.

Start with:

1. Repository foundation.
2. Development environment.
3. Taxpayer and tax-year configuration.
4. Synthetic accounting dataset.
5. Exact monetary calculation utilities.
6. Trial balance ingestion and validation.
7. Account mapping.
8. Book income calculation.
9. Versioned adjustment framework.
10. Verified supported tax rules.
11. Schedule M-1 reconciliation.
12. Database persistence.
13. API endpoints.
14. Functional frontend.
15. Professional Excel exports.
16. Automated tests.
17. Documentation and pull request preparation.

Build and test the financial domain services before relying on frontend presentation.

Make reasonable, documented implementation decisions where necessary.

Do not stop after planning.

Do not wait for confirmation on routine engineering decisions.

If authoritative tax research is unavailable, continue implementing the accounting infrastructure and calculation framework while explicitly disabling unverified tax treatments.

If environmental restrictions prevent full completion, deliver the strongest functional, tested vertical slice possible and identify the remaining work.

Commit and push completed work where repository permissions permit.

Prepare a professional pull request for human review.

**Begin implementing TaxBridge now.**