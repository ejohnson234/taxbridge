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
                "Direct ledger recognition"
                if s.get("corporate")
                else "Manual recognition only • no return calculation",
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
                "Arithmetic cross-foot"
                if s.get("corporate")
                else "Cross-foot only, official form disabled",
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
    if c := s.get("corporate"):
        plan = c["plan"]
        sheet(
            "A-110 Eligibility",
            ["Field", "Detail"],
            list(plan["filing"].items())
            + list(c["assessment"].items())
            + [(k, c["scope"][k]) for k in plan["confirmations"]],
        )
        for key, title in [
            ("m1", "F-110 Schedule M-1"),
            ("return", "F-120 Form 1120"),
            ("4562", "D-110 Form 4562"),
            ("tax", "F-130 Regular tax"),
        ]:
            sheet(
                title,
                ["Line", "Detail", "USD"],
                [
                    (line, c["labels"][key][line], Decimal(c["schedules"][key][line]))
                    for line in c["order"][key]
                ],
            )
        sheet(
            "C-100 Recognition",
            [
                "Account",
                "Row",
                "Source",
                "Rule",
                "Book",
                "Recognized",
                "1120",
                "M-1",
                "Reference",
                "Facts",
            ],
            [
                (
                    r["code"],
                    r["row"],
                    r["source"],
                    r["rule"],
                    Decimal(r["book"]),
                    Decimal(r["recognized"]),
                    r["line"],
                    r["m1"],
                    r["authority"],
                    r["evidence"],
                )
                for r in c["records"]
            ],
        )
        sheet(
            "C-130 Timing",
            [
                "Account",
                "Source",
                "Opening",
                "Originated",
                "Reversed",
                "Closing",
                "Book carrying",
                "Tax basis",
                "Notes",
            ],
            [
                (
                    r["code"],
                    r["source"],
                    *[
                        Decimal(r[k])
                        for k in (
                            "opening",
                            "origination",
                            "reversal",
                            "closing",
                            "carrying",
                            "basis",
                        )
                    ],
                    r["expected"],
                )
                for r in c["roll"]
            ],
        )
        sheet(
            "D-100 Assets",
            [
                "ID",
                "Detail",
                "Class",
                "Source",
                "Acquired",
                "In service",
                "Cost",
                "Tax basis",
                "Use %",
                "Book years",
                "Recovery",
                "Method",
                "Bonus choice",
                "§179",
                "Bonus",
                "MACRS",
                "Book YTD and LTD",
                "Tax YTD and LTD",
                "Carrying",
                "Remaining",
                "Difference",
                "Cost account",
                "Accumulated account",
                "GDS rate",
            ],
            [
                (
                    a["identifier"],
                    a["description"],
                    a["property"],
                    a["code"],
                    a["acquired"],
                    a["service"],
                    Decimal(a["cost"]),
                    Decimal(a["basis"]),
                    Decimal(a["use"]),
                    a["life"],
                    a["period"],
                    a["method"],
                    a["bonus"],
                    *[
                        Decimal(a[k])
                        for k in (
                            "election",
                            "special",
                            "regular",
                            "book",
                            "tax",
                            "book_carrying",
                            "remaining",
                            "difference",
                        )
                    ],
                    a["cost_account"],
                    a["accumulated_account"],
                    a["rate"],
                )
                for a in c["assets"]
            ],
        )
        sheet(
            "G-120 Primary sources",
            ["Rule", "Version", "Verified", "URL"],
            [
                (r["id"], r["version"], r["verified"], url)
                for r in c["rules"]
                for url in r.get("links", [r["url"]])
            ],
        )
        sheet(
            "G-110 Authority details",
            ["ID", "Reference", "Method", "Verified", "Version", "URL"],
            [
                (
                    r["id"],
                    r["authority"],
                    r["method"],
                    r["verified"],
                    r["version"],
                    r["url"],
                )
                for r in c["rules"]
            ],
        )
        sheet(
            "A-120 Evidence",
            ["Account", "Rule", "Facts"],
            [
                (code, src["rule"], fact)
                for code, src in plan["sources"].items()
                for fact in [src["evidence"], *src["confirmed"]]
            ],
        )
    buf = BytesIO()
    wb.save(buf)
    return buf.getvalue()
