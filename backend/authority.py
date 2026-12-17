"""Narrow 2025 federal scenarios. IDs and predicates are part of the saved version."""

VERSION = "US-C-2025.1"
VERIFIED = "2026-12-17"
IRS = "https://www.irs.gov/pub/irs-prior/"
LAW = "https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf"

SCOPE_FACTS = {
    "accrual": "US GAAP and federal accrual, full calendar year, US operations only",
    "ordinary": "Regular taxable standalone C corporation, no special return, controlled group, partnership, exemption or voluntary M-3",
    "complete": "All accounts classified, all absent income and deduction lines confirmed zero, no capital transactions or charitable contributions",
    "costs": "Ordinary business items substantiated, currently recognized, no related parties, capitalization or other limits. COGS reconciled to inventory and Form 1125-A support",
    "interest": "Any line 18 amount is currently deductible with §163(j) and §265 reviewed. No interest incurred to carry exempt bonds",
    "active": "All business activity active, except line 5 investment interest. No compensation credits or deferred compensation",
    "nol": "No net operating loss deduction or carryover",
    "special": "No special deductions or Schedule C inclusions",
    "regimes": "No CAMT, BEAT, international, special taxes, credits or other regimes in scope. Compute regular §11 tax only",
    "assets": "Asset schedule complete. No older depreciable assets, disposals, listed property, carryovers or other §179 property",
    "timing": "All timing items identified. No prior differences except specifically supported opening charge-offs",
}
M1 = {
    "1": "Net income per books",
    "2": "Federal income tax per books",
    "3": "Excess capital losses",
    "4": "Taxable income absent from books",
    "5a": "Depreciation addback",
    "5b": "Charitable contributions",
    "5c": "Travel and entertainment",
    "5-other": "Other expense addbacks",
    "5": "Total expense addbacks",
    "6": "Lines 1 through 5",
    "7": "Excluded book income • tax-exempt interest",
    "8a": "Additional depreciation",
    "8b": "Charitable contributions",
    "8-other": "Other additional deductions",
    "8": "Total additional deductions",
    "9": "Lines 7 and 8",
    "10": "Income per return • Form 1120 line 28",
}
RETURN = {
    "1a": "Gross receipts",
    "1b": "Returns and allowances",
    "1c": "Net sales",
    "2": "Cost of goods sold",
    "3": "Gross profit",
}
RETURN.update(
    {
        str(i): name
        for i, name in enumerate(
            [
                "Dividends",
                "Taxable interest",
                "Gross rents",
                "Royalties",
                "Capital gains",
                "Form 4797 gains",
                "Other income",
                "Total income",
                "Officer compensation",
                "Salaries and wages",
                "Repairs",
                "Bad debts",
                "Rent",
                "Taxes and licenses",
                "Interest expense",
                "Charitable contributions",
                "Depreciation",
                "Depletion",
                "Advertising",
                "Pensions",
                "Employee benefits",
                "Energy efficient buildings",
                "Other deductions",
                "Total deductions",
                "Income before NOL and special deductions",
            ],
            4,
        )
    }
)
RETURN.update(
    {
        "29a": "NOL deduction",
        "29b": "Special deductions",
        "29c": "Combined deductions",
        "30": "Taxable income",
    }
)
F4562 = {
    "1": "Maximum",
    "2": "Eligible cost",
    "3": "Phaseout threshold",
    "4": "Reduction",
    "5": "Dollar limit",
    "6": "Elected cost • see register",
    "7": "Listed property",
    "8": "Total elected",
    "9": "Tentative deduction",
    "10": "Prior carryover",
    "11": "Business income limit",
    "12": "Section 179 deduction",
    "13": "Carryforward",
    "14": "Special allowance",
    "19b": "5-year GDS • HY",
    "19c": "7-year GDS • HY",
    "22": "Total to Form 1120 line 20",
}
LABELS = {
    "m1": M1,
    "return": RETURN,
    "4562": F4562,
    "tax": {
        "book": "Net book income",
        "provision": "Federal book tax expense",
        "pretax": "Pretax book income",
        "reconciled": "M-1 line 10",
        "taxable": "1120 line 30",
        "regular": "Schedule J line 1a • 21%",
        "variance": "M-1 line 10 less 1120 line 28",
    },
}


def rule(
    name,
    category,
    line,
    m1,
    authority,
    conditions,
    method,
    *,
    kind="Expense",
    forms=("i1120",),
):
    return {
        "name": name,
        "category": category,
        "line": line,
        "m1": m1,
        "authority": authority,
        "conditions": conditions,
        "method": method,
        "class": kind,
        "url": IRS + forms[0] + "--2025.pdf",
        "forms": list(forms),
    }


SPECIAL = {
    "federal": rule(
        "Federal income tax",
        "Federal tax",
        None,
        "2",
        "IRC §275(a)(1) • Reg. §§1.275-1, 1.164-2(a)",
        [
            "Current US federal income tax expense only, no state, foreign, deferred or uncertain components"
        ],
        "No deduction",
    ),
    "meal": rule(
        "Business meal",
        "Meals",
        "26",
        "5c",
        "IRC §274(k),(n) • Reg. §1.274-12",
        [
            "Ordinary substantiated client meal with employee present",
            "Not lavish, separately purchased, no entertainment",
            "No §274 exceptions, reimbursement, DOT or other special limit",
        ],
        "50% deductible",
    ),
    "entertainment": rule(
        "Entertainment",
        "Other difference",
        None,
        "5c",
        "IRC §274(a),(e) • Reg. §1.274-11",
        [
            "Client entertainment only, no separately stated food",
            "No §274(e) exception or compensation inclusion",
        ],
        "No deduction",
    ),
    "fine": rule(
        "Government fine",
        "Penalty",
        None,
        "5-other",
        "IRC §162(f) • Reg. §1.162-21",
        [
            "Punitive fine paid to US government for law violation under 2025 order",
            "No restitution, remediation, compliance, tax, interest or private suit exception",
        ],
        "No deduction",
    ),
    "municipal": rule(
        "Municipal interest",
        "Interest",
        None,
        "7",
        "IRC §§103,265 • Reg. §1.103-1",
        [
            "Registered US state or local general obligation bond, exemption documented",
            "No private activity, arbitrage, market discount, premium or related expenses",
        ],
        "Exclude interest • Schedule K item 9",
        kind="Revenue",
    ),
    "reserve": rule(
        "Trade debt reserve",
        "Other difference",
        "15",
        "5-other",
        "IRC §166 • Reg. §§1.166-1, 1.166-2",
        [
            "Nonbank trade receivable previously taxed, allowance estimate only",
            "No identified worthlessness, charge-off, opening reserve or special method",
        ],
        "Defer provision until supported worthlessness",
    ),
    "writeoff": rule(
        "Fully worthless trade debt",
        "Other difference",
        "15",
        "8-other",
        "IRC §166(a),(b) • Reg. §§1.166-1, 1.166-2",
        [
            "Opening fully reserved bona fide trade debt previously included in taxable sales",
            "Entire debt demonstrably worthless in 2025, charged against allowance, no recovery",
            "Nonbank, no security or related party, remaining tax basis equals opening difference",
        ],
        "Deduct documented remaining basis",
    ),
    "accrued": rule(
        "Unpaid property tax",
        "Accrual",
        "17",
        "5-other",
        "IRC §§164(a)(2),461(h) • Reg. §§1.164-3(c), 1.461-4(g)(6)",
        [
            "Fixed uncontested annual ad valorem business personal property tax, accrued and unpaid",
            "No recurring item exception, capitalization or special timing method",
        ],
        "Payment required for economic performance",
    ),
    "prepaid": rule(
        "Prepaid insurance",
        "Other difference",
        "26",
        "8-other",
        "IRC §§162,263,461 • Reg. §§1.263(a)-4(f), 1.461-4(g)(5)",
        [
            "Paid in December 2025 for January through December 2026 business property coverage",
            "No cash value, renewal right, refund, capitalization election or other indirect costs",
            "Established 12-month tax method, liability fixed, book expense begins in 2026",
        ],
        "Deduct premium paid under 12-month rule",
    ),
    "depreciation": rule(
        "New equipment",
        "Depreciation",
        "20",
        "5a / 8a",
        "IRC §§167,168,179 • PL 119-21 §§70301,70306 • Reg. §§1.168(d)-1, 1.168(k)-2, 1.179-2",
        [
            "New US business equipment purchased from unrelated seller, original use, no prior binding contract",
            "No ADS, listed, leased, used, self-constructed, floor-plan, tax-exempt use or other exception",
            "No other elections or basis adjustments. Elections documented by class and filed timely where required",
            "Full-month straight-line books, no residual, no cost recovery elsewhere",
        ],
        "§179 then bonus then 200% DB half-year GDS",
        forms=("i4562", "p946", "f4562"),
    ),
}
ORDINARY = {
    k: rule(
        RETURN[k],
        "Ordinary",
        k,
        None,
        "2025 Form 1120 p.1 • IRC §§61,162",
        [],
        "Confirmed book amount",
        kind="Revenue" if k in ("1a", "1b", "5", "10") else "Expense",
    )
    for k in (
        "1a",
        "1b",
        "2",
        "5",
        "10",
        "12",
        "13",
        "14",
        "16",
        "17",
        "18",
        "22",
        "26",
    )
}
RULES = {**ORDINARY, **SPECIAL}
META = {
    "filing": rule(
        "Filing assessment",
        None,
        None,
        None,
        "IRC §6012 • Reg. §1.6012-2",
        ["Domestic taxable C corporation", "Year-end assets and receipts"],
        "Schedule K question 13 and M-3 thresholds",
        forms=("i1120", "i1120sm3"),
    ),
    "bridge": rule(
        "Reconciliation",
        None,
        "28",
        "10",
        "2025 Form 1120 p.6 and instructions",
        ["Complete mapping and evidence"],
        "Line 6 less line 9",
        forms=("f1120", "i1120"),
    ),
    "regular": rule(
        "Regular tax",
        None,
        "30",
        None,
        "IRC §11(b) • Schedule J line 1a",
        ["Regular corporation with no special regimes"],
        "21% of positive taxable income",
    ),
}


# Statute baseline is the official 2024 edition, overlaid with 2025 amendments.
REFERENCES = {
    "federal": ("275", "275-1 164-2"),
    "meal": ("274", "274-12"),
    "entertainment": ("274", "274-11"),
    "fine": ("162", "162-21"),
    "municipal": ("103 265", "103-1"),
    "reserve": ("166", "166-1 166-2"),
    "writeoff": ("166", "166-1 166-2"),
    "accrued": ("164 461", "164-3 461-1 461-4"),
    "prepaid": ("162 263 461", "263(a)-4 461-4"),
    "depreciation": ("167 168 179", "168(d)-1 168(k)-2 179-1 179-2 179-4"),
    "filing": ("6012", "6012-2"),
    "regular": ("11", "11-1"),
    "bridge": ("", ""),
}


def links(key, forms):
    code, regs = REFERENCES.get(key, ("61 162", "162-1"))
    urls = [IRS + f + "--2025.pdf" for f in forms]
    urls.extend(
        f"https://www.govinfo.gov/link/uscode/26/{n}?year=2024" for n in code.split()
    )
    urls.extend(
        f"https://www.ecfr.gov/on/2025-12-31/title-26/section-1.{n}"
        for n in regs.split()
    )
    if key == "depreciation":
        urls.extend([LAW, "https://www.irs.gov/pub/irs-drop/n-26-11.pdf"])
    return urls


def library():
    return [
        dict(
            item,
            id=key,
            year=2025,
            verified=VERIFIED,
            links=links(key, item["forms"]),
            version=VERSION,
            status="Verified • limited scenario",
            requires=" / ".join(item["conditions"])
            or "Confirmed financial classification",
            jurisdiction="US federal",
            period="2025-01-01 through 2025-12-31",
        )
        for key, item in {**RULES, **META}.items()
    ]
