# TAXBRIDGE — CORPORATE TAX ENGINE COMPLETION

## Mandatory Correction to Milestone 1 Scope

The current implementation successfully establishes an accounting reconciliation and workpaper foundation. However, this does not satisfy the central objective of TaxBridge.

TaxBridge is intended to be a sophisticated, functional U.S. federal corporate income tax engine, not merely an accounting application that accepts manually supplied tax adjustments.

The accounting foundation is an intermediate development achievement, not the completed first milestone.

Continue development in `ejohnson234/taxbridge` on the existing `feat/taxbridge-foundation` branch and update pull request #1.

Preserve all existing validated accounting functionality, database migrations, calculation history, frontend functionality, Excel exports, and passing automated checks.

## 1. Authoritative Tax Research

Resolve the existing research access limitation.

Use authoritative tax-year-specific sources, including:

- 2025 Form 1120.
- 2025 Form 1120 instructions.
- Applicable Schedule M-1 and M-3 instructions.
- Internal Revenue Code.
- Treasury Regulations.
- 2025 IRS Publication 946.
- Applicable 2025 Form 4562 and instructions.
- Relevant enacted legislative changes affecting the 2025 tax year.

Research sources:

- https://www.irs.gov/instructions/i1120
- https://www.irs.gov/pub/irs-prior/f1120--2025.pdf
- https://www.irs.gov/publications/p946
- https://www.irs.gov/instructions/i4562
- https://uscode.house.gov/
- https://www.ecfr.gov/current/title-26

Maintain a persistent research register documenting applicable statutory provisions, effective dates, taxpayer eligibility, exceptions, calculation methods, source URLs, verification dates, and rule versions.

If external research remains inaccessible, identify precisely which documents must be provided manually. Do not abandon corporate tax implementation or substitute another generic accounting demonstration.

Never activate an unverified tax rule.

## 2. Automated Corporate Tax Rules Engine

Implement actual executable, deterministic tax rules for a clearly defined 2025 domestic C corporation.

Prioritize researched and supported scenarios involving:

- Federal income tax expense under IRC Section 275.
- Business meals under IRC Section 274.
- Entertainment expense limitations.
- Government fines and penalties under IRC Section 162(f).
- Qualifying tax-exempt interest under IRC Section 103.
- Bad debt treatment under IRC Section 166.
- Accrued expense recognition under IRC Section 461.
- Prepaid expense timing.
- Depreciation under IRC Sections 167 and 168.

Each rule must evaluate required taxpayer facts, applicability, statutory exceptions, and supporting information.

The user must be able to enter relevant financial amounts and taxpayer facts, after which the backend calculates the supported tax recognition amount and book-to-tax adjustment automatically.

Do not require users to calculate their own tax adjustments for every supported scenario.

Retain manual adjustments for legitimate professional judgment and unsupported scenarios, but distinguish them clearly from automated research-backed treatments.

## 3. Corporate Filing Eligibility Engine

Implement a taxpayer eligibility assessment that evaluates:

- Domestic corporate entity classification.
- Supported accounting period.
- Supported tax year.
- Total receipts.
- Year-end total assets.
- Consolidated return status.
- Schedule M-1 applicability.
- Schedule M-3 requirements.
- Relevant filing exemptions.

Do not silently apply Schedule M-1 to every corporate taxpayer.

Unsupported entities and filing scenarios must produce explicit explanations.

## 4. Official Schedule M-1 Engine

Replace the preliminary draft bridge with a verified Schedule M-1 calculation workflow for supported scenarios.

Implement:

- All applicable Schedule M-1 lines.
- Explicit line-level classifications.
- Applicable depreciation subcategories.
- Federal income tax expense classification.
- Required reconciliation subtotals.
- Permanent and temporary difference classifications.
- Source-account drill-down.
- Tax authority references.
- Validation and unresolved-item controls.

Ensure Schedule M-1 line 10 reconciles to the appropriate Form 1120 income measure for the selected tax year.

Do not incorrectly identify this amount as final taxable income.

## 5. Independent Form 1120 Corporate Income Computation

Implement an independent return-income calculation pathway.

Calculate the applicable supported Form 1120 income and deduction lines directly from tax-recognized financial records and supporting schedules.

Support appropriate categories including:

- Gross receipts.
- Returns and allowances where applicable.
- Cost of goods sold.
- Gross profit.
- Interest income.
- Other supported income.
- Compensation.
- Salaries and wages.
- Rent.
- Taxes and licenses.
- Interest deductions where supported.
- Depreciation.
- Other supported deductions.
- Total income.
- Total deductions.
- Income before net operating loss and special deductions.

Where appropriate, support Form 1120 line 28, applicable deductions on line 29, and taxable income on line 30.

If particular deductions are unsupported, require facts establishing their absence before treating them as zero.

The Form 1120 computation must not simply copy the Schedule M-1 result.

Create an explicit reconciliation control comparing both independently constructed calculation pathways.

Document shared assumptions and limitations.

## 6. Federal Corporate Income Tax Computation

Implement the regular federal corporate income tax calculation under the applicable provisions of IRC Section 11 for supported taxpayers.

Distinguish:

- Net income per books.
- Pretax book income.
- Schedule M-1 reconciled income.
- Taxable income.
- Regular federal corporate income tax.
- Book income tax expense.
- Additional taxes and credits where supported.
- Total tax liability where sufficient information exists.

Do not represent regular corporate income tax as comprehensive final liability where other relevant components have not been evaluated.

Document unsupported provisions such as corporate alternative minimum tax, complex credits, and other special tax regimes.

Provide explicit scope eligibility controls.

## 7. Fixed Asset and Depreciation Engine

Implement a functional initial depreciation engine rather than relying exclusively on manually entered tax depreciation totals.

Support:

- Asset register.
- Acquisition dates.
- Placed-in-service dates.
- Book cost.
- Tax basis.
- Business-use percentage.
- Book useful life.
- Book depreciation.
- Supported MACRS property classifications.
- Applicable recovery periods.
- Supported depreciation methods and conventions.
- Special depreciation eligibility.
- Section 179 eligibility and elections.
- Current-year book-to-tax depreciation differences.
- Accumulated depreciation.
- Remaining adjusted tax basis.
- Temporary difference origination and reversal.

Implement narrowly scoped, independently verified asset scenarios first.

Account for the applicable 2025 legislative changes affecting depreciation.

Do not assume that all assets qualify for identical treatment.

Do not invent elections, acquisition facts, or eligibility assumptions.

Require explicit information where legally necessary.

Generate supporting depreciation workpapers and a Form 4562-aligned calculation schedule for supported scenarios.

## 8. Temporary Difference Intelligence

Maintain separate records for individual temporary differences.

Support:

- Opening temporary difference.
- Current-year origination.
- Current-year reversal.
- Closing temporary difference.
- Related book carrying amount.
- Related tax basis.
- Expected reversal information.
- Source workpaper reference.

Preserve the architecture required for subsequent ASC 740 development.

Do not treat a net temporary difference of zero as evidence that no temporary differences exist.

## 9. Professional Corporate Tax Interface

Expand the existing TaxBridge interface into a functional corporate tax preparation workspace.

Provide working pages for:

- Engagement overview.
- Taxpayer eligibility.
- Trial balance.
- Account mapping.
- Taxpayer facts.
- Automated tax adjustments.
- Permanent differences.
- Temporary differences.
- Fixed assets.
- Depreciation.
- Schedule M-1.
- Form 1120 computation.
- Federal corporate tax computation.
- Tax authority library.
- Calculation history.
- Workpaper exports.

Retain the existing professional teal design system.

All monetary figures must originate from the backend.

Allow users to inspect calculation steps, statutory references, supporting facts, and unresolved issues.

Do not create decorative placeholders and describe them as implemented functionality.

## 10. Professional Workpaper Exports

Expand the existing Excel workpaper package to include actual research-backed:

- Taxpayer eligibility assessment.
- Automated adjustment calculations.
- Permanent difference schedules.
- Temporary difference rollforwards.
- Fixed asset register.
- Depreciation schedules.
- Schedule M-1 reconciliation.
- Form 1120 computation.
- Federal corporate income tax calculation.
- Tax authority index.
- Independent reconciliation controls.
- Open tax issues.
- Calculation history.

Ensure exported values agree with the database and backend calculations.

## 11. Financial Verification and Testing

Preserve all 35 existing backend tests and established integration checks, except where legitimate changes require documented test updates.

Add independent tests for:

- Taxpayer eligibility.
- Supported statutory deduction limitations.
- Automated permanent differences.
- Automated temporary differences.
- Required taxpayer facts.
- Tax-year selection.
- Statutory exceptions.
- Depreciation calculations.
- Depreciation elections.
- Schedule M-1 line classification.
- Form 1120 income calculations.
- Corporate income tax calculations.
- Reconciliation between independently constructed calculation pathways.
- Historical calculation reproducibility.
- Invalid and unsupported scenarios.
- Excel workpaper accuracy.

Create independently calculated reference fixtures rather than deriving expected values from the calculation engine under test.

Do not force the existing $410,000 draft reconciliation to remain unchanged if authoritative research establishes that its assumptions or treatments require modification.

Document and explain any resulting differences.

Run backend tests, database migrations, frontend linting, TypeScript checks, production builds, browser workflows, and GitHub Actions.

Do not weaken assertions or disable controls to achieve passing checks.

## 12. Development Environment

Preserve:

- Frontend port 5173.
- Backend port 8000.
- Internal PostgreSQL port 5432.
- Existing Vite API proxy.
- Existing development startup configuration.

Resolve preview authorization issues where platform permissions permit.

Distinguish successful internal testing from verified external access.

## 13. Completion Requirements

The next acceptable TaxBridge release must demonstrate a complete supported corporate taxation workflow:

1. Create a corporate engagement.
2. Establish taxpayer eligibility.
3. Import and validate an adjusted trial balance.
4. Map accounts.
5. Calculate book income.
6. Enter supporting taxpayer facts.
7. Automatically evaluate supported federal tax rules.
8. Calculate book-to-tax differences.
9. Calculate supported book and tax depreciation.
10. Generate the applicable Schedule M-1 reconciliation.
11. Independently calculate supported Form 1120 income amounts.
12. Calculate regular federal corporate income tax.
13. Verify reconciliation integrity.
14. Export professional supporting workpapers.
15. Trace calculations to original financial records and applicable tax authorities.

Do not declare the corporate tax engine complete if its central tax calculations remain entirely manual.

Do not declare unsupported legal treatments verified.

If the implementation must be divided into reviewable stages, continue using the existing master specification and document precise remaining requirements.

## 14. GitHub Delivery

Continue using the existing foundation branch and pull request.

Commit and push validated changes.

Update the README with accurate implemented functionality, actual screenshots, accounting methodology, tax research, architectural diagrams, and limitations.

Report actual automated test results and CI outcomes.

Do not merge automatically.

Do not describe the current accounting-only foundation as the finished TaxBridge product.

## Final Instruction

The goal is a sophisticated corporate tax accounting and computation engine with real automated tax functionality, defensible statutory calculations, professional supporting workpapers, and independently verifiable results.

Preserve the existing foundation and proceed with implementing the actual corporate tax engine now.