from contextlib import contextmanager
from decimal import Decimal
from io import BytesIO
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from openpyxl import load_workbook
from sqlalchemy import text
from sqlalchemy.exc import DBAPIError

import api
from backend.db import root
from backend.domain import Entry, adjust, calculate, recognition_check
from backend.ingest import money, parse

sample = (root / "data/sample.csv").read_bytes()
prefix = "/api/v1/engagements"


@pytest.fixture
def client(monkeypatch):
    with api.engine.connect() as conn:
        tx = conn.begin()

        class Transaction:
            @contextmanager
            def begin(self):
                with conn.begin_nested():
                    yield conn

            connect = begin

        monkeypatch.setattr(api, "engine", Transaction())
        with TestClient(api.app) as client:
            yield client, conn
        tx.rollback()


@pytest.mark.parametrize("ext", ["csv", "xlsx"])
def test_independent(ext):
    rows = parse("sample." + ext, (root / f"data/sample.{ext}").read_bytes())
    s = calculate(rows, {})
    assert s["totals"]["net"] == "360000.00"
    assert s["totals"]["debits"] == s["totals"]["credits"] == "7310000.00"
    assert len(s["issues"]) == 3
    assert rows[0]["row"] == 2 and rows[-1]["row"] == 25


@pytest.mark.parametrize(
    "file", sorted((root / "data/invalid").glob("*.csv")), ids=lambda p: p.name
)
def test_invalid(file):
    if file.stem == "unmapped":
        assert calculate(parse(file.name, file.read_bytes()), {})["mapped"] == 23
    else:
        with pytest.raises(ValueError):
            parse(file.name, file.read_bytes())


@pytest.mark.parametrize(
    "val",
    ["", "nan", "INF", "0.009", "-1", "1e7", "1,000", "+4", "1.000", "1234567890123"],
)
def test_money(val):
    with pytest.raises(ValueError):
        money(val)


@pytest.mark.parametrize(
    ("name", "data"),
    [
        ("a.csv", b""),
        ("a.csv", b"code,name"),
        ("a.exe", sample),
        ("a.xlsx", sample),
        ("a.csv", b"0" * 2000001),
    ],
)
def test_bad_file(name, data):
    with pytest.raises(ValueError):
        parse(name, data)


def test_xlsx_formula():
    wb = load_workbook(root / "data/sample.xlsx")
    wb.active["B2"] = "=1+1"
    buf = BytesIO()
    wb.save(buf)
    with pytest.raises(ValueError, match="formula"):
        parse("a.xlsx", buf.getvalue())


def test_loss():
    rows = parse(
        "loss.csv",
        b"code,description,class,debit,credit,source\n1,Cash,Asset,0,1.25,A\n2,Sale,Gain,0,1.00,B\n3,Writeoff,Loss,2.25,0,C",
    )
    assert calculate(rows, {})["totals"]["net"] == "-1.25"


@pytest.mark.parametrize(
    ("kind", "tax", "delta"),
    [
        ("Revenue", "0", "-10.01"),
        ("Revenue", "11", "0.99"),
        ("Expense", "0", "10.01"),
        ("Expense", "10.01", "0.00"),
        ("Expense", "11", "-0.99"),
    ],
)
def test_sign(kind, tax, delta):
    r = {
        "class": kind,
        "row": 2,
        "category": "Other difference",
        "credit": "10.01" if kind == "Revenue" else "0",
        "debit": "10.01" if kind == "Expense" else "0",
    }
    e = Entry(code="A", tax=tax, kind="Permanent", facts="A", basis="B", revision=1)
    assert adjust(r, e)["delta"] == delta
    with pytest.raises(ValueError):
        adjust(r, e.model_copy(update={"kind": "Temporary"}))
    assert (
        adjust(
            r,
            e.model_copy(
                update={
                    "kind": "Temporary",
                    "timing": "Reversal",
                    "reversal": "Settled",
                }
            ),
        )["delta"]
        == delta
    )


def test_workflow(client):
    c, db = client
    profile = {"name": "=1+2", "reference": str(uuid4()), "facts": "Wholesale"}
    for extra in [{"year": 2024}, {"entity": "Partnership"}, {"facts": ""}]:
        assert c.post(prefix, json=profile | extra).status_code == 422
    eid = c.post(prefix, json=profile).json()["id"]
    path = f"{prefix}/{eid}"
    assert c.get(path).json()["state"] is None
    files = {
        "file": (
            "test.csv",
            sample.replace(
                b"Cash,Asset,480000,0,Balance sheet", b"=1+2,Asset,480000,0,"
            ),
        )
    }
    rev = c.post(path + "/imports", files=files).json()
    first = rev
    assert c.post(path + f"/imports?revision={rev}", files=files).status_code == 409
    assert c.get(path).json()["state"]["mapped"] == 23
    mapping = {
        "revision": rev,
        "code": "1000",
        "reason": "Cash classification",
        "category": "Balance sheet",
    }
    rev = c.post(path + "/mapping", json=mapping).json()
    assert c.post(path + "/mapping", json=mapping).status_code == 409
    for code, tax, extra in [
        (
            "5300",
            "150000",
            {
                "kind": "Temporary",
                "timing": "Origination",
                "reversal": "Future charges",
            },
        ),
        ("5400", "10000", {}),
        ("5800", "0", {}),
    ]:
        a = {
            "code": code,
            "facts": "Illustrative",
            "kind": "Permanent",
            "basis": "Manual",
        } | extra
        assert (
            c.post(
                path + "/adjustments", json=dict(a, tax=tax, revision=rev, facts="")
            ).status_code
            == 422
        )
        rev = c.post(path + "/adjustments", json=dict(a, tax=tax, revision=rev)).json()
        assert (
            c.post(
                path + "/adjustments", json=dict(a, tax=tax, revision=rev)
            ).status_code
            == 409
        )
    s = c.get(path).json()["state"]
    assert s["totals"] == {
        "net": "360000.00",
        "debits": "7310000.00",
        "credits": "7310000.00",
        "positive": "90000.00",
        "negative": "-40000.00",
        "permanent": "90000.00",
        "temporary": "-40000.00",
        "bridge": "410000.00",
    }
    assert s["status"] == "Review required" and not s["issues"]
    assert db.scalar(
        text("select sum(delta) from allocation where run=:id"), {"id": rev}
    ) == Decimal(50000)
    assert c.get(path + f"?rid={first}").json()["state"]["mapped"] == 23
    assert c.post(
        path + "/facts", json={"revision": rev, "facts": "Revised facts"}
    ).is_success
    assert not c.get(path).json()["state"]["entries"]
    assert c.get(path + f"?rid={rev}").json()["state"] == s
    with pytest.raises(DBAPIError), db.begin_nested():
        db.execute(text("update run set event='tamper' where id=:id"), {"id": rev})
    wb = load_workbook(BytesIO(c.get(path + f"/export/{rev}").content))
    assert len(wb.sheetnames) == 10
    assert wb["B-100 Trial balance"]["C5"].data_type == "s"
    assert wb["F-100 M-1 preparation"]["B10"].value == 410000
    assert wb["F-100 M-1 preparation"]["B11"].value == 0
    assert wb["F-100 M-1 preparation"]["B14"].value == 410000
    assert c.get(path + f"?rid={rev}").json()["recognition"] == {
        "income": "4210000.00",
        "expenses": "3800000.00",
        "result": "410000.00",
    }
    assert c.get(path).json()["recognition"] is None
    assert wb["C-120 Temporary"]["F5"].value == -40000
    assert c.get(prefix + f"/999999999/export/{rev}").status_code == 404
    assert all(
        not r["verified"] and r["year"] == 2025 for r in c.get("/api/v1/rules").json()
    )
    assert (
        c.post(path + "/imports", files={"file": ("a.xlsx", sample)}).status_code == 422
    )
    new = c.get(path).json()["state"]["revision"]
    assert c.post(
        path + f"/imports?revision={new}",
        files={"file": ("a.xlsx", (root / "data/sample.xlsx").read_bytes())},
    ).is_success
    assert c.get(path).json()["state"]["filename"] == "a.xlsx"


def test_recognition_controls():
    rows = parse("test.csv", sample)
    assert recognition_check(rows, {}, "360000.00") is None
    entries = {}
    for r in rows:
        if r["code"] in ("5300", "5400", "5800"):
            entries[r["code"]] = adjust(
                r,
                Entry(
                    code=r["code"],
                    revision=1,
                    facts="Fixture",
                    basis="Test",
                    tax="0",
                    kind="Permanent",
                ),
            )
    assert recognition_check(rows, entries, "570000.00")["expenses"] == "3640000.00"
    with pytest.raises(ValueError, match="recognition check failed"):
        recognition_check(rows, entries, "570000.01")
    with pytest.raises(ValueError, match="without source"):
        calculate(rows, {**entries, "9999": entries["5300"]})
    entries["5300"]["delta"] = "110000.01"
    with pytest.raises(ValueError, match="signed adjustment"):
        calculate(rows, entries)
    entries["5300"]["row"] = 999
    with pytest.raises(ValueError, match="match source"):
        calculate(rows, entries)
