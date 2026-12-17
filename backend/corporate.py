"""2025 limited-scope C corporation workpapers. No filing or liability determination."""

from datetime import date
from decimal import ROUND_HALF_UP
from decimal import Decimal as D
from typing import Literal

from pydantic import Field, StrictBool

from .authority import F4562, LABELS, M1, RETURN, RULES, SCOPE_FACTS, VERSION, library
from .domain import Entry, Input, Text, adjust, calculate
from .ingest import BS, money

ZERO = D("0.00")


def cents(n):
    return n.quantize(D("0.01"), rounding=ROUND_HALF_UP)


def amounts(values):
    return {k: str(v) for k, v in values.items()}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


class Filing(Input):
    year: int
    entity: Text
    period: Text
    consolidated: StrictBool
    exempt: StrictBool
    special_return: StrictBool
    voluntary_m3: StrictBool
    question13: StrictBool
    assets: Text
    receipts: Text


def assess(f: Filing):
    assets, receipts = money(f.assets), money(f.receipts)
    reason = []
    if f.year != 2025 or f.period != "Calendar":
        reason.append("Only full calendar 2025 supported")
    if f.entity != "Domestic C corporation":
        reason.append("Entity requires a different classification review")
    if f.exempt:
        reason.append("Exempt organization • determine separate filing obligations")
    if f.consolidated:
        reason.append("Consolidated filing and group assets require separate review")
    if f.special_return:
        reason.append("Special federal return outside scope")
    if reason:
        return {"supported": False, "schedule": "Review", "reason": " • ".join(reason)}
    if assets >= 10000000 or f.voluntary_m3:
        method = "M-3 mandatory" if assets >= 10000000 else "Voluntary M-3"
        return {
            "supported": False,
            "schedule": "M-3",
            "reason": method
            + (
                " • Part I plus M-1 alternative available, not modeled"
                if assets < 50000000
                else " • full M-3 required"
            ),
        }
    small = assets < 250000 and receipts < 250000
    if f.question13 != small:
        return {
            "supported": False,
            "schedule": "Review",
            "reason": "Schedule K question 13 conflicts with receipts and assets",
        }
    if small:
        return {
            "supported": False,
            "schedule": "Exempt from M-1",
            "reason": "Form 1120 required. Both measures below $250,000 and question 13 Yes. L, M-1 and M-2 not required.",
        }
    return {
        "supported": True,
        "schedule": "M-1",
        "reason": "Form 1120 required • below $10 million assets, no small-filer exception or M-3 election",
    }


class Asset(Input):
    identifier: Text
    description: Text
    cost_account: Text
    accumulated_account: Text
    acquired: date
    service: date
    cost: Text
    basis: Text
    use: Text
    life: int = Field(strict=True, ge=1, le=50)
    property: Literal["Computer", "Office furniture"]
    bonus: Literal["100%", "40% transition", "Elect out"]
    election: Text


class Source(Input):
    rule: Text
    confirmed: list[Text]
    evidence: Text
    related: Text | None = None
    opening: Text | None = None
    reversal: Text | None = None
    assets: list[Asset] = Field(default_factory=list, max_length=100)


class Plan(Input):
    filing: Filing
    confirmations: list[Text]
    sources: dict[str, Source]


class Submission(Input):
    revision: int
    plan: Plan


def asset_schedule(a: Asset):
    require(
        date(2025, 1, 20) <= a.acquired <= a.service <= date(2025, 9, 30),
        "Only post-Jan 19 purchases in service through September 2025. Q4 requires convention review",
    )
    cost, basis, elected = map(money, (a.cost, a.basis, a.election))
    require(
        cost == basis and cost > 0 and money(a.use) == 100,
        "Only equal positive cost and basis with 100% business use",
    )
    require(elected <= basis, "§179 election exceeds basis")
    period, rate = (5, D(".20")) if a.property == "Computer" else (7, D(".1429"))
    percent = {"100%": D(1), "40% transition": D(".40"), "Elect out": D(0)}[a.bonus]
    special = cents((basis - elected) * percent)
    regular = cents((basis - elected - special) * rate)
    book = cents(cost * (13 - a.service.month) / (12 * a.life))
    tax = elected + special + regular
    return dict(
        a.model_dump(mode="json"),
        period=period,
        method="GDS 200% DB / HY",
        rate=str(rate),
        book=str(book),
        special=str(special),
        regular=str(regular),
        tax=str(tax),
        book_carrying=str(cost - book),
        remaining=str(basis - tax),
        difference=str(book - tax),
    )


def line_values(labels):
    return dict.fromkeys(labels, ZERO)


def form1120(records):
    # Use only recognized income and deduction lines, never the bridge or its totals.
    page = line_values(RETURN)
    for r in records:
        if r["line"]:
            page[r["line"]] += D(r["recognized"])
    page["1c"] = page["1a"] - page["1b"]
    require(page["1c"] >= 0, "Returns exceed gross receipts")
    page["3"] = page["1c"] - page["2"]
    page["11"] = sum((page[str(i)] for i in range(3, 11)), ZERO)
    page["27"] = sum((page[str(i)] for i in range(12, 27)), ZERO)
    page["28"] = page["11"] - page["27"]
    page["29c"] = page["29a"] + page["29b"]
    page["30"] = page["28"] - page["29c"]
    return page


def schedule_m1(book, entries):
    m = line_values(M1)
    m["1"] = book
    for a in entries.values():
        line = a["m1"]
        m[line] += D(a["delta"]) * (-1 if line.startswith(("7", "8")) else 1)
    for n in ("5", "8"):
        m[n] = sum((v for k, v in m.items() if k.startswith(n) and k != n), ZERO)
    m["6"] = sum(m[str(i)] for i in range(1, 6))
    m["9"] = m["7"] + m["8"]
    m["10"] = m["6"] - m["9"]
    return m


def reconcile(m, page):
    require(
        m["10"] == page["28"], "Schedule M-1 line 10 differs from Form 1120 line 28"
    )
    return cents(max(ZERO, page["30"]) * D(".21"))


def form4562(assets, page):
    f = line_values(F4562)
    f["1"] = D("2500000.00")
    f["3"] = D("4000000.00")
    elections = {}
    for a in assets:
        require(
            elections.setdefault(a["period"], a["bonus"]) == a["bonus"],
            "Inconsistent bonus elections within class",
        )
        f["2"] += D(a["cost"])
        f["6"] += D(a["election"])
        f["14"] += D(a["special"])
        f["19b" if a["period"] == 5 else "19c"] += D(a["regular"])
    require(
        "40% transition" not in elections.values() or len(set(elections.values())) == 1,
        "Transition election must be consistent across qualifying classes",
    )
    f["4"] = max(ZERO, f["2"] - f["3"])
    f["5"] = max(ZERO, f["1"] - f["4"])
    f["8"] = f["6"]
    f["9"] = min(f["5"], f["8"])
    require(f["9"] == f["8"], "Election exceeds §179 dollar limit")
    f["11"] = min(f["5"], max(ZERO, page["28"] + f["9"] - page["5"]))
    f["12"] = min(f["9"], f["11"])
    f["13"] = f["9"] - f["12"]
    require(
        not f["13"], "§179 carryforward required. Review business income and election"
    )
    f["22"] = f["12"] + f["14"] + f["19b"] + f["19c"]
    require(f["22"] == page["20"], "Form 4562 does not agree to line 20")
    return f


def balance(row):
    return D(row["debit"]) - D(row["credit"])


def evaluate(rows, plan: Plan, revision):
    filing = assess(plan.filing)
    require(filing["supported"], filing["reason"])
    missing = SCOPE_FACTS.keys() - set(plan.confirmations)
    require(not missing, "Required facts: " + ", ".join(sorted(missing)))
    require(set(plan.confirmations) == SCOPE_FACTS.keys(), "Unknown scope confirmation")
    by_code = {r["code"]: r for r in rows}
    require(
        len(rows) == len(by_code) and all(r["category"] for r in rows),
        "Duplicate or unmapped sources",
    )
    require(
        {r["code"] for r in rows if r["class"] not in BS} == plan.sources.keys(),
        "Classify every income statement account exactly once",
    )
    total_assets = sum((balance(r) for r in rows if r["class"] == "Asset"), ZERO)
    require(
        total_assets == money(plan.filing.assets),
        "Year-end assets disagree with trial balance",
    )
    records, roll, assets = [], [], []
    entries = {}
    used = set()
    ids = set()

    def linked(code, kind):
        require(
            code in by_code and code not in used and by_code[code]["class"] == kind,
            f"Missing, incompatible or reused {kind} support {code}",
        )
        used.add(code)
        return balance(by_code[code])

    for code, src in plan.sources.items():
        row = by_code[code]
        key = src.rule
        require(key in RULES, f"{code}: unsupported rule")
        rule = RULES[key]
        require(
            row["class"] == rule["class"] and row["category"] == rule["category"],
            f"{code}: mapping must be {rule['class']} / {rule['category']}",
        )
        require(
            set(src.confirmed) == set(rule["conditions"]),
            f"{code}: incomplete facts or exception requires review",
        )
        book = balance(row) * (-1 if row["class"] == "Revenue" and key != "1b" else 1)
        require(book >= 0, f"{code}: contra amount unsupported")
        require(
            bool(src.assets) == (key == "depreciation"),
            f"{code}: asset detail mismatch",
        )
        require(
            (src.related is not None) == (key in ("prepaid", "accrued", "reserve")),
            f"{code}: check related balance account",
        )
        require(
            (src.opening is not None) == (key == "writeoff"),
            f"{code}: unsupported opening difference",
        )
        tax = book
        m1 = rule["m1"]
        opening = carrying = basis = ZERO
        temporary = key in ("prepaid", "reserve", "writeoff", "accrued", "depreciation")
        if key == "meal":
            tax = cents(book * D(".50"))
        elif key in ("federal", "entertainment", "fine", "municipal"):
            tax = ZERO
        elif key == "reserve":
            require(
                -linked(src.related, "Asset") == book, "Reserve must tie to allowance"
            )
            tax = ZERO
            carrying = -book
        elif key == "accrued":
            require(
                -linked(src.related, "Liability") == book,
                "Unpaid tax must tie to accrual",
            )
            tax = ZERO
            carrying = book
        elif key == "writeoff":
            opening = money(src.opening)
            require(
                book == 0 and opening > 0,
                "Charge-off requires zero book expense and positive opening reserve",
            )
            tax = opening
        elif key == "prepaid":
            carrying = linked(src.related, "Asset")
            require(
                book == 0 and carrying > 0,
                "Prepaid premium requires zero current book expense and positive asset",
            )
            tax = carrying
        elif key == "depreciation":
            tax = book_charge = ZERO
            directions = set()
            for asset in src.assets:
                require(asset.identifier not in ids, "Duplicate asset identifier")
                ids.add(asset.identifier)
                a = asset_schedule(asset)
                require(
                    linked(asset.cost_account, "Asset") == D(a["cost"])
                    and -linked(asset.accumulated_account, "Asset") == D(a["book"]),
                    "Cost or accumulated depreciation disagrees with ledger",
                )
                book_charge += D(a["book"])
                tax += D(a["tax"])
                carrying += D(a["book_carrying"])
                basis += D(a["remaining"])
                if D(a["difference"]):
                    directions.add(D(a["difference"]) > 0)
                require(
                    len(directions) <= 1,
                    "Use separate depreciation accounts for opposite adjustment directions",
                )
                assets.append(dict(a, code=code))
                roll.append(
                    {
                        "code": code,
                        "source": row["source"] + " / " + asset.identifier,
                        "opening": str(ZERO),
                        "origination": a["difference"],
                        "reversal": str(ZERO),
                        "closing": a["difference"],
                        "carrying": a["book_carrying"],
                        "basis": a["remaining"],
                        "expected": src.reversal,
                    }
                )
            require(
                book_charge == book, "Book depreciation disagrees with asset schedule"
            )
            m1 = "5a" if book >= tax else "8a"

        if m1:
            require(
                not temporary or src.reversal, f"{code}: document expected reversal"
            )
            timing = (
                ("Reversal" if key == "writeoff" else "Origination")
                if temporary
                else "N/A"
            )
            entry = adjust(
                row,
                Entry(
                    revision=revision,
                    code=code,
                    tax=str(tax),
                    facts=src.evidence,
                    basis=rule["method"],
                    kind="Temporary" if temporary else "Permanent",
                    timing=timing,
                    reversal=src.reversal or "",
                ),
            )
            entry.update(
                origin=VERSION,
                rule=key,
                m1=m1,
                authority=rule["authority"],
                evidence="Preparer attested",
            )
            entries[code] = entry
            if temporary and key != "depreciation":
                delta = D(entry["delta"])
                roll.append(
                    {
                        "code": code,
                        "source": row["source"],
                        "opening": str(opening),
                        "origination": str(delta if timing == "Origination" else ZERO),
                        "reversal": str(delta if timing == "Reversal" else ZERO),
                        "closing": str(opening + delta),
                        "carrying": str(carrying),
                        "basis": str(basis),
                        "expected": src.reversal,
                    }
                )
        records.append(
            {
                "code": code,
                "row": row["row"],
                "source": row["source"],
                "rule": key,
                "book": str(book),
                "recognized": str(tax),
                "line": rule["line"],
                "m1": m1,
                "authority": rule["authority"],
                "evidence": src.evidence,
            }
        )

    page = form1120(records)
    receipts = page["1a"] + sum(page[str(i)] for i in range(4, 11))
    require(
        receipts == money(plan.filing.receipts),
        "Total receipts disagree with line 1a plus lines 4–10",
    )
    book_calc = calculate(rows, entries)
    require(not book_calc["issues"], "Unresolved ledger issues")
    require(
        sum((D(a["closing"]) - D(a["opening"]) for a in roll), ZERO)
        == D(book_calc["totals"]["temporary"]),
        "Temporary difference rollforward mismatch",
    )
    net = D(book_calc["totals"]["net"])
    m = schedule_m1(net, entries)
    require(m["10"] == D(book_calc["totals"]["bridge"]), "Bridge mismatch")
    dep = form4562(assets, page)
    regular = reconcile(m, page)
    tax = {
        "book": net,
        "provision": m["2"],
        "pretax": net + m["2"],
        "reconciled": m["10"],
        "taxable": page["30"],
        "regular": regular,
        "variance": m["10"] - page["28"],
    }
    return entries, {
        "version": VERSION,
        "plan": plan.model_dump(mode="json"),
        "assessment": filing,
        "records": records,
        "roll": roll,
        "assets": assets,
        "labels": LABELS,
        "order": {k: list(v) for k, v in LABELS.items()},
        "scope": SCOPE_FACTS,
        "schedules": {
            "m1": amounts(m),
            "return": amounts(page),
            "4562": amounts(dep),
            "tax": amounts(tax),
        },
        "rules": library(),
    }
