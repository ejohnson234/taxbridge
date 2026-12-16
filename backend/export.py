from decimal import Decimal
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .domain import recognition_check


def workbook(s, history):
    wb = Workbook()
    wb.remove(wb.active)
    p = s["profile"]
    t = s["totals"]

    def sheet(name, headers, records):
        ws = wb.create_sheet(name)
        ws.freeze_panes = "B5"
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape"
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToHeight = 0
        ws.print_title_rows = "1:4"
        ws.append([f"{name}   /   {p['name']} • {p['reference']} • {p['year']}"])
        ws.append(
            [f"DRAFT   /   {s['status']}   /   Run {s['revision']}   /   {s['time']}"]
        )
        ws.append([])
        ws.append(headers)
        for record in records:
            ws.append(list(record))
        for i in [1, 2]:
            ws.merge_cells(
                start_row=i, end_row=i, start_column=1, end_column=len(headers)
            )
        for i, h in enumerate(headers, 1):
            ws.column_dimensions[get_column_letter(i)].width = (
                55
                if h
                in [
                    "Notes",
                    "Detail",
                    "Facts",
                    "Reference",
                    "Source",
                    "Rationale",
                    "URL",
                    "Time",
                ]
                else 24
            )
        for row in ws:
            i = row[0].row
            ws.row_dimensions[i].height = 36 if i <= 4 else 54
            strong = i <= 4 or row[0].value == "Total"
            for cell in row:
                v = cell.value
                if isinstance(v, str):
                    cell.data_type = "s"
                numeric = isinstance(v, Decimal)
                if numeric:
                    cell.number_format = '#,##0.00;[Red](#,##0.00);"-"'
                    if len(v.as_tuple().digits) > 15:
                        cell.value = str(v)
                cell.alignment = Alignment(
                    vertical="center",
                    horizontal="right" if numeric else "left",
                    wrap_text=True,
                )
                cell.font = Font(
                    name="Calibri", bold=strong, color="FFFFFF" if strong else "17314A"
                )
                cell.fill = PatternFill(
                    "solid",
                    fgColor=("934912" if i == 2 else "125954")
                    if strong
                    else (
                        "FFF1CC"
                        if name.startswith("H-100")
                        else "EDF5F6"
                        if i % 2
                        else "FFFFFF"
                    ),
                )

    sheet(
        "A-100 Engagement",
        ["Field", "Detail"],
        [
            ("Scope", p["scope"]),
            ("Facts", p["facts"]),
            ("Method", s["method"]),
            ("Prepared by", s["actor"]),
            ("Review", "Pending"),
            ("Coverage", f"{s['mapped']} / {len(s['rows'])}"),
        ],
    )
    sheet(
        "B-100 Trial balance",
        ["Row", "Account", "Detail", "Class", "Debit", "Credit", "Source"],
        [
            (
                r["row"],
                r["code"],
                r["description"],
                r["class"],
                Decimal(r["debit"]),
                Decimal(r["credit"]),
                r["source"],
            )
            for r in s["rows"]
        ]
        + [("Total", "", "", "", Decimal(t["debits"]), Decimal(t["credits"]), "")],
    )
    sheet(
        "B-110 Validation",
        ["Control", "Detail"],
        [
            ("File", s["filename"]),
            ("SHA-256", s["digest"]),
            ("Import", s["batch"]),
            ("Debits less credits", Decimal(t["debits"]) - Decimal(t["credits"])),
        ],
    )
    sheet(
        "B-120 Mapping",
        ["Code", "Category", "Rationale", "Version"],
        [
            (r["code"], r["category"] or "Unmapped", r["reason"], r["version"])
            for r in s["rows"]
        ],
    )
    for ref, kind in [("C-110", "Permanent"), ("C-120", "Temporary")]:
        sheet(
            ref + " " + kind,
            [
                "Account",
                "Row",
                "Category",
                "Book",
                "Tax",
                "Adjustment",
                "Method",
                "Facts",
                "Rationale",
                "Timing",
                "Notes",
                "Origin",
                "Review",
            ],
            [
                (
                    a["code"],
                    a["row"],
                    a["category"],
                    Decimal(a["book"]),
                    Decimal(a["tax"]),
                    Decimal(a["delta"]),
                    a["method"],
                    a["facts"],
                    a["basis"],
                    a["timing"],
                    a["reversal"],
                    a["origin"],
                    a["status"],
                )
                for a in s["entries"].values()
                if a["kind"] == kind
            ]
            + [("Total", "", "", "", "", Decimal(t[kind.lower()]))],
        )
    check = recognition_check(s["rows"], s["entries"], t["bridge"])
    controls = (
        [
            ("Recognized income", Decimal(check["income"]), "Income and gains"),
            ("Recognized expenses", Decimal(check["expenses"]), "Expenses and losses"),
            (
                "Ledger check",
                Decimal(check["result"]),
                "Manual recognition only • no return calculation",
            ),
        ]
        if check
        else [("Ledger check", "Pending", "Resolve mapping and recognition inputs")]
    )
    sheet(
        "F-100 M-1 preparation",
        ["Measure", "USD", "Reference"],
        [
            (k, Decimal(t[k]), ref)
            for k, ref in [
                ("net", "B-100"),
                ("positive", "All increases"),
                ("negative", "All decreases"),
                ("permanent", "C-110"),
                ("temporary", "C-120"),
                ("bridge", "Net + permanent + temporary • draft only"),
            ]
        ]
        + [
            (
                "Check",
                Decimal(t["bridge"])
                - Decimal(t["net"])
                - Decimal(t["positive"])
                - Decimal(t["negative"]),
                "Cross-foot only, official form disabled",
            )
        ]
        + controls,
    )
    sheet(
        "G-100 Research",
        ["Rule", "Name", "Version", "Status", "URL"],
        [(r["id"], r["name"], r["version"], r["status"], r["url"]) for r in s["rules"]],
    )
    sheet(
        "H-100 Issues",
        ["Priority", "Notes"],
        [("Open", x) for x in s["issues"] + s["limitations"]],
    )
    sheet(
        "H-110 History",
        ["Run", "Detail", "Time", "Import"],
        [(i, e, d.isoformat(), b) for i, e, d, b in history],
    )
    buf = BytesIO()
    wb.save(buf)
    return buf.getvalue()
