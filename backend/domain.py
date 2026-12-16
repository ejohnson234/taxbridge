from decimal import Decimal as D
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints

from .ingest import BS, INCOME, money

Text = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=300, pattern=r"^[^\x00-\x1f]+$"
    ),
]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Profile(Input):
    name: Text
    reference: Text
    facts: Text
    year: Literal[2025] = 2025
    entity: Literal["Domestic C corporation"] = "Domestic C corporation"


class Change(Input):
    revision: int
    code: Text


class Mapping(Change):
    category: Text
    reason: Text


class Entry(Change):
    tax: Text
    kind: Literal["Permanent", "Temporary"]
    facts: Text
    basis: Text
    timing: Literal["N/A", "Origination", "Reversal"] = "N/A"
    reversal: Text | Literal[""] = ""


class Facts(Input):
    revision: int
    facts: Text


SCOPE = "Domestic standalone C corporation · US federal · Calendar 2025 · US GAAP · Accrual books and tax"
RULES = [
    {
        "id": f"US25-{i}",
        "name": name,
        "year": 2025,
        "version": 1,
        "status": "Disabled • pending research",
        "requires": facts,
        "authority": "Unverified",
        "verified": None,
        "url": "https://www.irs.gov/pub/irs-prior/" + file + "--2025.pdf",
    }
    for i, (name, facts, file) in enumerate(
        [
            (
                "Schedule M-1",
                "Filing eligibility, assets, receipts, M-3 status and line verification",
                "f1120",
            ),
            ("Federal tax", "Tax type and book provision", "i1120"),
            ("Meals", "Participants, purpose, exceptions and receipts", "i1120"),
            ("Depreciation", "Basis, service date, method and elections", "i1120"),
            ("Interest", "Issuer, instrument and exemptions", "i1120"),
            ("Penalty", "Payee, settlement and purpose", "i1120"),
        ],
        1,
    )
]


def adjust(row, entry):
    if row["category"] in ("Ordinary", "Balance sheet", ""):
        raise ValueError("Map an adjustment candidate first")
    if entry.kind == "Temporary":
        if entry.timing == "N/A" or not entry.reversal.strip():
            raise ValueError("Supply timing and reversal basis")
    elif entry.timing != "N/A" or entry.reversal:
        raise ValueError("Permanent items cannot have timing")
    income = row["class"] in INCOME
    book = (D(row["credit"]) - D(row["debit"])) * (1 if income else -1)
    tax = money(entry.tax)
    if book < 0:
        raise ValueError("Contra adjustments unsupported")
    delta = tax - book if income else book - tax
    return dict(
        entry.model_dump(),
        tax=str(tax),
        book=str(book),
        delta=str(delta),
        direction="Increase" if delta > 0 else "Decrease" if delta < 0 else "Zero",
        method="Tax − book" if income else "Book − tax",
        category=row["category"],
        row=row["row"],
        origin="Manual v1",
        status="Review required",
        evidence="Unverified",
    )


def calculate(rows, entries):
    zero = D("0.00")
    issues = []
    total = sum((D(r["debit"]) for r in rows), zero)
    credits = sum((D(r["credit"]) for r in rows), zero)
    if total != credits:
        raise ValueError("Unbalanced")
    if not any(r["class"] not in BS for r in rows):
        issues.append("Missing income statement")
    net = sum(
        (D(r["credit"]) - D(r["debit"]) for r in rows if r["class"] not in BS), zero
    )
    for r in rows:
        if not r["category"]:
            issues.append(r["code"] + " • Unmapped")
        elif (
            r["category"] not in ("Ordinary", "Balance sheet")
            and r["code"] not in entries
        ):
            issues.append(r["code"] + " • NEEDS_INFORMATION • " + r["category"])
    values = list(entries.values())

    def subtotal(predicate):
        return sum((D(a["delta"]) for a in values if predicate(a)), zero)

    plus = subtotal(lambda a: D(a["delta"]) > 0)
    minus = subtotal(lambda a: D(a["delta"]) < 0)
    perm = subtotal(lambda a: a["kind"] == "Permanent")
    temp = subtotal(lambda a: a["kind"] == "Temporary")
    if net + plus + minus != net + perm + temp:
        raise ValueError("Cross-foot failed")
    recognition_check(rows, entries, net + plus + minus)
    totals = {
        "debits": total,
        "credits": credits,
        "net": net,
        "positive": plus,
        "negative": minus,
        "permanent": perm,
        "temporary": temp,
        "bridge": net + plus + minus,
    }
    return {
        "totals": {k: str(v) for k, v in totals.items()},
        "issues": issues,
        "mapped": sum(bool(r["category"]) for r in rows),
        "status": "Needs information" if issues else "Review required",
        "limitations": [
            "Draft only • official M-1 lines and filing eligibility unverified",
            "Independent return calculation unavailable",
            "Manual assumptions and evidence require review. Approval disabled.",
        ],
    }


def recognition_check(rows, entries, bridge):
    """Rebuild the draft from recognized ledger amounts without summing adjustments."""
    seen = set()
    income = expenses = D("0.00")
    complete = False
    missing = False
    for row in rows:
        code = row["code"]
        if code in seen:
            raise ValueError("Duplicate source in recognition check")
        seen.add(code)
        kind = row["class"]
        category = row["category"]
        if not category:
            missing = True
        if kind in BS:
            if code in entries:
                raise ValueError("Allocation to balance sheet")
            continue
        complete = True
        is_income = kind in INCOME
        book = (D(row["credit"]) - D(row["debit"])) * (1 if is_income else -1)
        if code in entries:
            entry = entries[code]
            if (
                entry["code"] != code
                or entry["row"] != row["row"]
                or entry["category"] != category
                or category in ("", "Ordinary")
                or D(entry["book"]) != book
            ):
                raise ValueError("Allocation does not match source")
            recognized = money(entry["tax"])
            expected = recognized - book if is_income else book - recognized
            if D(entry["delta"]) != expected:
                raise ValueError("Incorrect signed adjustment")
        elif category == "Ordinary":
            recognized = book
        else:
            missing = True
            continue
        if is_income:
            income += recognized
        else:
            expenses += recognized
    if entries.keys() - seen:
        raise ValueError("Allocation without source")
    if missing or not complete:
        return None
    result = income - expenses
    if result != D(bridge):
        raise ValueError("Ledger recognition check failed")
    return {"income": str(income), "expenses": str(expenses), "result": str(result)}
