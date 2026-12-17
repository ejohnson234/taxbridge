import csv
import re
from decimal import Decimal
from io import BytesIO, StringIO
from zipfile import ZipFile

from defusedxml.ElementTree import iterparse
from openpyxl import load_workbook

LIMIT = 2_000_000
FIELDS = ["code", "description", "class", "debit", "credit", "category", "source"]
INCOME = {"Revenue", "Gain"}
COST = {"Expense", "Loss"}
BS = {"Asset", "Liability", "Equity"}
OPTIONS = [
    "Ordinary",
    "Meals",
    "Federal tax",
    "Depreciation",
    "Other difference",
    "Interest",
    "Penalty",
    "Accrual",
]


def categories(kind):
    if kind in BS:
        return ["Balance sheet"]
    if kind in INCOME:
        return ["Ordinary", "Interest", "Other difference", "Accrual"]
    return OPTIONS


def money(value):
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", value):
        raise ValueError(
            "Expected unsigned amount with at most 12 whole digits and two decimal places"
        )
    return Decimal(value).quantize(Decimal("0.01"))


def spreadsheet(data):
    with ZipFile(BytesIO(data)) as z:
        if (
            len(z.infolist()) > 100
            or sum(f.file_size for f in z.infolist()) > 10_000_000
        ):
            raise ValueError("Workbook exceeds expansion limit")
        # Recover numeric tokens before Excel readers convert them to binary floats.
        sheets = [
            n for n in z.namelist() if re.fullmatch(r"xl/worksheets/[^/]+\.xml", n)
        ]
        if len(sheets) != 1:
            raise ValueError("Expected a single data worksheet")
        tokens = {}
        with z.open(sheets[0]) as xml:
            for _, cell in iterparse(xml, events=("end",)):
                if not cell.tag.endswith("}c"):
                    continue
                address = cell.get("r", "")
                if (
                    not re.fullmatch("[A-G][1-9][0-9]{0,3}", address)
                    or address in tokens
                    or len(tokens) >= 14007
                ):
                    raise ValueError("Invalid or duplicate worksheet cell")
                tokens[address] = (
                    cell.findtext("{*}v") if cell.get("t", "n") == "n" else None
                )
                cell.clear()
    wb = load_workbook(BytesIO(data), read_only=True, keep_links=False)
    try:
        if len(wb.sheetnames) != 1:
            raise ValueError("Use one worksheet")
        sheet = wb.active
        sheet.reset_dimensions()
        for i, row in enumerate(sheet.rows, 1):
            if len(row) > 7 or any(c.data_type in ("f", "e") for c in row):
                raise ValueError(f"Row {i}: unexpected columns, formula or Excel error")
            yield [
                ""
                if c.value is None
                else tokens[c.coordinate]
                if c.data_type == "n"
                else str(c.value)
                for c in row
            ]
    finally:
        wb.close()


def parse(name, data):
    if len(data) > LIMIT:
        raise ValueError("Upload exceeds 2 MB")
    suffix = name.lower().split(".")[-1]
    try:
        if suffix == "xlsx":
            stream = spreadsheet(data)
        elif suffix == "csv":
            stream = csv.reader(StringIO(data.decode("utf-8-sig")), strict=True)
        else:
            raise ValueError("Upload CSV or XLSX")
        header = next(stream, [])
        if header not in (FIELDS, FIELDS[:5] + ["source"]):
            raise ValueError("Expected columns: " + ", ".join(FIELDS))
        seen = set()
        rows = []
        for i, values in enumerate(stream, 2):
            if i > 2001:
                raise ValueError("Limit 2000 accounts")
            if len(values) != len(header):
                raise ValueError(f"Row {i}: missing or extra fields")
            item = {k: v.strip() for k, v in zip(header, values)}
            item.setdefault("category", "")
            try:
                for k, v in item.items():
                    if (
                        (not v and k != "category")
                        or len(v) > 160
                        or re.search(r"[\x00-\x1f]", v)
                    ):
                        raise ValueError("Missing or invalid " + k)
                code = item["code"].casefold()
                if code in seen:
                    raise ValueError("Duplicate account " + code)
                seen.add(code)
                kind = item["class"]
                if kind not in BS | INCOME | COST:
                    raise ValueError("Unsupported classification")
                if item["category"] and item["category"] not in categories(kind):
                    raise ValueError("Incompatible category")
                d, c = map(money, [item["debit"], item["credit"]])
                if d and c:
                    raise ValueError("Both sides populated")
                rows.append(
                    dict(
                        item,
                        row=i,
                        debit=str(d),
                        credit=str(c),
                        options=categories(kind),
                        reason="Source classification" if item["category"] else "",
                        version=1,
                    )
                )
            except ValueError as e:
                raise ValueError(f"Row {i}: {e}") from e
    except ValueError:
        raise
    except Exception as e:
        raise ValueError("Malformed CSV or workbook") from e
    if not rows:
        raise ValueError("No accounts")
    if sum(Decimal(r["debit"]) - Decimal(r["credit"]) for r in rows):
        raise ValueError("Debits and credits do not balance")
    return rows
